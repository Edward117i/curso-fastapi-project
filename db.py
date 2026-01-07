from fastapi import FastAPI
from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, create_engine, SQLModel

sqlite_name = "db.sqlite3" #nombre de la base de datos
sqlite_url = f"sqlite:///{sqlite_name}" #url de la base de datos

engine = create_engine(sqlite_url) #crea la base de datos


import contextlib

@contextlib.asynccontextmanager
async def create_all_tables(app: FastAPI): #crea las tablas si no existen
    SQLModel.metadata.create_all(engine)
    yield


def get_session(): #obtiene la sesion
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)] #dependencia de la sesion