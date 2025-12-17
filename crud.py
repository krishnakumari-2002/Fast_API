from multiprocessing import get_context
from graphene import Field, String
import graphene
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from auth import create_access_token,verify_password
import models

async def create_user(
    db: AsyncSession,
    mobile_number: str,
    hashed_password: str,
    name: str,
    location: str,
    email: str,
    role_name: str
):

    user = models.User(
        mobile_number=mobile_number,
        hashed_password=hashed_password,
        name=name,
        location=location,
        email=email
    )
    db.add(user)
    await db.flush() # DB gives account number → ACC1001(like creating the userid and assign that id)
  
    result = await db.execute(
        select(models.Role.id).where(models.Role.role_name == role_name)
    )
    role_id = result.scalars().first() #Find Platinum card = ID 2(get only the userid for that user)

    if not role_id:
        raise Exception(f"Role '{role_name}' not found")
    role_mapping = models.RoleMapping(
        user_id=user.id,
        role_id=role_id
    )
    db.add(role_mapping)

    await db.commit()
    await db.refresh(user)

    return user


async def create_product(db: AsyncSession, name: str, description: str, user_id: int):
    product = models.Product(name=name, description=description, user_id=user_id)
    db.add(product)
    await db.commit()
    await db.refresh(product)
    return product


async def login_user(db: AsyncSession, mobile_number: str, password: str):
    result = await db.execute(select(models.User).where(models.User.mobile_number == mobile_number))
    user = result.scalars().first()

    if not user or not verify_password(password, user.hashed_password):
        raise Exception("Invalid mobile number or password")

    result = await db.execute(
        select(models.Role.role_name).join(models.RoleMapping).where(models.RoleMapping.user_id == user.id))
    role_name = result.scalars().first()

    if not role_name:
        raise Exception("User does not have a role assigned")

    token = create_access_token({
        "sub": str(user.id),
        "role": role_name
    })

    return {
        "user_id": user.id,
        "role": role_name,
        "token": token
    }