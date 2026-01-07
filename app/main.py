import zoneinfo
from datetime import datetime
from db import SessionDep, create_all_tables
from sqlmodel import select
from typing import Annotated
from fastapi.exceptions import HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi import Depends
from fastapi import status
from fastapi import FastAPI
from fastapi import Request
import time
import os
from dotenv import load_dotenv

load_dotenv()

ADMIN_USER = os.getenv("ADMIN_USER", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

#routers 
from .routers import customers
from .routers import transactions
from .routers import plans
from .routers import invoices


security = HTTPBasic()

def get_current_user(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
    if credentials.username != ADMIN_USER or credentials.password != ADMIN_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Credenciales inválidas",
            headers={"WWW-Authenticate": "Basic"}
        )
    return credentials.username

#app 
app = FastAPI(
    lifespan=create_all_tables, 
    dependencies=[Depends(get_current_user)] # Protege toda la aplicación
) 
app.include_router(customers.router)
app.include_router(transactions.router)
app.include_router(invoices.router)
app.include_router(plans.router)    

#middleware para medir el tiempo de respuesta
@app.middleware("http")
async def log_request_time(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f"Request: {request.url} completed in {process_time:.4f} seconds")
    return response

#Middleware de headers 
@app.middleware("http")
async def log_headers(request: Request, call_next):
    headers = dict(request.headers)
    print(f"Headers: {headers}")
    response = await call_next(request)
    return response

@app.get("/")
async def root(username: Annotated[str, Depends(get_current_user)]):
    return {"message": f"Hola, {username}!"}

#country timezones
country_timezones = {
    "CO": "America/Bogota",
    "MX": "America/Mexico_City",
    "AR": "America/Argentina/Buenos_Aires",
    "BR": "America/Sao_Paulo",
    "PE": "America/Lima",
}

#endpoint para obtener la hora de un pais
@app.get("/time/{iso_code}")
async def get_time_by_iso_code(iso_code: str):
    iso = iso_code.upper()
    timezone_str = country_timezones.get(iso)
    tz = zoneinfo.ZoneInfo(timezone_str)
    return {"time": datetime.now(tz)}
    

