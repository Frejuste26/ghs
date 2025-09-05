"""Tests complets pour l'API GHS."""

import requests
import json
from datetime import date, time, datetime

# Configuration
BASE_URL = "http://localhost:8000"
TEST_TOKEN = None


def get_auth_headers():
    """Retourne les headers d'authentification."""
    if TEST_TOKEN:
        return {"Authorization": f"Bearer {TEST_TOKEN}"}
    return {}


def test_health():
    """Test de l'endpoint de santé."""
    print("=== Test Health Check ===")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    return response.status_code == 200


def test_authentication():
    """Test de l'authentification."""
    global TEST_TOKEN
    print("\n=== Test Authentication ===")
    
    # D'abord créer un service et un employé pour les tests
    service_data = {
        "serviceCode": "TEST001",
        "serviceName": "Service Test"
    }
    service_response = requests.post(f"{BASE_URL}/services", json=service_data)
    
    if service_response.status_code != 200:
        print("Erreur lors de la création du service de test")
        return False
    
    service_id = service_response.json()["serviceID"]
    
    # Créer un employé
    employee_data = {
        "employeeNumber": "TEST001",
        "lastName": "Test",
        "firstName": "User",
        "serviceID": service_id,
        "contractType": "CDI"
    }
    employee_response = requests.post(f"{BASE_URL}/employees", json=employee_data)
    
    if employee_response.status_code != 200:
        print("Erreur lors de la création de l'employé de test")
        return False
    
    employee_id = employee_response.json()["employeeID"]
    
    # Créer un compte
    account_data = {
        "employeeID": employee_id,
        "username": "testuser",
        "password": "testpass123",
        "profile": "Administrator"
    }
    account_response = requests.post(f"{BASE_URL}/accounts", json=account_data)
    
    if account_response.status_code != 200:
        print("Erreur lors de la création du compte de test")
        return False
    
    # Tenter la connexion
    login_data = {
        "username": "testuser",
        "password": "testpass123"
    }
    login_response = requests.post(
        f"{BASE_URL}/auth/login",
        data=login_data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    if login_response.status_code == 200:
        token_data = login_response.json()
        TEST_TOKEN = token_data["access_token"]
        print(f"Connexion réussie! Token obtenu.")
        return True
    else:
        print(f"Échec de la connexion: {login_response.status_code}")
        print(f"Response: {login_response.text}")
        return False


def test_services_with_auth():
    """Test des services avec authentification."""
    print("\n=== Test Services (avec auth) ===")
    
    headers = get_auth_headers()
    headers["Content-Type"] = "application/json"
    
    # Créer un service
    service_data = {
        "serviceCode": "AUTH001",
        "serviceName": "Service avec Auth",
        "description": "Service créé avec authentification",
        "manager": "Manager Test"
    }
    
    response = requests.post(f"{BASE_URL}/services", json=service_data, headers=headers)
    print(f"Créer service avec auth: {response.status_code}")
    
    if response.status_code == 200:
        service = response.json()
        print(f"Service créé: {service['serviceName']}")
        return True
    else:
        print(f"Erreur: {response.text}")
        return False


def test_requests():
    """Test des demandes d'heures supplémentaires."""
    print("\n=== Test Requests ===")
    
    headers = get_auth_headers()
    headers["Content-Type"] = "application/json"
    
    # D'abord récupérer un employé existant
    employees_response = requests.get(f"{BASE_URL}/employees", headers=headers)
    if employees_response.status_code != 200 or not employees_response.json():
        print("Aucun employé trouvé pour créer une demande")
        return False
    
    employee_id = employees_response.json()[0]["employeeID"]
    
    # Créer une demande
    request_data = {
        "employeeID": employee_id,
        "requestDate": "2024-12-31",
        "startAt": "08:00:00",
        "endAt": "18:00:00",
        "comment": "Demande de test"
    }
    
    response = requests.post(f"{BASE_URL}/requests", json=request_data, headers=headers)
    print(f"Créer demande: {response.status_code}")
    
    if response.status_code == 200:
        request = response.json()
        print(f"Demande créée: ID {request['requestID']}")
        return True
    else:
        print(f"Erreur: {response.text}")
        return False


def test_delegations():
    """Test des délégations."""
    print("\n=== Test Delegations ===")
    
    headers = get_auth_headers()
    headers["Content-Type"] = "application/json"
    
    # Récupérer les employés existants
    employees_response = requests.get(f"{BASE_URL}/employees", headers=headers)
    if employees_response.status_code != 200:
        print("Erreur lors de la récupération des employés")
        return False
    
    employees = employees_response.json()
    if len(employees) < 2:
        print("Pas assez d'employés pour créer une délégation")
        return False
    
    # Créer une délégation
    delegation_data = {
        "delegatedBy": employees[0]["employeeID"],
        "delegatedTo": employees[1]["employeeID"],
        "startAt": "2024-01-01",
        "endAt": "2024-01-31"
    }
    
    response = requests.post(f"{BASE_URL}/delegations", json=delegation_data, headers=headers)
    print(f"Créer délégation: {response.status_code}")
    
    if response.status_code == 200:
        delegation = response.json()
        print(f"Délégation créée: ID {delegation['delegationID']}")
        return True
    else:
        print(f"Erreur: {response.text}")
        return False


def test_error_handling():
    """Test de la gestion d'erreurs."""
    print("\n=== Test Error Handling ===")
    
    # Test avec un ID inexistant
    response = requests.get(f"{BASE_URL}/services/99999")
    print(f"Service inexistant: {response.status_code}")
    
    # Test avec des données invalides
    headers = get_auth_headers()
    headers["Content-Type"] = "application/json"
    
    invalid_service = {
        "serviceCode": "",  # Code vide (invalide)
        "serviceName": "Test"
    }
    
    response = requests.post(f"{BASE_URL}/services", json=invalid_service, headers=headers)
    print(f"Données invalides: {response.status_code}")
    
    return True


def run_all_tests():
    """Exécute tous les tests."""
    print("🚀 Démarrage des tests complets de l'API GHS\n")
    
    tests = [
        ("Health Check", test_health),
        ("Authentication", test_authentication),
        ("Services with Auth", test_services_with_auth),
        ("Requests", test_requests),
        ("Delegations", test_delegations),
        ("Error Handling", test_error_handling),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
            print(f"✅ {test_name}: {'PASS' if result else 'FAIL'}")
        except Exception as e:
            results.append((test_name, False))
            print(f"❌ {test_name}: ERROR - {e}")
    
    print(f"\n📊 Résultats des tests:")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    print(f"   Réussis: {passed}/{total}")
    
    if passed == total:
        print("🎉 Tous les tests sont passés!")
    else:
        print("⚠️  Certains tests ont échoué.")


if __name__ == "__main__":
    try:
        run_all_tests()
    except requests.exceptions.ConnectionError:
        print("❌ Erreur: Impossible de se connecter à l'API.")
        print("   Assurez-vous que l'API est démarrée sur http://localhost:8000")
    except Exception as e:
        print(f"❌ Erreur inattendue: {e}")