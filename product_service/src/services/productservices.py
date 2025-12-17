from product_service.src.models.models import Product
from product_service.src.core.database import async_session_maker
from product_service.src.utils.auth import decode_token
from sqlalchemy.future import select

async def create_product_service(input):
    payload = decode_token(input.token)
    if not payload:
        raise Exception("Invalid or expired token")

    user_id = int(payload.get("sub"))
    role = payload.get("role")
    if role != "consumer":
        raise Exception("Only consumers can create products")

    async with async_session_maker() as db:
        product = Product(name=input.name, description=input.description, user_id=user_id)
        db.add(product)
        await db.commit()
        await db.refresh(product)
        return product

async def get_all_products_service():
    async with async_session_maker() as db:
        result = await db.execute(select(Product))
        return result.scalars().all()
