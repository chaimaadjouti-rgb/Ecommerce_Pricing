
import pandas as pd
from sklearn.model_selection import train_test_split

print("Chargement du dataset nettoyé...")

df = pd.read_csv(
    "datasets/processed/amazon_transformer_clean.csv"
)

# Prendre 10 000 avis par classe
samples = []

for sentiment in ["positive", "negative", "neutral"]:
    class_data = df[df["Sentiment"] == sentiment]

    sample = class_data.sample(
        n=10000,
        random_state=42
    )

    samples.append(sample)

balanced_df = pd.concat(samples, ignore_index=True)

# Mélanger les données
balanced_df = balanced_df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# Encoder les sentiments
label_map = {
    "negative": 0,
    "neutral": 1,
    "positive": 2
}

balanced_df["label"] = balanced_df["Sentiment"].map(label_map)

# Séparer entraînement (80 %) et données restantes (20 %)
train_df, temp_df = train_test_split(
    balanced_df,
    test_size=0.20,
    random_state=42,
    stratify=balanced_df["label"]
)

# Séparer validation et test (10 % chacun)
val_df, test_df = train_test_split(
    temp_df,
    test_size=0.50,
    random_state=42,
    stratify=temp_df["label"]
)

# Garder les colonnes utiles
columns = ["review_text", "Sentiment", "label"]

train_df[columns].to_csv(
    "datasets/processed/transformer/amazon_train.csv",
    index=False
)

val_df[columns].to_csv(
    "datasets/processed/transformer/amazon_validation.csv",
    index=False
)

test_df[columns].to_csv(
    "datasets/processed/transformer/amazon_test.csv",
    index=False
)

# Vérification
for name, data in [
    ("TRAIN", train_df),
    ("VALIDATION", val_df),
    ("TEST", test_df)
]:
    print(f"\n===== {name} =====")
    print("Nombre d'avis :", len(data))
    print(data["Sentiment"].value_counts())

print("\nLes trois fichiers ont été créés avec succès !")
