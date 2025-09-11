"""Script pour démarrer l'API en mode développement."""

import os
import sys
import uvicorn
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

def check_dependencies():
    """Vérifie que toutes les dépendances sont installées."""
    try:
        import fastapi
        import sqlmodel
        import mysql.connector
        return True
    except ImportError as e:
        print(f"❌ Dépendance manquante: {e}")
        print("💡 Installez les dépendances avec: pip install -r requirements.txt")
        return False

def check_database():
    """Vérifie la connexion à la base de données."""
    try:
        from database import Database
        
        config = {
            "db_user": os.getenv("DB_USER", "root"),
            "db_password": os.getenv("DB_PASSWORD", ""),
            "db_host": os.getenv("DB_HOST", "localhost"),
            "db_port": int(os.getenv("DB_PORT", "3306")),
            "db_name": os.getenv("DB_NAME", "ghs")
        }
        
        database = Database(**config)
        if database.start():
            database.close()
            return True
        else:
            return False
    except Exception as e:
        print(f"❌ Erreur de base de données: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Démarrage de l'API GHS v2.0...")
    
    # Vérifications préalables
    print("🔍 Vérification des dépendances...")
    if not check_dependencies():
        sys.exit(1)
    
    print("🔍 Vérification de la base de données...")
    if not check_database():
        print("❌ Impossible de se connecter à la base de données")
        print("💡 Vérifiez votre configuration dans le fichier .env")
        print("💡 Ou initialisez la base avec: python init_db.py")
        sys.exit(1)
    
    print("✅ Toutes les vérifications sont passées")
    print("\n📖 Documentation disponible sur:")
    print("   - Swagger UI: http://localhost:8000/docs")
    print("   - ReDoc: http://localhost:8000/redoc")
    print("   - Health Check: http://localhost:8000/health")
    print("\n🔐 Comptes de test (si initialisés):")
    print("   - admin / admin123 (Administrator)")
    print("   - supervisor / super123 (Supervisor)")
    print("   - user / user123 (Validator)")
    print("\n⏹️  Appuyez sur Ctrl+C pour arrêter\n")
    
    # Démarrage du serveur
    host = os.getenv("APP_HOST", "0.0.0.0")
    port = int(os.getenv("APP_PORT", "8000"))
    debug = os.getenv("DEBUG", "False").lower() == "true"
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info" if not debug else "debug"
    )