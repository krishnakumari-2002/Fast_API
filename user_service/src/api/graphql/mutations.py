import strawberry
from strawberry.types import Info
from user_service.src.api.graphql.usertypes import UserInput, UserResponse, LoginInput, LoginResponse
from user_service.src.services import user_service

@strawberry.type
class Mutation:

    @strawberry.mutation
    async def create_user(self, input: UserInput, info: Info) -> UserResponse:
        user = await user_service.create_user_service(input)
        return UserResponse(ok=True, user_id=user.id)

    @strawberry.mutation
    async def login_user(self, input: LoginInput, info: Info) -> LoginResponse:
        result = await user_service.login_user_service(input)
        return LoginResponse(
            ok=True,
            token=result["token"],
            role=result["role"],
            user_id=result["user_id"]
        )