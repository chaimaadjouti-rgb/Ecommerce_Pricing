
import pandas as pd

# Charger les données brutes nettoyées
df = pd.read_csv(
    "datasets/processed/sales_cleaned.csv",
    low_memory=False
)

# Choisir le produit
product_code = "85123A"

product_df = df[
    df["StockCode"].astype(str) == product_code
].copy()

# Garder uniquement les colonnes nécessaires
product_df = product_df[["UnitPrice", "Quantity"]]

# Supprimer les valeurs invalides
product_df = product_df[
    (product_df["UnitPrice"] > 0) &
    (product_df["Quantity"] > 0)
]

# Sauvegarder
product_df.to_csv(
    "datasets/processed/linear_model_data.csv",
    index=False
)

print("Produit :", product_code)
print("Dimensions :", product_df.shape)
print("\nStatistiques :")
print(product_df.describe())

print("\nPrix différents :", product_df["UnitPrice"].nunique())
print("Quantités différentes :", product_df["Quantity"].nunique())

print("\nFichier sauvegardé avec succès.")
