from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from app.src.api.graphql.schemas import schema
from app.src.core.database import async_session_maker  
from sqlalchemy.ext.asyncio import AsyncSession

app = FastAPI()


async def get_context() -> dict:
    async with async_session_maker() as session:
        yield {"db": session}

graphql_app = GraphQLRouter(schema, context_getter=get_context)

app.include_router(graphql_app, prefix="/graphql")
