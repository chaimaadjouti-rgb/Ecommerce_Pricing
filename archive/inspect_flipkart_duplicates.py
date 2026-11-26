
import pandas as pd

df = pd.read_csv(
    "datasets/processed/flipkart_cleaned.csv",
    low_memory=False
)

print("===== INFORMATIONS GENERALES =====")
print("Nombre total :", len(df))

for col in ["Review", "Summary"]:
    print(f"\n===== {col} =====")
    print("Valeurs uniques :", df[col].nunique())
    print("Valeurs dupliquées :", df[col].duplicated().sum())

print("\n===== EXEMPLES DE TEXTES REPETES =====")

repeated = df[df["Review"].duplicated(keep=False)]

print(
    repeated[
        ["product_name", "Review", "Summary", "Rate", "Sentiment"]
    ].sort_values("Review").head(30).to_string(index=False)
)

print("\n===== EXEMPLES AVEC SUMMARY =====")

print(
    df[["Review", "Summary", "Rate", "Sentiment"]]
    .sample(min(20, len(df)), random_state=42)
    .to_string(index=False)
)

print("\n===== DISTRIBUTION DES LONGUEURS =====")

print(
    df["Review"].astype(str).str.len().describe(
        percentiles=[0.25, 0.50, 0.75, 0.90]
    )
)
