from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from product_service.src.core.database import Base

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    user_id = Column(Integer,nullable=False)
   
