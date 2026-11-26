
import pandas as pd
import matplotlib.pyplot as plt

# Charger les résultats de la simulation
df = pd.read_csv("results/pricing_simulation.csv")

# Trouver le meilleur prix
best_index = df["Estimated_Revenue"].idxmax()
best = df.loc[best_index]

# Graphique 1 : Prix et quantité prédite
plt.figure(figsize=(9, 5))

plt.plot(
    df["Price"],
    df["Predicted_Quantity"],
    marker="o",
    markersize=3
)

plt.xlabel("Price")
plt.ylabel("Predicted Quantity")
plt.title("Price vs Predicted Quantity")
plt.grid(True)

plt.savefig("results/price_vs_quantity.png")
plt.show()

# Graphique 2 : Prix et chiffre d'affaires
plt.figure(figsize=(9, 5))

plt.plot(
    df["Price"],
    df["Estimated_Revenue"],
    marker="o",
    markersize=3,
    label="Estimated Revenue"
)

plt.axvline(
    best["Price"],
    linestyle="--",
    label=f'Optimal Price = {best["Price"]:.2f}'
)

plt.scatter(
    best["Price"],
    best["Estimated_Revenue"],
    label="Maximum Revenue"
)

plt.xlabel("Price")
plt.ylabel("Estimated Revenue")
plt.title("Price vs Estimated Revenue")
plt.legend()
plt.grid(True)

plt.savefig("results/price_vs_revenue.png")
plt.show()

print("Graphiques sauvegardés dans results/")
