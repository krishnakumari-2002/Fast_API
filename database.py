from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base

#----------setup your DB connection infrastructure at app startup------------	Once at app start
#---------sessionmaker	Prepares how to make sessions	Once at app start--------

SQLALCHEMY_DATABASE_URL = "postgresql+asyncpg://postgres:root@localhost/FASTAPI"

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    echo=False  
)

async_session_maker = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base() #creates a base class for your models.
                          #Base tells SQLAlchemy:
                          #"This is a model that should be mapped to a database table."
                          #"Automatically generate table metadata (columns, types, etc) from this class."
