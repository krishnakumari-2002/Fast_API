import strawberry
from app.src.api.graphql.queries import Query
from app.src.api.graphql.mutations import Mutation

schema = strawberry.Schema(query=Query, mutation=Mutation)
