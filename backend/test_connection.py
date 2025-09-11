"""Script de test de connexion à la base de données."""

import os
from database import Database


def test_connection():
    """Test de connexion à la base de données."""
    print("🔍 Test de connexion à la base de données...")

    # Configuration directe (remplacez par vos vraies valeurs)
    config = {
        "db_user": "root",
        "db_password": "Root@MySQLAdmin12",  # Remplacez par votre mot de passe
        "db_host": "localhost",
        "db_port": 5080,
        "db_name": "ghs",
    }

    print(f"📋 Configuration:")
    print(f"   - Utilisateur: {config['db_user']}")
    print(f"   - Hôte: {config['db_host']}")
    print(f"   - Port: {config['db_port']}")
    print(f"   - Base de données: {config['db_name']}")
    print(f"   - Mot de passe: {'***' if config['db_password'] else '(vide)'}")

    # Test de connexion
    try:
        database = Database(**config)
        if database.start():
            print("✅ Connexion réussie !")
            database.close()
            return True
        else:
            print("❌ Échec de la connexion")
            return False
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False


if __name__ == "__main__":
    test_connection()
