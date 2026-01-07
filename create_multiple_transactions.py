from sqlmodel import Session, select
from db import engine
from models import Customer, Transaction

with Session(engine) as session:
    # 1. Buscar si el cliente ya existe por su email
    email_to_find = "sampatbm3@gmail.com"
    statement = select(Customer).where(Customer.email == email_to_find)
    customer = session.exec(statement).first()

    if not customer:
        print(f"Creando nuevo cliente: {email_to_find}")
        customer = Customer(
            name="Edward",
            description="Estudiante Platzi",
            email=email_to_find,
            age=26,
        )
        session.add(customer)
        session.commit()
        session.refresh(customer)
    else:
        print(f"Cliente ya existe: {customer.name} ({customer.email})")

    # 2. Crear las transacciones para ese cliente
    print(f"Creando 100 transacciones para el cliente ID: {customer.id}...")
    for x in range(100):
        session.add(
            Transaction(
                customer_id=customer.id,
                description=f"Test number {x}",
                ammount=10 * x,
            )
        )
    session.commit()
    print("¡Éxito! Se han creado las 100 transacciones.")