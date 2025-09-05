# GHS - Gestion des Heures Supplémentaires

API FastAPI pour la gestion des heures supplémentaires avec base de données MySQL.

## 🚀 Installation et Configuration

### Prérequis
- Python 3.8+
- MySQL 8.0+
- pip ou poetry

### Installation

1. **Cloner le projet et installer les dépendances**
```bash
cd backend
pip install -r requirements.txt
```

2. **Configuration de la base de données**
```bash
# Créer la base de données MySQL
mysql -u root -p
CREATE DATABASE ghs;
USE ghs;
SOURCE ../ghs.sql;
```

3. **Configuration des variables d'environnement**
```bash
cp .env.example .env
# Éditer le fichier .env avec vos paramètres
```

4. **Démarrer l'application**
```bash
python run.py
# ou
python main.py
# ou
uvicorn main:app --reload
```

## 📚 Structure du Projet

```
backend/
├── models/              # Modèles SQLModel
│   ├── __init__.py
│   ├── service.py       # Services
│   ├── employee.py      # Employés
│   ├── account.py       # Comptes utilisateurs
│   ├── request.py       # Demandes d'heures sup
│   ├── delegation.py    # Délégations
│   └── workflow.py      # Workflows
├── utils/               # Utilitaires
│   ├── __init__.py
│   └── auth.py          # Authentification
├── database.py          # Gestion BDD
├── main.py              # Application FastAPI
├── run.py               # Script de démarrage
├── test_api.py          # Tests de l'API
├── requirements.txt     # Dépendances
└── .env.example         # Variables d'environnement
```

## 🔗 Endpoints API

### Services
- `GET /services` - Liste tous les services
- `GET /services/{id}` - Récupère un service
- `POST /services` - Crée un service
- `PUT /services/{id}` - Met à jour un service
- `DELETE /services/{id}` - Supprime un service

### Employés
- `GET /employees` - Liste tous les employés
- `GET /employees/{id}` - Récupère un employé
- `POST /employees` - Crée un employé
- `PUT /employees/{id}` - Met à jour un employé
- `DELETE /employees/{id}` - Supprime un employé

### Comptes
- `GET /accounts` - Liste tous les comptes
- `GET /accounts/{id}` - Récupère un compte
- `POST /accounts` - Crée un compte

### Demandes
- `GET /requests` - Liste toutes les demandes
- `GET /requests/{id}` - Récupère une demande
- `POST /requests` - Crée une demande
- `PUT /requests/{id}` - Met à jour une demande

### Santé
- `GET /health` - Vérification de l'état de l'API

## 🧪 Tests

```bash
# Démarrer l'API puis exécuter les tests
python test_api.py
```

## 📖 Documentation API

Une fois l'API démarrée, accédez à :
- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

## 🔧 Configuration

### Variables d'environnement (.env)
```env
# Base de données
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=ghs

# Application
APP_HOST=0.0.0.0
APP_PORT=8000
DEBUG=False

# Sécurité
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## 🏗️ Modèles de Données

### Service
- Gestion hiérarchique des services
- Code unique et nom du service
- Manager et description

### Employee
- Informations personnelles
- Rattachement à un service
- Types de contrat (CDI, CDD, etc.)

### Account
- Comptes utilisateurs liés aux employés
- Profils (Validator, Supervisor, Administrator, Coordinator)
- Gestion des tokens de réinitialisation

### Request
- Demandes d'heures supplémentaires
- Workflow de validation
- Statuts multiples (pending, approved, etc.)

## 🚀 Prochaines Étapes

1. **Authentification JWT** - Sécurisation des endpoints
2. **Validation des données** - Règles métier avancées
3. **Notifications** - Système d'alertes
4. **Rapports** - Génération de statistiques
5. **Tests unitaires** - Couverture complète

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature
3. Commit les changements
4. Push vers la branche
5. Ouvrir une Pull Request