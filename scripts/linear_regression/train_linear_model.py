
import pandas as pd
import numpy as np
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# 1. Charger les données
data = pd.read_csv(
    "datasets/processed/sales_cleaned.csv",
    low_memory=False
)

# 2. Sélectionner le produit 85054
data["StockCode"] = data["StockCode"].astype(str)
data = data[data["StockCode"] == "85054"].copy()

X = data[["UnitPrice"]]
y = data["Quantity"]

# 3. Séparer les données
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# 4. Entraîner le modèle
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Prédire
y_pred = model.predict(X_test)

# 6. Évaluer
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

print("===== LINEAR REGRESSION - PRODUIT 85054 =====")
print("Produit : FRENCH ENAMEL POT W LID")
print("Observations :", len(data))
print("Coefficient :", model.coef_[0])
print("Intercept :", model.intercept_)
print("MAE :", round(mae, 2))
print("RMSE :", round(rmse, 2))
print("R2 :", round(r2, 4))

# 7. Sauvegarder
os.makedirs("models/linear_regression", exist_ok=True)

joblib.dump(
    model,
    "models/linear_regression/linear_model.pkl"
)

print("\nModèle sauvegardé avec succès !")
