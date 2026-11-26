
import pandas as pd
from sklearn.model_selection import train_test_split

# 1. Charger les ventes nettoyées
data = pd.read_csv(
    "datasets/processed/sales_cleaned.csv",
    low_memory=False
)

# 2. Sélectionner le produit 85054
product_code = "85054"

data["StockCode"] = data["StockCode"].astype(str)
data = data[data["StockCode"] == product_code].copy()

# 3. Garder les colonnes nécessaires
data = data[["UnitPrice", "Quantity"]]

# 4. Préparer les variables
X = data[["UnitPrice"]]
y = data["Quantity"]

# 5. Séparer les données : 80% entraînement, 20% test
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 6. Afficher les informations
print("===== PREPARATION LINEAR REGRESSION =====")
print("Produit :", product_code)
print("Nombre total :", len(data))
print("X_train :", X_train.shape)
print("X_test :", X_test.shape)
print("y_train :", y_train.shape)
print("y_test :", y_test.shape)

print("\nPréparation terminée !")
