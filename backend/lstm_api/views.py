
import numpy as np
import torch
import joblib

from pathlib import Path
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Chemins des fichiers du modèle et du scaler
BASE_DIR = Path(settings.BASE_DIR).parent

MODEL_PATH = BASE_DIR / "models" / "lstm_sales" / "lstm_daily_model.pth"
SCALER_PATH = BASE_DIR / "datasets" / "processed" / "scaler_daily.pkl"


# Architecture identique à celle utilisée pendant l'entraînement
class DailyLSTM(torch.nn.Module):
    def __init__(self, input_size=1, hidden_size=32, num_layers=1):
        super().__init__()

        self.lstm = torch.nn.LSTM(
            input_size,
            hidden_size,
            num_layers,
            batch_first=True
        )

        self.fc = torch.nn.Linear(hidden_size, 1)

    def forward(self, x):
        out, _ = self.lstm(x)
        out = out[:, -1, :]
        return self.fc(out)


# Charger le scaler et le modèle
scaler = joblib.load(SCALER_PATH)

model = DailyLSTM()
state_dict = torch.load(MODEL_PATH, map_location="cpu", weights_only=True)
model.load_state_dict(state_dict)
model.eval()


@api_view(["POST"])
def forecast_sales(request):
    try:
        quantities = request.data.get("quantities")

        if not isinstance(quantities, list) or len(quantities) != 7:
            return Response({
                "error": "Veuillez fournir exactement 7 quantités."
            }, status=400)

        values = np.array(quantities, dtype=float).reshape(-1, 1)

        if not np.isfinite(values).all() or (values < 0).any():
            return Response({
                "error": "Les quantités doivent être des nombres positifs ou nuls."
            }, status=400)

        # Normalisation avec le scaler de l'entraînement
        scaled_values = scaler.transform(values)

        # Format attendu : (batch, 7 jours, 1 caractéristique)
        input_tensor = torch.tensor(
            scaled_values,
            dtype=torch.float32
        ).reshape(1, 7, 1)

        # Prédiction
        with torch.no_grad():
            prediction_scaled = model(input_tensor).numpy()

        # Retour à l'échelle originale
        prediction = scaler.inverse_transform(prediction_scaled)[0][0]

        return Response({
            "last_7_days": quantities,
            "predicted_next_day_quantity": round(max(0, float(prediction)), 2)
        })

    except (TypeError, ValueError):
        return Response({
            "error": "Les quantités fournies sont invalides."
        }, status=400)

