from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from app.src.core.database import Base

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, index=True)
    mobile_number = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    name = Column(String)
    location = Column(String)
    email = Column(String, unique=True, index=True)
    role_mappings = relationship("RoleMapping", back_populates="user")
    products = relationship("Product", back_populates="user")

class Role(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, index=True)
    role_name = Column(String, unique=True)
    role_mappings = relationship("RoleMapping", back_populates="role")

class RoleMapping(Base):
    __tablename__ = 'role_mappings'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="NO ACTION"))
    role_id = Column(Integer, ForeignKey("roles.id", ondelete="NO ACTION"))
    user = relationship("User", back_populates="role_mappings")
    role = relationship("Role", back_populates="role_mappings")

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="NO ACTION"))
    user = relationship("User", back_populates="products")
