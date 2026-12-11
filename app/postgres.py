from app.core.config import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from fastapi import Depends

engine = create_engine(settings.database_url) # engine e database_url = postgres

SessionLocal = sessionmaker(bind=engine)

def get_db():

    db = SessionLocal

    try:
        yield db
        
    finally:
        db.close()

'''
create_engine(settings.banco_exemplo_url)
create engine utiliza o url fornecido pelo settings para criar uma conexão entre o banco e engine

'''


