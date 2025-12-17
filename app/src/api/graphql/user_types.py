import strawberry
from typing import List  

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

@strawberry.input
class ProductInput:
    name: str
    description: str
    token: str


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

@strawberry.type
class ProductResponse:
    id: int
    name: str
    description: str
    user_id: int

@strawberry.type
class ProductList:
    products: List[ProductResponse]   

@strawberry.type
class UserDetails:
    id: int
    mobile_number: str
    name: str
    location: str
    email: str
