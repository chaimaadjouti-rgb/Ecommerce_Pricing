
import pandas as pd
import os

# 1. Charger le dataset original
sales = pd.read_csv(
    "datasets/sales/ecommerce_data.csv",
    encoding="cp1252"
)

print("Dimensions initiales :", sales.shape)

# 2. Supprimer les lignes dupliquees
sales = sales.drop_duplicates()

# 3. Convertir InvoiceDate en format datetime
sales["InvoiceDate"] = pd.to_datetime(
    sales["InvoiceDate"],
    errors="coerce"
)

# Supprimer les dates invalides
sales = sales.dropna(subset=["InvoiceDate"])

# 4. Supprimer les factures annulees
sales = sales[
    ~sales["InvoiceNo"].astype(str).str.startswith("C")
]

# 5. Garder les ventes avec quantite et prix positifs
sales = sales[
    (sales["Quantity"] > 0) &
    (sales["UnitPrice"] > 0)
]

# 6. Creer le montant total de chaque ligne
sales["TotalPrice"] = sales["Quantity"] * sales["UnitPrice"]

# 7. Afficher les resultats
print("\nDimensions apres nettoyage :", sales.shape)
print("\nValeurs manquantes :")
print(sales.isnull().sum())

print("\nApercu des donnees nettoyees :")
print(sales.head())

# 8. Enregistrer le nouveau dataset
os.makedirs("datasets/processed", exist_ok=True)

sales.to_csv(
    "datasets/processed/sales_cleaned.csv",
    index=False
)

print("\nDataset nettoye enregistre avec succes !")
