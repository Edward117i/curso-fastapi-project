from fastapi import APIRouter
from models import Plan, PlanUpdate
from db import SessionDep
from sqlmodel import select
from fastapi.exceptions import HTTPException
from fastapi import status

router = APIRouter()

#endpoint para crear un plan
@router.post("/plans", status_code=status.HTTP_201_CREATED, tags = ['Plans'])
async def create_plan(plan_data: Plan, session: SessionDep):
    plan_db = Plan.model_validate(plan_data.model_dump())
    session.add(plan_db)    
    session.commit()
    session.refresh(plan_db)
    return plan_db

#endpoint para listar todos los planes
@router.get("/plans", status_code=status.HTTP_200_OK, tags = ['Plans'])
async def list_plan(session: SessionDep):
    query = select(Plan)
    Plan_db = session.exec(query).all()
    return Plan_db

#endpoint para listar los planes activos
@router.get("/plans/active", status_code=status.HTTP_200_OK, tags = ['Plans'])
async def list_active_plan(session: SessionDep):
    query = select(Plan).where(Plan.is_active == True)
    Plan_db = session.exec(query).all()
    return Plan_db

#endpoint para listar los planes inactivos
@router.get("/plans/inactive", status_code=status.HTTP_200_OK, tags = ['Plans'])
async def list_inactive_plan(session: SessionDep):
    query = select(Plan).where(Plan.is_active == False)
    Plan_db = session.exec(query).all()
    return Plan_db

#endpoint para obtener un plan por ID
@router.get("/plans/{plan_id}", status_code=status.HTTP_200_OK, tags = ['Plans'])
async def get_plan(plan_id: int, session: SessionDep):
    plan_db = session.get(Plan, plan_id)
    if not plan_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Plan no encontrado")
    return plan_db

#endpoint para actualizar un plan
@router.patch("/plans/{plan_id}", status_code=status.HTTP_200_OK, tags = ['Plans'])
async def update_plan(plan_id: int, plan_data: PlanUpdate, session: SessionDep):
    plan_db = session.get(Plan, plan_id)
    if not plan_db:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Plan no encontrado")
    
    # Actualizar solo los campos que se enviaron
    plan_update_data = plan_data.model_dump(exclude_unset=True)
    for key, value in plan_update_data.items():
        setattr(plan_db, key, value)
    
    session.add(plan_db)
    session.commit()
    session.refresh(plan_db)
    return plan_db