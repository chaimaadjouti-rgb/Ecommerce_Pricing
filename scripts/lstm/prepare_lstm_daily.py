
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
import joblib
import os

# 1. Charger les ventes quotidiennes
df = pd.read_csv(
    "datasets/processed/daily_sales.csv",
    parse_dates=["Date"]
)

data = df["Daily_Quantity"].values.reshape(-1, 1)

# 2. Paramètres
LOOKBACK = 7
TRAIN_RATIO = 0.80

# 3. Séparation chronologique
split_index = int(len(data) * TRAIN_RATIO)

train_data = data[:split_index]
test_data = data[split_index:]

# 4. Normalisation : fit uniquement sur train
scaler = StandardScaler()

train_scaled = scaler.fit_transform(train_data)
test_scaled = scaler.transform(test_data)

# 5. Créer les séquences
# Pour le test, conserver les 7 derniers jours du train
combined_test = np.concatenate(
    [train_scaled[-LOOKBACK:], test_scaled],
    axis=0
)

def create_sequences(values, lookback):
    X, y = [], []

    for i in range(lookback, len(values)):
        X.append(values[i-lookback:i])
        y.append(values[i])

    return np.array(X), np.array(y)

X_train, y_train = create_sequences(
    train_scaled, LOOKBACK
)

X_test, y_test = create_sequences(
    combined_test, LOOKBACK
)

# 6. Sauvegarder
os.makedirs("datasets/processed", exist_ok=True)

np.savez(
    "datasets/processed/lstm_daily_data.npz",
    X_train=X_train,
    y_train=y_train,
    X_test=X_test,
    y_test=y_test
)

joblib.dump(
    scaler,
    "datasets/processed/scaler_daily.pkl"
)

print("Préparation terminée !")
print("X_train :", X_train.shape)
print("y_train :", y_train.shape)
print("X_test :", X_test.shape)
print("y_test :", y_test.shape)
print("Nombre de jours d'entraînement :", len(train_data))
print("Nombre de jours de test :", len(test_data))
