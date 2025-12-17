from strawberry.federation import Schema
from user_service.src.api.graphql.queries import Query
from user_service.src.api.graphql.mutations import Mutation

schema = Schema(query=Query, mutation=Mutation)
