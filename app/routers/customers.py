from models import Customer, CustomerCreate, CustomerUpdate, Plan
from db import SessionDep
from fastapi import HTTPException, status, Query
from sqlalchemy.exc import IntegrityError
from fastapi import APIRouter
from sqlmodel import select
from models import CustomerPlan
from models import StatusEnum

router = APIRouter()


#endpoint para crear un cliente
@router.post("/customers", response_model=Customer, tags=["Customers"], status_code=status.HTTP_201_CREATED)
async def create_customer(customer_data: CustomerCreate, session: SessionDep):
    customer = Customer(**customer_data.model_dump())
    session.add(customer)
    try:
        session.commit()
        session.refresh(customer)
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="This email is already registered"
        )
    return customer

#endpoint para leer un cliente
@router.get("/customers/{customer_id}", response_model=Customer, tags=["Customers"], status_code=status.HTTP_200_OK)
async def read_customer(customer_id: int, session: SessionDep):
    customer_db = session.get(Customer, customer_id)
    if not customer_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer does not exist")
    return customer_db

#endpoint para eliminar un cliente
@router.delete("/customers/{customer_id}", tags=["Customers"], status_code=status.HTTP_204_NO_CONTENT)
async def delete_customer(customer_id: int, session: SessionDep):
    customer_db = session.get(Customer, customer_id)
    if not customer_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer does not exist")
    session.delete(customer_db)
    session.commit()
    return {"detail": "Customer deleted successfully"}

#endpoint para actualizar un cliente
@router.patch("/customers/{customer_id}", response_model=Customer, tags=["Customers"], status_code=status.HTTP_201_CREATED)
async def update_customer(customer_id: int, customer_data: CustomerUpdate, session: SessionDep):
    customer_db = session.get(Customer, customer_id)
    if not customer_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer does not exist")
    customer_data_dict = customer_data.model_dump(exclude_unset=True)
    customer_db.sqlmodel_update(customer_data_dict)
    session.add(customer_db)
    try:
        session.commit()
        session.refresh(customer_db)
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="This email is already registered to another customer"
        )
    return customer_db

#endpoint para listar todos los clientes
@router.get("/customers", response_model=list[Customer], tags=["Customers"], status_code=status.HTTP_200_OK)
async def list_customer(session: SessionDep): #
    return session.exec(select(Customer)).all()

#endpoint para suscribir un cliente a un plan
@router.post("/customers/{customer_id}/plans/{plan_id}", tags=["Customers"], status_code=status.HTTP_201_CREATED)
async def subscribe_customer(customer_id: int, plan_id: int, session: SessionDep, plan_status: StatusEnum = Query()):
    customer_db = session.get(Customer, customer_id)
    plan_db = session.get(Plan, plan_id)
    if not customer_db or not plan_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer or Plan does not exist")
    customer_plan = CustomerPlan(customer_id=customer_db.id, plan_id=plan_db.id, status=plan_status)
    session.add(customer_plan)
    session.commit()
    session.refresh(customer_plan)
    return customer_plan

#endpoint para listar todos los planes de un cliente
@router.get("/customers/{customer_id}/plans", response_model=list[Plan], tags=["Customers"], status_code=status.HTTP_200_OK)
async def list_customer_plans(customer_id: int, session: SessionDep, plan_status: StatusEnum = Query()):
    customer_db = session.get(Customer, customer_id)

    if not customer_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer does not exist")
    query = (
        select(CustomerPlan)
        .where(CustomerPlan.customer_id == customer_id)
        .where(CustomerPlan.status == plan_status)
        )
    plans = session.exec(query).all()
    return plans

 
#endpoint para listar todos los clientes de un plan
@router.get("/plans/{plan_id}/customers", response_model=list[Customer], tags=["Plans"], status_code=status.HTTP_200_OK)
async def list_plan_customers(plan_id: int, session: SessionDep):
    plan_db = session.get(Plan, plan_id)
    if not plan_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Plan does not exist")
    return plan_db.customers


