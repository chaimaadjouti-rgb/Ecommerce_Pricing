
import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
import os

# Limiter l'utilisation CPU
torch.set_num_threads(2)

# Reproductibilité
torch.manual_seed(42)
np.random.seed(42)

# 1. Charger les données
data = np.load("datasets/processed/lstm_daily_data.npz")

X_train = torch.tensor(data["X_train"], dtype=torch.float32)
y_train = torch.tensor(data["y_train"], dtype=torch.float32)

X_test = torch.tensor(data["X_test"], dtype=torch.float32)
y_test = torch.tensor(data["y_test"], dtype=torch.float32)

# 2. DataLoader
train_dataset = TensorDataset(X_train, y_train)

train_loader = DataLoader(
    train_dataset,
    batch_size=16,
    shuffle=True
)

# 3. Architecture LSTM
class DailyLSTM(nn.Module):

    def __init__(self):
        super().__init__()

        self.lstm = nn.LSTM(
            input_size=1,
            hidden_size=32,
            num_layers=1,
            batch_first=True
        )

        self.fc = nn.Linear(32, 1)

    def forward(self, x):
        output, _ = self.lstm(x)
        last_output = output[:, -1, :]
        return self.fc(last_output)


model = DailyLSTM()

# 4. Loss et optimiseur
criterion = nn.MSELoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

# 5. Entraînement avec early stopping
best_loss = float("inf")
patience = 15
counter = 0
best_state = None

for epoch in range(100):

    model.train()
    total_loss = 0

    for X_batch, y_batch in train_loader:

        optimizer.zero_grad()

        predictions = model(X_batch)
        loss = criterion(predictions, y_batch)

        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    average_loss = total_loss / len(train_loader)

    if average_loss < best_loss:
        best_loss = average_loss
        best_state = {
            k: v.detach().clone()
            for k, v in model.state_dict().items()
        }
        counter = 0
    else:
        counter += 1

    if (epoch + 1) % 10 == 0:
        print(
            f"Epoch {epoch+1}/100 "
            f"- Loss: {average_loss:.5f}"
        )

    if counter >= patience:
        print("Early stopping déclenché.")
        break

# 6. Restaurer les meilleurs poids
model.load_state_dict(best_state)

# 7. Sauvegarder
os.makedirs("models/lstm_sales", exist_ok=True)

torch.save(
    model.state_dict(),
    "models/lstm_sales/lstm_daily_model.pth"
)

print("\nEntraînement terminé !")
print("Modèle sauvegardé : lstm_daily_model.pth")
