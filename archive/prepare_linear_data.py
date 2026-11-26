
import pandas as pd
import numpy as np
import os

# 1. Charger les donnees
data = pd.read_csv(
    "datasets/processed/sales_cleaned.csv",
    low_memory=False
)

# 2. Garder les colonnes necessaires
data = data[
    ["StockCode", "Quantity", "UnitPrice", "TotalPrice"]
].copy()

# 3. Supprimer les valeurs invalides
data = data.dropna()

data = data[
    (data["Quantity"] > 0) &
    (data["UnitPrice"] > 0)
]

# 4. Supprimer les prix extremes (99e percentile)
max_price = data["UnitPrice"].quantile(0.99)

data = data[
    data["UnitPrice"] <= max_price
]

# 5. Regrouper les ventes par produit et prix
grouped = data.groupby(
    ["StockCode", "UnitPrice"],
    as_index=False
).agg({
    "Quantity": "sum",
    "TotalPrice": "sum"
})

# 6. Sauvegarder
os.makedirs("datasets/processed", exist_ok=True)

grouped.to_csv(
    "datasets/processed/linear_data.csv",
    index=False
)

print("Preparation terminee !")
print("Dimensions :", grouped.shape)
print("\nExemples :")
print(grouped.head())

print("\nNombre de produits :", grouped["StockCode"].nunique())
