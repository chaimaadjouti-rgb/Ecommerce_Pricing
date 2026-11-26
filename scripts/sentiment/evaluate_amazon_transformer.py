
import torch
import numpy as np

from torch.utils.data import TensorDataset, DataLoader
from transformers import AutoModelForSequenceClassification
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score
)

torch.set_num_threads(2)

DEVICE = torch.device("cpu")
MODEL_DIR = "models/distilbert_amazon_improved"

print("Chargement du modèle...")
model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)
model.to(DEVICE)
model.eval()

print("Chargement du test...")
data = torch.load(
    "datasets/processed/transformer/amazon_test_tokenized.pt",
    map_location="cpu",
    weights_only=True
)

dataset = TensorDataset(
    data["input_ids"],
    data["attention_mask"],
    data["labels"]
)

loader = DataLoader(dataset, batch_size=8, shuffle=False)

predictions = []
true_labels = []

print("Évaluation en cours...")

with torch.no_grad():
    for batch in loader:
        input_ids, attention_mask, labels = [
            x.to(DEVICE) for x in batch
        ]

        outputs = model(
            input_ids=input_ids,
            attention_mask=attention_mask
        )

        preds = torch.argmax(outputs.logits, dim=1)

        predictions.extend(preds.cpu().numpy())
        true_labels.extend(labels.cpu().numpy())

print("\n===== RESULTATS FINAUX =====")

print("Accuracy :", round(
    accuracy_score(true_labels, predictions), 4
))

print("Macro F1 :", round(
    f1_score(true_labels, predictions, average="macro"), 4
))

print("\n===== CLASSIFICATION REPORT =====")

print(classification_report(
    true_labels,
    predictions,
    target_names=["Negative", "Neutral", "Positive"],
    digits=4
))

print("\n===== CONFUSION MATRIX =====")

print(confusion_matrix(true_labels, predictions))

print("\nEvaluation terminée !")
