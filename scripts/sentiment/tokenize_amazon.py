
import pandas as pd
import torch
from transformers import AutoTokenizer

# 1. Charger le tokenizer
print("Chargement du tokenizer DistilBERT...")

tokenizer = AutoTokenizer.from_pretrained(
    "distilbert-base-uncased"
)

MAX_LENGTH = 128

# 2. Fonction de tokenisation
def tokenize_dataset(file_path, output_path):
    print(f"\nTraitement de : {file_path}")

    df = pd.read_csv(file_path)

    texts = df["review_text"].astype(str).tolist()
    labels = df["label"].tolist()

    encoded = tokenizer(
        texts,
        padding="max_length",
        truncation=True,
        max_length=MAX_LENGTH,
        return_tensors="pt"
    )

    dataset = {
        "input_ids": encoded["input_ids"],
        "attention_mask": encoded["attention_mask"],
        "labels": torch.tensor(labels, dtype=torch.long)
    }

    torch.save(dataset, output_path)

    print("Nombre d'avis :", len(texts))
    print("Dimensions input_ids :", dataset["input_ids"].shape)
    print("Dimensions attention_mask :", dataset["attention_mask"].shape)
    print("Dimensions labels :", dataset["labels"].shape)
    print("Sauvegardé :", output_path)


# 3. Tokeniser les trois ensembles
tokenize_dataset(
    "datasets/processed/transformer/amazon_train.csv",
    "datasets/processed/transformer/amazon_train_tokenized.pt"
)

tokenize_dataset(
    "datasets/processed/transformer/amazon_validation.csv",
    "datasets/processed/transformer/amazon_validation_tokenized.pt"
)

tokenize_dataset(
    "datasets/processed/transformer/amazon_test.csv",
    "datasets/processed/transformer/amazon_test_tokenized.pt"
)

print("\nTokenisation terminée avec succès !")
