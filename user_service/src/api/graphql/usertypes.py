import strawberry
from strawberry.federation import type as federation_type
from typing import List  
from strawberry.types import Info
from user_service.src.services import user_service


@strawberry.input
class UserInput:
    mobile_number: str
    password: str
    name: str
    location: str
    email: str
    role_name: str

@strawberry.input
class LoginInput:
    mobile_number: str
    password: str



@strawberry.type
class UserResponse:
    ok: bool
    user_id: int

@strawberry.type
class LoginResponse:
    ok: bool
    token: str
    role: str
    user_id: int


@federation_type(keys=["id"])
class UserDetails:
    id: strawberry.ID
    mobile_number: str
    name: str
    location: str
    email: str
    
    @classmethod
    async def resolve_reference(cls,info: Info, id: strawberry.ID) -> "UserDetails":
        user = await user_service.get_user_by_id_service(int(id))
        if user:
            return cls(
                id=str(user.id),
                mobile_number=user.mobile_number,
                name=user.name,
                location=user.location,
                email=user.email
            )