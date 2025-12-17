import strawberry
from strawberry.types import Info
from typing import List, Optional
from product_service.src.api.graphql.usertypes import ProductResponse
from product_service.src.services import productservices

@strawberry.type
class Query:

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