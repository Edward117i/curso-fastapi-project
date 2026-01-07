from fastapi import APIRouter
from models import Transaction, TransactionCreate, TransactionUpdate, Customer
from db import SessionDep
from sqlmodel import select
from fastapi.exceptions import HTTPException
from fastapi import status, Query

router = APIRouter()

#endpoint para crear una transaccion
@router.post("/transactions", status_code=status.HTTP_201_CREATED, tags = ['Transactions'])  
async def create_transaction(transaction_data: TransactionCreate, session: SessionDep):
    transaction_data_dict = transaction_data.model_dump()
    customer = session.get(Customer, transaction_data_dict["customer_id"])
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer does not exist") 
    transaction_db = Transaction.model_validate(transaction_data_dict)
    session.add(transaction_db)
    session.commit()
    session.refresh(transaction_db)
    return transaction_db

#endpoint para listar todas las transacciones, con paginacion 
@router.get("/transactions", status_code=status.HTTP_200_OK, tags = ['Transactions']) 
async def list_transaction(
    session: SessionDep, 
    skip: int = Query(0, description="Registros a omitir"),  
    limit: int = Query(10, description="Nuevos registros"),
):
    query = select(Transaction).offset(skip).limit(limit)
    Transaction_db = session.exec(query).all()
    return Transaction_db

#endpoint para listar una transaccion por id
@router.get("/transactions/{transaction_id}", status_code=status.HTTP_200_OK, tags = ['Transactions']) 
async def list_transaction_by_id(session: SessionDep, transaction_id: int):
    transaction = session.get(Transaction, transaction_id)
    if not transaction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction does not exist") 
    return transaction

