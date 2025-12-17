from fastapi import FastAPI
from graphql_schema import schema
from starlette_graphene3 import GraphQLApp, make_playground_handler

app = FastAPI()

app.add_route(
    "/graphql",
    GraphQLApp(schema=schema, on_get=make_playground_handler())
)
