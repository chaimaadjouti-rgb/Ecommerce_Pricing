# Ecommerce Pricing – Tarification Dynamique et Analyse de la Concurrence

## 1. Présentation du projet

Ecommerce Pricing est une application web basée sur l'intelligence artificielle, conçue pour aider les acteurs du commerce électronique à prendre de meilleures décisions en matière de tarification.

Le projet combine trois modèles d'intelligence artificielle :

- **Régression linéaire :** estimation de la quantité vendue en fonction du prix.
- **LSTM :** prévision des ventes futures à partir des données historiques.
- **DistilBERT :** analyse des sentiments des avis clients.

L'application dispose d'une interface web développée avec Vue.js et d'un backend développé avec Django et Django REST Framework.

## 2. Technologies utilisées

### Backend

- Python
- Django
- Django REST Framework
- PyTorch
- Scikit-learn
- Transformers
- Pandas et NumPy

### Frontend

- Vue.js 3
- Vite
- Vue Router
- Axios
- Chart.js
- Vue-Chart.js
- Lucide Vue

## 3. Architecture du projet

```text
Ecommerce_Pricing/
│
├── backend/
│   ├── config/
│   ├── linear_api/
│   ├── lstm_api/
│   ├── sentiment_api/
│   └── manage.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── vite.config.js
│
├── datasets/
├── models/
├── notebooks/
├── results/
├── scripts/
│
├── .env.example
├── .gitignore
└── requirements.txt
```

## 4. Installation

### Prérequis

- Python
- Node.js (version 22.18.0 ou supérieure, ou 24.12.0 ou supérieure)
- npm

### 4.1. Cloner le projet

```bash
git clone https://github.com/chaimaadjouti-rgb/Ecommerce_Pricing.git
cd Ecommerce_Pricing
```

### 4.2. Configuration du backend

Créer et activer un environnement virtuel :

```bash
py -m venv venv
venv\Scripts\activate
```

Installer les dépendances :

```bash
py -m pip install -r requirements.txt
```

Créer un fichier `.env` à la racine du projet, en s'inspirant de `.env.example` :

```env
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
```

Remplacer `your-secret-key` par une clé secrète Django personnelle.

Appliquer les migrations :

```bash
py backend/manage.py migrate
```

### 4.3. Configuration du frontend

Ouvrir un terminal dans le dossier frontend :

```bash
cd frontend
npm install
```

## 5. Lancement de l'application

L'application se lance avec deux terminaux.

### Terminal 1 – Backend Django

Depuis la racine du projet :

```bash
py backend/manage.py runserver
```

Le backend sera accessible à l'adresse :

`http://127.0.0.1:8000/`

### Terminal 2 – Frontend Vue.js

Depuis la racine du projet :

```bash
cd frontend
npm run dev
```

Le frontend sera accessible à l'adresse affichée par Vite dans le terminal (généralement `http://localhost:5173/`).
 # 6. API principales

| Préfixe | Description |
|---|---|
| `/api/linear/` | API de prédiction par régression linéaire |
| `/api/lstm/` | API de prévision des ventes |
| `/api/sentiment/` | API d'analyse des sentiments |

 # 7. Vérification du projet

Vérifier la configuration Django :

```bash
py backend/manage.py check
```

Construire le frontend pour la production :

```bash
cd frontend
npm run build
```
