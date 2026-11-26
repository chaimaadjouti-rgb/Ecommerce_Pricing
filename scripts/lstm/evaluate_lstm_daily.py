
import numpy as np
import torch
import torch.nn as nn
import joblib
import pandas as pd

from sklearn.metrics import mean_absolute_error, mean_squared_error

torch.set_num_threads(2)

# 1. Architecture identique au modèle entraîné
class DailyLSTM(nn.Module):

    def __init__(self):
        super().__init__()

        self.lstm = nn.LSTM(
            input_size=1,
            hidden_size=32,
            num_layers=1,
            batch_first=True
        )

        self.fc = nn.Linear(32, 1)

    def forward(self, x):
        output, _ = self.lstm(x)
        last_output = output[:, -1, :]
        return self.fc(last_output)


# 2. Charger le modèle
model = DailyLSTM()

model.load_state_dict(
    torch.load(
        "models/lstm_sales/lstm_daily_model.pth",
        map_location="cpu",
        weights_only=True
    )
)

model.eval()

# 3. Charger les données de test
data = np.load("datasets/processed/lstm_daily_data.npz")

X_test = torch.tensor(data["X_test"], dtype=torch.float32)
y_test = data["y_test"]

# 4. Charger le scaler
scaler = joblib.load(
    "datasets/processed/scaler_daily.pkl"
)

# 5. Prédictions LSTM
with torch.no_grad():
    predictions_scaled = model(X_test).numpy()

predictions = scaler.inverse_transform(
    predictions_scaled
).flatten()

actual = scaler.inverse_transform(
    y_test
).flatten()

# 6. Baseline : prédire la dernière valeur connue
baseline_scaled = data["X_test"][:, -1, :]

baseline = scaler.inverse_transform(
    baseline_scaled
).flatten()

# 7. Calcul des métriques
lstm_mae = mean_absolute_error(actual, predictions)
lstm_rmse = np.sqrt(mean_squared_error(actual, predictions))

baseline_mae = mean_absolute_error(actual, baseline)
baseline_rmse = np.sqrt(mean_squared_error(actual, baseline))

print("\n========== RESULTATS LSTM DAILY ==========")

print("\nLSTM :")
print("MAE :", round(lstm_mae, 2))
print("RMSE :", round(lstm_rmse, 2))

print("\nBASELINE :")
print("MAE :", round(baseline_mae, 2))
print("RMSE :", round(baseline_rmse, 2))

print("\nComparaison :")

if lstm_mae < baseline_mae and lstm_rmse < baseline_rmse:
    print("Le LSTM est meilleur que le baseline.")
elif lstm_mae < baseline_mae:
    print("Le LSTM est meilleur selon le MAE seulement.")
elif lstm_rmse < baseline_rmse:
    print("Le LSTM est meilleur selon le RMSE seulement.")
else:
    print("Le baseline reste meilleur.")

# 8. Sauvegarder les prédictions
results = pd.DataFrame({
    "Actual": actual,
    "LSTM_Prediction": predictions,
    "Baseline_Prediction": baseline
})

results.to_csv(
    "results/lstm_daily_predictions.csv",
    index=False
)

print("\nPrédictions sauvegardées dans results/lstm_daily_predictions.csv")
