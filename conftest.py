import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel

from app.main import app, get_current_user
from db import get_session
from models import Customer, Plan, Transaction

sqlite_url = "sqlite://"

engine = create_engine(
    sqlite_url,
    connect_args={"check_same_thread": False}, 
    poolclass=StaticPool,
)


@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        return session
    
    def get_current_user_override():
        return "Edward"

    app.dependency_overrides[get_session] = get_session_override
    app.dependency_overrides[get_current_user] = get_current_user_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()

# fixture para crear un customer
@pytest.fixture(name="customer")
def customer_fixture(session: Session):
    customer = Customer(
    name="Edward",
    description="Estudiante Platzi", 
    email="sampatbm3@gmail.com", 
    phone_number="123456789", 
    age=26)
    session.add(customer)
    session.commit()
    yield customer

# fixture para crear un plan
@pytest.fixture(name="plan")
def plan_fixture(session: Session):
    plan = Plan(
        name="Plan Básico",
        price=100,
        description="Ideal para empezar",
        is_active=True
    )
    session.add(plan)
    session.commit()
    yield plan

# fixture para crear una transaccion
@pytest.fixture(name="transaction")
def transaction_fixture(session: Session, customer: Customer):
    transaction = Transaction(
        ammount=50,
        description="Pago de prueba",
        customer_id=customer.id
    )
    session.add(transaction)
    session.commit()
    yield transaction


 