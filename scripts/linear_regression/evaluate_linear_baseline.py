
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Charger les données
df = pd.read_csv("datasets/processed/sales_cleaned.csv")

# Sélectionner le produit 85054
df = df[df["StockCode"].astype(str) == "85054"].copy()

# Nettoyage
df = df[
    (df["UnitPrice"] > 0) &
    (df["Quantity"] > 0)
]

X = df[["UnitPrice"]]
y = df["Quantity"]

# Même division que précédemment
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Modèle Linear Regression
model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

# Modèle de référence : prédire toujours la moyenne
baseline_pred = np.full(
    len(y_test),
    y_train.mean()
)

# Évaluation
print("===== COMPARAISON DES MODELES =====")

print("\nLINEAR REGRESSION")
print("MAE :", round(mean_absolute_error(y_test, y_pred), 2))
print("RMSE :", round(np.sqrt(mean_squared_error(y_test, y_pred)), 2))
print("R2 :", round(r2_score(y_test, y_pred), 4))

print("\nBASELINE (MOYENNE)")
print("MAE :", round(mean_absolute_error(y_test, baseline_pred), 2))
print("RMSE :", round(np.sqrt(mean_squared_error(y_test, baseline_pred)), 2))
print("R2 :", round(r2_score(y_test, baseline_pred), 4))
