from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = 'sqlite:///./my_database.db'

engine = create_engine(DATABASE_URL,echo=True)

SessionCreator = sessionmaker(engine = engine,autoflush=False)

class Base(DeclarativeBase):
    pass