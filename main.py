"""Application FastAPI pour la gestion des heures supplémentaires (GHS)."""

import os
from contextlib import asynccontextmanager
from typing import List, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select

# Charger les variables d'environnement
load_dotenv()

from database import Database
from models import (
    Service, ServiceCreate, ServiceUpdate, ServiceRead,
    Employee, EmployeeCreate, EmployeeUpdate, EmployeeRead,
    Account, AccountCreate, AccountUpdate, AccountRead, AccountLogin,
    Request, RequestCreate, RequestUpdate, RequestRead,
    Delegation, DelegationCreate, DelegationUpdate, DelegationRead,
    Workflow, WorkflowCreate, WorkflowUpdate, WorkflowRead
)
from auth import (
    init_auth, authenticate_user, create_access_token, get_password_hash,
    get_current_active_user, require_profile
)

# Configuration de la base de données
DB_CONFIG = {
    "db_user": os.getenv("DB_USER", "root"),
    "db_password": os.getenv("DB_PASSWORD", ""),
    "db_host": os.getenv("DB_HOST", "localhost"),
    "db_port": int(os.getenv("DB_PORT", "3306")),
    "db_name": os.getenv("DB_NAME", "ghs")
}

# Instance de base de données
database = Database(**DB_CONFIG)

# Initialiser l'authentification
init_auth(database)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestionnaire de cycle de vie de l'application."""
    # Démarrage
    if not database.start():
        raise RuntimeError("Impossible de se connecter à la base de données")
    yield
    # Arrêt
    database.close()


