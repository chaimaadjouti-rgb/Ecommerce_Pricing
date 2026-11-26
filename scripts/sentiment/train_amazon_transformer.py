
import os
import torch
import numpy as np

from torch.utils.data import TensorDataset, DataLoader
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    get_linear_schedule_with_warmup
)
from sklearn.metrics import accuracy_score, f1_score, classification_report
from torch.optim import AdamW

# Limiter l'utilisation du CPU
torch.set_num_threads(2)

DEVICE = torch.device("cpu")
MODEL_NAME = "distilbert-base-uncased"
SAVE_DIR = "models/distilbert_amazon_improved"

BATCH_SIZE = 8
EPOCHS = 2
LEARNING_RATE = 2e-5

print("Chargement des données tokenisées...")

def load_dataset(path):
    data = torch.load(path, map_location="cpu", weights_only=True)

    dataset = TensorDataset(
        data["input_ids"],
        data["attention_mask"],
        data["labels"]
    )

    return dataset

train_dataset = load_dataset(
    "datasets/processed/transformer/amazon_train_tokenized.pt"
)

val_dataset = load_dataset(
    "datasets/processed/transformer/amazon_validation_tokenized.pt"
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    shuffle=True,
    num_workers=0
)

val_loader = DataLoader(
    val_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=0
)

print("Chargement de DistilBERT...")

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,
    num_labels=3
)

model.to(DEVICE)

optimizer = AdamW(
    model.parameters(),
    lr=LEARNING_RATE
)

total_steps = len(train_loader) * EPOCHS

scheduler = get_linear_schedule_with_warmup(
    optimizer,
    num_warmup_steps=int(0.1 * total_steps),
    num_training_steps=total_steps
)

best_f1 = 0.0

os.makedirs(SAVE_DIR, exist_ok=True)

# Entraînement
for epoch in range(EPOCHS):

    print(f"\n===== EPOCH {epoch + 1}/{EPOCHS} =====")

    model.train()
    total_loss = 0

    for step, batch in enumerate(train_loader):

        input_ids, attention_mask, labels = [
            x.to(DEVICE) for x in batch
        ]

        optimizer.zero_grad()

        outputs = model(
            input_ids=input_ids,
            attention_mask=attention_mask,
            labels=labels
        )

        loss = outputs.loss
        loss.backward()

        optimizer.step()
        scheduler.step()

        total_loss += loss.item()

        if (step + 1) % 250 == 0:
            print(
                f"Batch {step + 1}/{len(train_loader)} "
                f"- Loss: {loss.item():.4f}"
            )

    average_loss = total_loss / len(train_loader)

    # Validation
    model.eval()
    predictions = []
    true_labels = []

    with torch.no_grad():
        for batch in val_loader:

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

    accuracy = accuracy_score(true_labels, predictions)

    macro_f1 = f1_score(
        true_labels,
        predictions,
        average="macro"
    )

    print("\nRésultats de validation :")
    print(f"Loss entraînement : {average_loss:.4f}")
    print(f"Accuracy : {accuracy:.4f}")
    print(f"Macro F1 : {macro_f1:.4f}")

    # Sauvegarder le meilleur modèle
    if macro_f1 > best_f1:

        best_f1 = macro_f1

        model.save_pretrained(SAVE_DIR)

        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        tokenizer.save_pretrained(SAVE_DIR)

        print("Meilleur modèle sauvegardé !")

print("\nEntraînement terminé.")
print("Meilleur Macro F1 validation :", round(best_f1, 4))
print("Modèle sauvegardé dans :", SAVE_DIR)
