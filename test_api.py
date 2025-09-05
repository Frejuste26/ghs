"""Script de test simple pour l'API GHS."""

import requests
import json
from datetime import date, time

# Configuration
BASE_URL = "http://localhost:8000"


def test_health():
    """Test de l'endpoint de santé."""
    response = requests.get(f"{BASE_URL}/health")
    print(f"Health check: {response.status_code} - {response.json()}")


def test_services():
    """Test des endpoints services."""
    print("\n=== Test Services ===")

    # Créer un service
    service_data = {
        "serviceCode": "IT001",
        "serviceName": "Service Informatique",
        "description": "Service de gestion informatique",
        "manager": "Jean Dupont",
    }

    response = requests.post(f"{BASE_URL}/services", json=service_data)
    print(f"Créer service: {response.status_code}")
    if response.status_code == 200:
        service = response.json()
        print(f"Service créé: {service}")

        # Récupérer tous les services
        response = requests.get(f"{BASE_URL}/services")
        print(
            f"Liste services: {response.status_code} - {len(response.json())} services"
        )

        # Récupérer un service spécifique
        service_id = service["serviceID"]
        response = requests.get(f"{BASE_URL}/services/{service_id}")
        print(f"Récupérer service {service_id}: {response.status_code}")


def test_employees():
    """Test des endpoints employés."""
    print("\n=== Test Employees ===")

    # D'abord créer un service pour l'employé
    service_data = {"serviceCode": "HR001", "serviceName": "Ressources Humaines"}
    service_response = requests.post(f"{BASE_URL}/services", json=service_data)

    if service_response.status_code == 200:
        service_id = service_response.json()["serviceID"]

        # Créer un employé
        employee_data = {
            "employeeNumber": "EMP001",
            "lastName": "Martin",
            "firstName": "Pierre",
            "serviceID": service_id,
            "contractType": "CDI",
            "contact": "0123456789",
            "birthdate": "1990-01-15",
        }

        response = requests.post(f"{BASE_URL}/employees", json=employee_data)
        print(f"Créer employé: {response.status_code}")
        if response.status_code == 200:
            employee = response.json()
            print(f"Employé créé: {employee}")


if __name__ == "__main__":
    try:
        test_health()
        test_services()
        test_employees()
        print("\n✅ Tests terminés avec succès!")
    except requests.exceptions.ConnectionError:
        print(
            "❌ Erreur: Impossible de se connecter à l'API. Assurez-vous qu'elle est démarrée."
        )
    except Exception as e:
        print(f"❌ Erreur lors des tests: {e}")