# Création de l'application FastAPI
app = FastAPI(
    title="GHS API",
    description="API pour la gestion des heures supplémentaires",
    version="1.0.0",
    lifespan=lifespan
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # À configurer selon vos besoins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_session() -> Session:
    """Dépendance pour obtenir une session de base de données."""
    return next(database.get_session())


# ============================================================================
# ENDPOINTS SERVICES
# ============================================================================

@app.get("/services", response_model=List[ServiceRead], tags=["Services"])
def get_services(session: Session = Depends(get_session)):
    """Récupère tous les services."""
    services = session.exec(select(Service)).all()
    return services


@app.get("/services/{service_id}", response_model=ServiceRead, tags=["Services"])
def get_service(service_id: int, session: Session = Depends(get_session)):
    """Récupère un service par son ID."""
    service = session.get(Service, service_id)
    if not service:
        raise HTTPException(status_code=404, detail="Service non trouvé")
    return service


@app.post("/services", response_model=ServiceRead, tags=["Services"])
def create_service(service: ServiceCreate, session: Session = Depends(get_session)):
    """Crée un nouveau service."""
    db_service = Service.model_validate(service)
    session.add(db_service)
    session.commit()
    session.refresh(db_service)
    return db_service


@app.put("/services/{service_id}", response_model=ServiceRead, tags=["Services"])
def update_service(
    service_id: int, 
    service: ServiceUpdate, 
    session: Session = Depends(get_session)
):
    """Met à jour un service."""
    db_service = session.get(Service, service_id)
    if not db_service:
        raise HTTPException(status_code=404, detail="Service non trouvé")
    
    service_data = service.model_dump(exclude_unset=True)
    for key, value in service_data.items():
        setattr(db_service, key, value)
    
    session.add(db_service)
    session.commit()
    session.refresh(db_service)
    return db_service


@app.delete("/services/{service_id}", tags=["Services"])
def delete_service(service_id: int, session: Session = Depends(get_session)):
    """Supprime un service."""
    service = session.get(Service, service_id)
    if not service:
        raise HTTPException(status_code=404, detail="Service non trouvé")
    
    session.delete(service)
    session.commit()
    return {"message": "Service supprimé avec succès"}


# ============================================================================
# ENDPOINTS EMPLOYEES
# ============================================================================

@app.get("/employees", response_model=List[EmployeeRead], tags=["Employees"])
def get_employees(session: Session = Depends(get_session)):
    """Récupère tous les employés."""
    employees = session.exec(select(Employee)).all()
    return employees


@app.get("/employees/{employee_id}", response_model=EmployeeRead, tags=["Employees"])
def get_employee(employee_id: int, session: Session = Depends(get_session)):
    """Récupère un employé par son ID."""
    employee = session.get(Employee, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employé non trouvé")
    return employee


@app.post("/employees", response_model=EmployeeRead, tags=["Employees"])
def create_employee(employee: EmployeeCreate, session: Session = Depends(get_session)):
    """Crée un nouvel employé."""
    db_employee = Employee.model_validate(employee)
    session.add(db_employee)
    session.commit()
    session.refresh(db_employee)
    return db_employee


@app.put("/employees/{employee_id}", response_model=EmployeeRead, tags=["Employees"])
def update_employee(
    employee_id: int, 
    employee: EmployeeUpdate, 
    session: Session = Depends(get_session)
):
    """Met à jour un employé."""
    db_employee = session.get(Employee, employee_id)
    if not db_employee:
        raise HTTPException(status_code=404, detail="Employé non trouvé")
    
    employee_data = employee.model_dump(exclude_unset=True)
    for key, value in employee_data.items():
        setattr(db_employee, key, value)
    
    session.add(db_employee)
    session.commit()
    session.refresh(db_employee)
    return db_employee


@app.delete("/employees/{employee_id}", tags=["Employees"])
def delete_employee(employee_id: int, session: Session = Depends(get_session)):
    """Supprime un employé."""
    employee = session.get(Employee, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employé non trouvé")
    
    session.delete(employee)
    session.commit()
    return {"message": "Employé supprimé avec succès"}


# ============================================================================
# ENDPOINTS ACCOUNTS
# ============================================================================

@app.get("/accounts", response_model=List[AccountRead], tags=["Accounts"])
def get_accounts(session: Session = Depends(get_session)):
    """Récupère tous les comptes."""
    accounts = session.exec(select(Account)).all()
    return accounts


@app.get("/accounts/{account_id}", response_model=AccountRead, tags=["Accounts"])
def get_account(account_id: int, session: Session = Depends(get_session)):
    """Récupère un compte par son ID."""
    account = session.get(Account, account_id)
    if not account:
        raise HTTPException(status_code=404, detail="Compte non trouvé")
    return account


@app.post("/accounts", response_model=AccountRead, tags=["Accounts"])
def create_account(account: AccountCreate, session: Session = Depends(get_session)):
    """Crée un nouveau compte."""
    db_account = Account.model_validate(account)
    session.add(db_account)
    session.commit()
    session.refresh(db_account)
    return db_account


# ============================================================================
# ENDPOINTS REQUESTS
# ============================================================================

@app.get("/requests", response_model=List[RequestRead], tags=["Requests"])
def get_requests(session: Session = Depends(get_session)):
    """Récupère toutes les demandes."""
    requests = session.exec(select(Request)).all()
    return requests


@app.get("/requests/{request_id}", response_model=RequestRead, tags=["Requests"])
def get_request(request_id: int, session: Session = Depends(get_session)):
    """Récupère une demande par son ID."""
    request = session.get(Request, request_id)
    if not request:
        raise HTTPException(status_code=404, detail="Demande non trouvée")
    return request


@app.post("/requests", response_model=RequestRead, tags=["Requests"])
def create_request(request: RequestCreate, session: Session = Depends(get_session)):
    """Crée une nouvelle demande."""
    db_request = Request.model_validate(request)
    session.add(db_request)
    session.commit()
    session.refresh(db_request)
    return db_request


@app.put("/requests/{request_id}", response_model=RequestRead, tags=["Requests"])
def update_request(
    request_id: int, 
    request: RequestUpdate, 
    session: Session = Depends(get_session)
):
    """Met à jour une demande."""
    db_request = session.get(Request, request_id)
    if not db_request:
        raise HTTPException(status_code=404, detail="Demande non trouvée")
    
    request_data = request.model_dump(exclude_unset=True)
    for key, value in request_data.items():
        setattr(db_request, key, value)
    
    session.add(db_request)
    session.commit()
    session.refresh(db_request)
    return db_request


# ============================================================================
# ENDPOINT DE SANTÉ
# ============================================================================

@app.get("/health", tags=["Health"])
def health_check():
    """Vérification de l'état de l'API."""
    return {"status": "healthy", "message": "GHS API is running"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)