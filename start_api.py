"""Script pour démarrer l'API en mode développement."""

import uvicorn
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

if __name__ == "__main__":
    print("🚀 Démarrage de l'API GHS...")
    print("📖 Documentation disponible sur:")
    print("   - Swagger UI: http://localhost:8000/docs")
    print("   - ReDoc: http://localhost:8000/redoc")
    print("   - Health Check: http://localhost:8000/health")
    print("\n⏹️  Appuyez sur Ctrl+C pour arrêter\n")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )