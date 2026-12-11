from app.core.config import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, session, sessionmaker

engine = create_engine(settings.database_url) # engine e database_url = postgres

SessionLocal = sessionmaker(bind=engine)

db = SessionLocal


'''
create_engine(settings.banco_exemplo_url)
create engine utiliza o url fornecido pelo settings para criar uma conexão entre o banco e engine

'''


