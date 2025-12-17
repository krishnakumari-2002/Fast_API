import strawberry
from typing import List
from strawberry.federation import type as federation_type,field as fed_field
from product_service.src.models.models import Product
from product_service.src.core.database import async_session_maker
from sqlalchemy.future import select

@strawberry.input
class ProductInput:
    name: str
    description: str
    token: str

@strawberry.type  
class ProductResponse:
    id: int
    name: str
    description: str
    user_id: int

@strawberry.type
class ProductList:
    products: List[ProductResponse]

@federation_type(keys=["id"], extend=True)
class UserDetails:
    id: strawberry.ID = fed_field(external=True)

    @strawberry.field
    async def products(self) -> List[ProductResponse]:
        async with async_session_maker() as session:
            result = await session.execute(
                select(Product).where(Product.user_id == int(self.id))
            )
            products = result.scalars().all()
            return [
                ProductResponse(
                    id=p.id,  
                    name=p.name,
                    description=p.description,
                    user_id=p.user_id 
                )
                for p in products
            ]
