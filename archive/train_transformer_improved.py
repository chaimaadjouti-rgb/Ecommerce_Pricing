
import torch
import numpy as np

from torch.utils.data import TensorDataset, DataLoader, Subset
from transformers import AutoModelForSequenceClassification, AutoTokenizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, classification_report

# 1. Charger les donnees tokenisees
data = torch.load(
    "datasets/processed/transformer/flipkart_tokenized.pt",
    map_location="cpu"
)

input_ids = data["train_input_ids"]
attention_mask = data["train_attention_mask"]
labels = data["train_labels"]

# 2. Diviser Train en Train et Validation
indices = np.arange(len(labels))

train_indices, val_indices = train_test_split(
    indices,
    test_size=0.10,
    random_state=42,
    stratify=labels.numpy()
)

print("Nombre d'avis Train :", len(train_indices))
print("Nombre d'avis Validation :", len(val_indices))
print("Nombre d'avis Test :", len(data["test_labels"]))

# 3. Creer les datasets
full_train_dataset = TensorDataset(
    input_ids,
    attention_mask,
    labels
)

train_dataset = Subset(full_train_dataset, train_indices)
val_dataset = Subset(full_train_dataset, val_indices)

train_loader = DataLoader(
    train_dataset,
    batch_size=8,
    shuffle=True
)

val_loader = DataLoader(
    val_dataset,
    batch_size=8,
    shuffle=False
)

# 4. Charger DistilBERT
model = AutoModelForSequenceClassification.from_pretrained(
    "distilbert-base-uncased",
    num_labels=3
)

device = torch.device("cpu")
model.to(device)

# 5. Definir l'optimiseur
optimizer = torch.optim.AdamW(
    model.parameters(),
    lr=2e-5
)

# 6. Entrainement avec validation
epochs = 3
best_f1 = 0

save_path = "models/distilbert_flipkart_improved"

for epoch in range(epochs):

    model.train()
    total_loss = 0

    for batch in train_loader:

        ids, masks, batch_labels = [
            item.to(device) for item in batch
        ]

        optimizer.zero_grad()

        outputs = model(
            input_ids=ids,
            attention_mask=masks,
            labels=batch_labels
        )

        loss = outputs.loss
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    average_loss = total_loss / len(train_loader)

    # Evaluation sur validation
    model.eval()
    predictions = []
    true_labels = []

    with torch.no_grad():

        for batch in val_loader:

            ids, masks, batch_labels = [
                item.to(device) for item in batch
            ]

            outputs = model(
                input_ids=ids,
                attention_mask=masks
            )

            preds = torch.argmax(outputs.logits, dim=1)

            predictions.extend(preds.cpu().tolist())
            true_labels.extend(batch_labels.cpu().tolist())

    val_accuracy = accuracy_score(true_labels, predictions)
    val_f1 = f1_score(
        true_labels,
        predictions,
        average="macro"
    )

    print(f"\nEpoch {epoch + 1}/{epochs}")
    print(f"Train Loss : {average_loss:.4f}")
    print(f"Validation Accuracy : {val_accuracy:.4f}")
    print(f"Validation Macro F1 : {val_f1:.4f}")

    # Sauvegarder le meilleur modele
    if val_f1 > best_f1:

        best_f1 = val_f1

        model.save_pretrained(save_path)

        tokenizer = AutoTokenizer.from_pretrained(
            "distilbert-base-uncased"
        )
        tokenizer.save_pretrained(save_path)

        print("Meilleur modele sauvegarde !")

print("\nEntrainement termine.")
print("Meilleur Validation Macro F1 :", best_f1)
