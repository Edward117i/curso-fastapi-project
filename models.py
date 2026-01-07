from pydantic import BaseModel, EmailStr
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from enum import Enum

class StatusEnum(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

class CustomerPlan(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    plan_id: int = Field(foreign_key="plan.id")
    customer_id: int = Field(foreign_key="customer.id")
    status: StatusEnum = Field(default=StatusEnum.ACTIVE) #estado del plan 
    

class PlanBase(SQLModel): #clase base para los modelos de plan
    name: str | None = Field(default=None)
    price: int | None = Field(default=None)
    description: str | None = Field(default=None)
    is_active: bool = Field(default=True)

class PlanUpdate(SQLModel): #clase para actualizar un plan
    name: str | None = None
    price: int | None = None
    description: str | None = None
    is_active: bool | None = None

class Plan(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(default=None)
    price: int = Field(default=None)
    description: str = Field(default=None)
    is_active: bool = Field(default=True)
    customers: list['Customer'] = Relationship(back_populates="plans", link_model=CustomerPlan)

class CustomerBase(SQLModel): #clase base para los modelos
    name: str | None = Field(default=None)
    description: str | None = Field(default=None)
    email: EmailStr | None = Field(default=None, sa_column_kwargs={"unique": True})
    age: int | None = Field(default=None)
    phone_number: str | None = Field(default=None)


class CustomerCreate(CustomerBase): #clase para crear un cliente
    pass

class CustomerUpdate(CustomerBase): #clase para actualizar un cliente
    pass

class Customer(CustomerBase, table=True): #clase para la tabla de clientes
    id: int | None = Field(default=None, primary_key=True)
    transactions: list['Transaction'] = Relationship(back_populates="customer") #relacion entre cliente y transaccion
    plans: list[Plan] = Relationship(back_populates="customers", link_model=CustomerPlan)


class TransactionBase(SQLModel): #clase base para los modelos
    ammount: int
    description: str #clase base para los modelos

class Transaction(TransactionBase, table=True): #clase para la tabla de transacciones
    id: int | None = Field(default=None, primary_key=True)
    customer_id: int = Field(foreign_key="customer.id") #relacion entre transaccion y cliente
    customer: Customer = Relationship(back_populates="transactions") #relacion entre transaccion y cliente

class TransactionCreate(TransactionBase): #clase para crear una transaccion
    customer_id: int

class TransactionUpdate(TransactionBase): #clase para actualizar una transaccion
    customer_id: int

class Invoice(BaseModel): #clase para la tabla de facturas
    id: int = Field(primary_key=True)
    customer_id: int = Field(foreign_key="customer.id") #relacion entre factura y cliente
    transactions: list[Transaction] = Field(foreign_key="transaction.id") #relacion entre factura y transaccion
    total: int

    @property
    def ammount_total(self): #propiedad para calcular el total de las transacciones
        return sum(transaction.ammount for transaction in self.transactions) #suma de las transacciones