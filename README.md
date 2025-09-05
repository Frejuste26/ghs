# GHS - Gestion des Heures Supplémentaires

API FastAPI complète pour la gestion des heures supplémentaires avec authentification JWT et base de données MySQL.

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
python start_api.py
# ou
uvicorn main:app --reload
```

## 🔐 Authentification

L'API utilise l'authentification JWT. Pour accéder aux endpoints protégés :

1. **Créer un compte administrateur** (via l'endpoint `/accounts`)
2. **Se connecter** via `/auth/login` pour obtenir un token
3. **Utiliser le token** dans l'header `Authorization: Bearer <token>`

### Exemple de connexion
```bash
curl -X POST "http://localhost:8000/auth/login" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=admin&password=motdepasse"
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
├── auth.py              # Authentification JWT
├── middleware.py        # Middlewares personnalisés
├── validators.py        # Validateurs métier
├── database.py          # Gestion BDD
├── main.py              # Application FastAPI
├── run.py               # Script de démarrage
├── start_api.py         # Script de démarrage dev
├── test_api.py          # Tests simples
├── test_complete.py     # Tests complets
├── test_connection.py   # Test de connexion BDD
├── requirements.txt     # Dépendances
└── .env.example         # Variables d'environnement
```

## 🔗 Endpoints API

### Authentification
- `POST /auth/login` - Connexion utilisateur
- `GET /auth/me` - Informations utilisateur connecté

### Services
- `GET /services` - Liste tous les services
- `GET /services/{id}` - Récupère un service
- `POST /services` - Crée un service 🔒
- `PUT /services/{id}` - Met à jour un service 🔒
- `DELETE /services/{id}` - Supprime un service 🔒

### Employés
- `GET /employees` - Liste tous les employés
- `GET /employees/{id}` - Récupère un employé
- `POST /employees` - Crée un employé 🔒
- `PUT /employees/{id}` - Met à jour un employé 🔒
- `DELETE /employees/{id}` - Supprime un employé 🔒

### Comptes
- `GET /accounts` - Liste tous les comptes 🔒
- `GET /accounts/{id}` - Récupère un compte 🔒
- `POST /accounts` - Crée un compte 🔒

### Demandes
- `GET /requests` - Liste toutes les demandes
- `GET /requests/{id}` - Récupère une demande
- `POST /requests` - Crée une demande 🔒
- `PUT /requests/{id}` - Met à jour une demande 🔒

### Délégations
- `GET /delegations` - Liste toutes les délégations 🔒
- `POST /delegations` - Crée une délégation 🔒

### Workflows
- `GET /workflows` - Liste tous les workflows 🔒
- `POST /workflows` - Crée un workflow 🔒

### Santé
- `GET /health` - Vérification de l'état de l'API

🔒 = Endpoint protégé (authentification requise)

## 🧪 Tests

```bash
# Tests simples
python test_api.py

# Tests complets avec authentification
python test_complete.py

# Test de connexion à la base de données
python test_connection.py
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
DEBUG=True

# Sécurité
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:8080
```

## 🔒 Sécurité

### Profils utilisateur
- **Validator** : Validation des demandes
- **Supervisor** : Supervision et gestion
- **Administrator** : Administration complète
- **Coordinator** : Coordination des équipes

### Permissions
- Création/modification des services : Supervisor, Administrator
- Création/modification des employés : Supervisor, Administrator
- Suppression : Administrator uniquement
- Gestion des comptes : Administrator uniquement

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

### Delegation
- Délégation de pouvoirs entre employés
- Périodes de validité

### Workflow
- Processus de validation des demandes
- Assignation des validateurs

## ✨ Nouvelles Fonctionnalités

### v2.0.0
- ✅ **Authentification JWT complète**
- ✅ **Système de permissions par profil**
- ✅ **Validation des données métier**
- ✅ **Gestion d'erreurs centralisée**
- ✅ **Middleware de logging**
- ✅ **Endpoints délégations et workflows**
- ✅ **Tests complets avec authentification**
- ✅ **Documentation améliorée**

## 🚀 Prochaines Étapes

1. **Interface utilisateur** - Frontend React/Vue.js
2. **Notifications** - Système d'alertes email/SMS
3. **Rapports** - Génération de statistiques et exports
4. **API REST avancée** - Filtres, pagination, tri
5. **Tests unitaires** - Couverture complète avec pytest
6. **Déploiement** - Docker et CI/CD

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature
3. Commit les changements
4. Push vers la branche
5. Ouvrir une Pull Request