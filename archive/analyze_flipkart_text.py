
import pandas as pd

df = pd.read_csv(
    "datasets/processed/flipkart_cleaned.csv",
    low_memory=False
)

# Supprimer les lignes sans texte utilisable
df["Review"] = df["Review"].fillna("").astype(str)
df["Summary"] = df["Summary"].fillna("").astype(str)

print("========== COMPARAISON DES TEXTES ==========")

for col in ["Review", "Summary"]:
    print(f"\n--- {col} ---")
    print("Valeurs uniques :", df[col].nunique())
    print("Longueur moyenne :",
          df[col].str.len().mean())
    print("Longueur médiane :",
          df[col].str.len().median())

# Vérifier les sentiments associés aux mêmes résumés
print("\n========== SUMMARY ET SENTIMENTS ==========")

summary_counts = (
    df.groupby("Summary")["Sentiment"]
    .nunique()
)

print("Résumé avec plusieurs sentiments :",
      (summary_counts > 1).sum())

print("\nExemples de résumés contradictoires :")

conflicts = summary_counts[summary_counts > 1].index

print(
    df[df["Summary"].isin(conflicts)][
        ["Summary", "Rate", "Sentiment"]
    ].head(20).to_string(index=False)
)

# Distribution des sentiments selon les textes
print("\n========== SENTIMENTS ==========")
print(df.groupby("Sentiment").size())

print("\n========== EXEMPLES SUMMARY ==========")

print(
    df[["Summary", "Rate", "Sentiment"]]
    .sample(20, random_state=42)
    .to_string(index=False)
)
