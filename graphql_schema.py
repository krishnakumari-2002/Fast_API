import graphene
from graphene import ObjectType, String, Int, List, Field
from pydantic import RootModel
from crud import create_product
from models import User as UserModel, Product as ProductModel, RoleMapping, Role
from database import async_session_maker
from sqlalchemy.future import select
from auth import verify_password, create_access_token, decode_token
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class ProductType(graphene.ObjectType):
    id = Int()
    name = String()
    description = String()
    user_id = Int()

class UserType(graphene.ObjectType):
    id = Int()
    mobile_number = String()
    name = String()
    location = String()
    email = String()
    products = List(ProductType)

    async def resolve_products(parent, info):
        async with async_session_maker() as db:
            result = await db.execute(select(ProductModel).where(ProductModel.user_id == parent.id))
            return [ProductType(id=p.id, name=p.name, description=p.description) for p in result.scalars().all()]

class CreateUser(graphene.Mutation):
    class Arguments:
        mobile_number = String(required=True)
        password = String(required=True)
        name = String()
        location = String()
        email = String()
        role_name = String(required=True)

    ok = graphene.Boolean()
    user_id = graphene.Int()

    async def mutate(self, info, mobile_number, password, name=None, location=None, email=None, role_name=None):
        async with async_session_maker() as db:
            hashed = pwd_context.hash(password)
            from crud import create_user
            user = await create_user(db, mobile_number, hashed, name, location, email, role_name)
            return CreateUser(ok=True, user_id=user.id)



class CreateProduct(graphene.Mutation):
    class Arguments:
        name = String(required=True)
        description = String(required=True)
        token = String(required=True)

    product = Field(ProductType)

    async def mutate(self, info, name, description, token):
        payload = decode_token(token)
        if not payload:
            raise Exception("Invalid or expired token")

        user_id = int(payload.get("sub"))  
        role = payload.get("role")

        if role != "consumer":
            raise Exception("Only consumers can create products")

        async with async_session_maker() as db:
            product = await create_product(db, name, description, user_id)

        return CreateProduct(
            product=ProductType(
                id=product.id,
                name=product.name,
                description=product.description,
                user_id=product.user_id   
            )
        )



class LoginUser(graphene.Mutation):
    class Arguments:
        mobile_number = String(required=True)
        password = String(required=True)

    ok = graphene.Boolean()
    token = String()
    role = String()
    user_id = Int()

    async def mutate(self, info, mobile_number, password):
        async with async_session_maker() as db:
            result = await db.execute(
                select(UserModel).where(UserModel.mobile_number == mobile_number)
            )
            user = result.scalars().first()

            if not user or not verify_password(password, user.hashed_password):
                raise Exception("Invalid mobile number or password")

          
            result = await db.execute(
                select(Role.role_name)
                .join(RoleMapping)
                .where(RoleMapping.user_id == user.id)
            )
            role_name = result.scalars().first()

            if not role_name:
                raise Exception("User does not have a role assigned")

            token = create_access_token({"sub": str(user.id), "role": role_name})

            return LoginUser(
                ok=True,
                token=token,
                role=role_name,
                user_id=user.id
            )


class Mutation(ObjectType):
    create_user = CreateUser.Field()
    login_user = LoginUser.Field()
    create_product = CreateProduct.Field()

class Query(ObjectType):
    get_user = Field(UserType, id=Int(required=True))
    list_products = List(ProductType)

    async def resolve_get_user(root, info, id):
        async with async_session_maker() as db:
            result = await db.execute(select(UserModel).where(UserModel.id == id))
            user = result.scalars().first()
            if user:
                return UserType(
                    id=user.id, mobile_number=user.mobile_number, name=user.name,
                    location=user.location, email=user.email
                )

    async def resolve_list_products(root, info):
        async with async_session_maker() as db:
            result = await db.execute(select(ProductModel))
            return [ProductType(id=p.id, name=p.name, description=p.description) for p in result.scalars().all()]

schema = graphene.Schema(query=Query, mutation=Mutation)
