
import pandas as pd

# Charger les données nettoyées
df = pd.read_csv(
    "datasets/processed/sales_cleaned.csv",
    low_memory=False
)

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Agréger les ventes par jour
daily_sales = (
    df.groupby(df["InvoiceDate"].dt.normalize())
      .agg(
          Daily_Quantity=("Quantity", "sum"),
          Daily_Revenue=("TotalPrice", "sum")
      )
)

# Créer un calendrier continu
all_days = pd.date_range(
    start=daily_sales.index.min(),
    end=daily_sales.index.max(),
    freq="D"
)

# Ajouter les jours sans transactions avec zéro
daily_sales = daily_sales.reindex(all_days, fill_value=0)

daily_sales.index.name = "Date"

# Sauvegarder
daily_sales.to_csv(
    "datasets/processed/daily_sales.csv"
)

print("Dataset quotidien créé avec succès !")
print("Dimensions :", daily_sales.shape)
print("\nPremières lignes :")
print(daily_sales.head(10))

print("\nStatistiques :")
print(daily_sales.describe())

print("\nNombre de jours à zéro :")
print((daily_sales["Daily_Quantity"] == 0).sum())
