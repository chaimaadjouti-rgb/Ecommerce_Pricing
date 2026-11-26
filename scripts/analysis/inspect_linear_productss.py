
import pandas as pd

df = pd.read_csv(
    "datasets/processed/linear_data.csv"
)

# Exclure les codes spéciaux
df = df[~df["StockCode"].astype(str).isin(["M", "POST", "DOT"])]

products = (
    df.groupby("StockCode")
      .agg(
          observations=("Quantity", "count"),
          prix_differents=("UnitPrice", "nunique"),
          quantites_differentes=("Quantity", "nunique"),
          prix_min=("UnitPrice", "min"),
          prix_max=("UnitPrice", "max"),
          quantite_moyenne=("Quantity", "mean"),
          quantite_min=("Quantity", "min"),
          quantite_max=("Quantity", "max")
      )
      .reset_index()
)

eligible = products[
    (products["observations"] >= 10) &
    (products["prix_differents"] >= 2) &
    (products["quantites_differentes"] >= 2)
]

print("Nombre de produits éligibles :", len(eligible))

print("\nTop 30 produits :")
print(
    eligible.sort_values(
        "observations",
        ascending=False
    ).head(30).to_string(index=False)
)

print("\nProduit 85054 :")
print(
    products[products["StockCode"] == "85054"].to_string(index=False)
)
