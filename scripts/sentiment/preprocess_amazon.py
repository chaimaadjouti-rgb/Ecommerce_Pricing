
import pandas as pd
import os

# 1. Chemins des fichiers
input_file = "datasets/reviews/amazon_reviews.tsv"
output_file = "datasets/processed/amazon_cleaned.csv"

# 2. Creer le dossier de sortie
os.makedirs("datasets/processed", exist_ok=True)

# Supprimer l'ancien fichier de sortie s'il existe
if os.path.exists(output_file):
    os.remove(output_file)

# 3. Colonnes necessaires
columns = [
    "product_title",
    "product_category",
    "star_rating",
    "review_headline",
    "review_body"
]

# 4. Lire le fichier par blocs de 100 000 lignes
reader = pd.read_csv(
    input_file,
    sep="\t",
    usecols=columns,
    chunksize=100000,
    on_bad_lines="skip"
)

total_rows = 0
first_chunk = True

for chunk in reader:

    # 5. Convertir les notes en nombres
    chunk["star_rating"] = pd.to_numeric(
        chunk["star_rating"],
        errors="coerce"
    )

    # 6. Supprimer les notes invalides
    chunk = chunk[
        chunk["star_rating"].between(1, 5)
    ].copy()

    # 7. Remplacer les textes manquants
    chunk["review_headline"] = (
        chunk["review_headline"].fillna("").astype(str)
    )

    chunk["review_body"] = (
        chunk["review_body"].fillna("").astype(str)
    )

    # 8. Combiner le titre et le texte de l'avis
    chunk["review_text"] = (
        chunk["review_headline"] + " " + chunk["review_body"]
    ).str.lower().str.strip()

    # Nettoyer les espaces
    chunk["review_text"] = chunk["review_text"].str.replace(
        r"\s+", " ", regex=True
    )

    # Supprimer les avis sans texte
    chunk = chunk[chunk["review_text"] != ""].copy()

    # 9. Creer les sentiments a partir des notes
    chunk["Sentiment"] = chunk["star_rating"].map({
        1: "negative",
        2: "negative",
        3: "neutral",
        4: "positive",
        5: "positive"
    })

    # 10. Remplacer les noms de produits manquants
    chunk["product_title"] = (
        chunk["product_title"].fillna("Unknown product")
    )

    # 11. Enregistrer le bloc
    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    total_rows += len(chunk)
    first_chunk = False

    print("Lignes traitees :", total_rows)

print("\nNettoyage Amazon termine !")
print("Nombre de lignes conservees :", total_rows)
print("Fichier cree :", output_file)
