import strawberry
from strawberry.types import Info
from product_service.src.api.graphql.usertypes import ProductInput, ProductResponse
from product_service.src.services import productservices

@strawberry.type
class Mutation:
    
    @strawberry.mutation
    async def create_product(self, input: ProductInput, info: Info) -> ProductResponse:
        product = await productservices.create_product_service(input)
        return ProductResponse(
            id=product.id,
            name=product.name,
            description=product.description,
            user_id=product.user_id
        )
