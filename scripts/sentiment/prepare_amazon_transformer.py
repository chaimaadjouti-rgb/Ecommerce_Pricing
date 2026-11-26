
import pandas as pd

print("Chargement du dataset Amazon...")

df = pd.read_csv(
    "datasets/processed/amazon_cleaned.csv",
    usecols=["review_text", "Sentiment"]
)

# Supprimer les avis sans texte ou sentiment
df = df.dropna(subset=["review_text", "Sentiment"])

# Identifier les textes associés à plusieurs sentiments
sentiments_per_review = df.groupby("review_text")["Sentiment"].nunique()

conflicting_reviews = sentiments_per_review[
    sentiments_per_review > 1
].index

print("Textes contradictoires :", len(conflicting_reviews))

# Exclure tous les textes contradictoires
df = df[~df["review_text"].isin(conflicting_reviews)]

# Garder une seule occurrence de chaque avis
df = df.drop_duplicates(subset="review_text")

print("\n===== DATASET FINAL =====")
print("Nombre d'avis :", len(df))

print("\nDistribution des sentiments :")
print(df["Sentiment"].value_counts())

# Sauvegarder
df.to_csv(
    "datasets/processed/amazon_transformer_clean.csv",
    index=False
)

print("\nDataset sauvegardé avec succès !")
