from strawberry.federation import Schema
from product_service.src.api.graphql.queries import Query
from product_service.src.api.graphql.mutations import Mutation

schema = Schema(query=Query, mutation=Mutation)
