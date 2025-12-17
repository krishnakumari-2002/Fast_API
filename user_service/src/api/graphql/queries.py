import strawberry
from strawberry.types import Info
from typing import List, Optional
from user_service.src.api.graphql.usertypes import UserDetails
from user_service.src.services import user_service

@strawberry.type
class Query:

    @strawberry.field
    async def get_user(self, info: Info, user_id: int) -> Optional[UserDetails]:
        user = await user_service.get_user_by_id_service(user_id)
        if user:
            return UserDetails(
                id=user.id,
                mobile_number=user.mobile_number,
                name=user.name,
                location=user.location,
                email=user.email
            )
        return None
    
        
    @strawberry.field
    async def get_all_user(self, info: Info) -> List[UserDetails]:
        users = await user_service.get_all_user_service()
        return [
            UserDetails(
                id=p.id,
                mobile_number=p.mobile_number,
                name=p.name,
                location=p.location,
                email=p.email
            ) for p in users
        ]