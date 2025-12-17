import strawberry
from strawberry.types import Info
from user_types import UserInput, UserResponse, LoginInput, LoginResponse, ProductInput, ProductResponse
from app.src.services import userservices,productservices

@strawberry.type
class Mutation:

    @strawberry.mutation
    async def create_user(self, input: UserInput, info: Info) -> UserResponse:
        user = await userservices.create_user_service(input)
        return UserResponse(ok=True, user_id=user.id)

    @strawberry.mutation
    async def login_user(self, input: LoginInput, info: Info) -> LoginResponse:
        result = await userservices.login_user_service(input)
        return LoginResponse(
            ok=True,
            token=result["token"],
            role=result["role"],
            user_id=result["user_id"]
        )

    @strawberry.mutation
    async def create_product(self, input: ProductInput, info: Info) -> ProductResponse:
        product = await productservices.create_product_service(input)
        return ProductResponse(
            id=product.id,
            name=product.name,
            description=product.description,
            user_id=product.user_id
        )
    