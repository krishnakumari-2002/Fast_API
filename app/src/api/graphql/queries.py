import strawberry
from strawberry.types import Info
from typing import List, Optional
from user_types import UserDetails, ProductResponse
from app.src.services import userservices,productservices

@strawberry.type
class Query:

    @strawberry.field
    async def get_user(self, info: Info, user_id: int) -> Optional[UserDetails]:
        user = await userservices.get_user_by_id_service(user_id)
        if user:
            return UserDetails(
                id=user.id,
                mobile_number=user.mobile_number,
                name=user.name,
                location=user.location,
                email=user.email
            )
        return None

    @strawberry.field
    async def get_all_products(self, info: Info) -> List[ProductResponse]:
        products = await productservices.get_all_products_service()
        return [
            ProductResponse(
                id=p.id,
                name=p.name,
                description=p.description,
                user_id=p.user_id
            ) for p in products
        ]
        
        
    @strawberry.field
    async def get_all_user(self, info: Info) -> List[UserDetails]:
        users = await userservices.get_all_user_service()
        return [
            UserDetails(
                id=p.id,
                mobile_number=p.mobile_number,
                name=p.name,
                location=p.location,
                email=p.email
            ) for p in users
        ]

