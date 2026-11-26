
import torch

from pathlib import Path
from django.conf import settings
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from rest_framework.decorators import api_view
from rest_framework.response import Response


# Chemin du modèle DistilBERT entraîné
BASE_DIR = Path(settings.BASE_DIR).parent
MODEL_PATH = BASE_DIR / "models" / "distilbert_amazon_improved"

# Utiliser le CPU
device = torch.device("cpu")

# Charger le tokenizer et le modèle une seule fois
tokenizer = AutoTokenizer.from_pretrained(str(MODEL_PATH))

model = AutoModelForSequenceClassification.from_pretrained(
    str(MODEL_PATH)
)

model.to(device)
model.eval()


# Correspondance entre les labels du modèle et les sentiments
label_mapping = {
    "LABEL_0": "NEGATIVE",
    "LABEL_1": "NEUTRAL",
    "LABEL_2": "POSITIVE"
}


@api_view(["POST"])
def analyze_sentiment(request):
    try:
        # Récupérer l'avis client
        text = request.data.get("text", "")

        if not isinstance(text, str) or not text.strip():
            return Response({
                "error": "Veuillez fournir un avis client valide."
            }, status=400)

        # Transformer le texte en tokens
        inputs = tokenizer(
            text,
            return_tensors="pt",
            truncation=True,
            padding=True,
            max_length=128
        )

        inputs = {
            key: value.to(device)
            for key, value in inputs.items()
        }

        # Effectuer la prédiction
        with torch.no_grad():
            outputs = model(**inputs)
            probabilities = torch.softmax(outputs.logits, dim=1)[0]

        # Récupérer le label prédit
        predicted_id = int(torch.argmax(probabilities).item())

        id2label = model.config.id2label
        predicted_label = label_mapping[id2label[predicted_id]]

        # Calculer les scores des trois sentiments
        scores = {
            label_mapping[id2label[i]]: round(
                float(probabilities[i].item()), 4
            )
            for i in range(len(probabilities))
        }

        # Retourner le résultat
        return Response({
            "text": text,
            "sentiment": predicted_label,
            "confidence": round(
                float(probabilities[predicted_id].item()), 4
            ),
            "scores": scores
        })

    except Exception as e:
        return Response({
            "error": str(e)
        }, status=500)
