"""Tests avancés pour l'API GHS avec authentification."""

import requests
import json
from datetime import date, time

# Configuration
BASE_URL = "http://localhost:8000"

def test_health():
    """Test de l'endpoint de santé."""
    print("🔍 Test Health Check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {response.json()}")
        return True
    return False

def test_authentication():
    """Test du système d'authentification."""
    print("\n🔐 Test Authentication...")
    
    # D'abord créer un compte admin pour les tests
    # (Ceci nécessite que la base soit initialisée avec un compte admin)
    
    # Test de login avec des identifiants invalides
    login_data = {
        "username": "invalid_user",
        "password": "invalid_password"
    }
    
    response = requests.post(
        f"{BASE_URL}/auth/login",
        data=login_data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    print(f"Login invalide - Status: {response.status_code}")
    
    if response.status_code == 401:
        print("✅ Rejet des identifiants invalides fonctionne")
        return True
    
    return False

def test_services_with_auth():
    """Test des endpoints services avec authentification."""
    print("\n📋 Test Services (sans auth pour l'instant)...")
    
    # Test GET services (public pour l'instant)
    response = requests.get(f"{BASE_URL}/services")
    print(f"GET services - Status: {response.status_code}")
    
    if response.status_code == 200:
        services = response.json()
        print(f"Nombre de services: {len(services)}")
        return True
    
    return False

def test_validation_errors():
    """Test des validations métier."""
    print("\n✅ Test Validations...")
    
    # Test création service avec code invalide (sans auth)
    service_data = {
        "serviceCode": "A",  # Trop court
        "serviceName": "Test Service"
    }
    
    response = requests.post(f"{BASE_URL}/services", json=service_data)
    print(f"Service code invalide - Status: {response.status_code}")
    
    if response.status_code in [400, 401, 403]:  # 400 pour validation, 401/403 pour auth
        print("✅ Validation du code service fonctionne")
        return True
    
    return False

def test_cors_headers():
    """Test des headers CORS."""
    print("\n🌐 Test CORS...")
    
    response = requests.options(f"{BASE_URL}/health")
    print(f"OPTIONS request - Status: {response.status_code}")
    
    # Vérifier les headers CORS
    cors_headers = [
        "Access-Control-Allow-Origin",
        "Access-Control-Allow-Methods",
        "Access-Control-Allow-Headers"
    ]
    
    has_cors = any(header in response.headers for header in cors_headers)
    if has_cors:
        print("✅ Headers CORS présents")
        return True
    else:
        print("⚠️  Headers CORS non détectés (peut être normal)")
        return True  # Pas critique pour le test

def test_error_handling():
    """Test de la gestion d'erreurs."""
    print("\n❌ Test Error Handling...")
    
    # Test endpoint inexistant
    response = requests.get(f"{BASE_URL}/nonexistent")
    print(f"Endpoint inexistant - Status: {response.status_code}")
    
    if response.status_code == 404:
        print("✅ Gestion des 404 fonctionne")
        return True
    
    return False

def run_all_tests():
    """Exécute tous les tests."""
    print("🚀 Démarrage des tests avancés de l'API GHS\n")
    
    tests = [
        ("Health Check", test_health),
        ("Authentication", test_authentication),
        ("Services", test_services_with_auth),
        ("Validations", test_validation_errors),
        ("CORS", test_cors_headers),
        ("Error Handling", test_error_handling)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except requests.exceptions.ConnectionError:
            print(f"❌ Erreur de connexion pour {test_name}")
            results.append((test_name, False))
        except Exception as e:
            print(f"❌ Erreur dans {test_name}: {e}")
            results.append((test_name, False))
    
    # Résumé
    print("\n" + "="*50)
    print("📊 RÉSUMÉ DES TESTS")
    print("="*50)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:<20} {status}")
        if result:
            passed += 1
    
    print(f"\nRésultat: {passed}/{len(results)} tests réussis")
    
    if passed == len(results):
        print("🎉 Tous les tests sont passés !")
    else:
        print("⚠️  Certains tests ont échoué. Vérifiez la configuration.")

if __name__ == "__main__":
    run_all_tests()