
import numpy as np
import pandas as pd
import joblib

# Charger le modèle entraîné
model = joblib.load(
    "models/linear_regression/linear_model.pkl"
)

# Charger les ventes du produit
data = pd.read_csv(
    "datasets/processed/sales_cleaned.csv",
    low_memory=False
)

data["StockCode"] = data["StockCode"].astype(str)
data = data[data["StockCode"] == "85054"]

# Définir les prix à tester dans la plage observée
min_price = data["UnitPrice"].min()
max_price = data["UnitPrice"].max()

prices = np.linspace(min_price, max_price, 20)

# Prédire les quantités
predicted_quantities = model.predict(
    pd.DataFrame({"UnitPrice": prices})
)

# Éviter les quantités négatives
predicted_quantities = np.maximum(predicted_quantities, 0)

# Calculer le chiffre d'affaires estimé
revenues = prices * predicted_quantities

# Construire le tableau
results = pd.DataFrame({
    "Price": prices,
    "Predicted_Quantity": predicted_quantities,
    "Estimated_Revenue": revenues
})

# Trouver le prix qui maximise le revenu estimé
best = results.loc[results["Estimated_Revenue"].idxmax()]

print("===== SIMULATION PRICING =====")
print(results.round(2).to_string(index=False))

print("\n===== MEILLEUR PRIX ESTIME =====")
print("Prix :", round(best["Price"], 2))
print("Quantité prédite :", round(best["Predicted_Quantity"], 2))
print("Chiffre d'affaires estimé :",
      round(best["Estimated_Revenue"], 2))

# Sauvegarder les résultats
results.to_csv(
    "results/pricing_simulation.csv",
    index=False
)

print("\nRésultats sauvegardés !")
