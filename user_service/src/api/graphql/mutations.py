import strawberry
from strawberry.types import Info
from user_service.src.api.graphql.usertypes import UserInput, UserResponse, LoginInput, LoginResponse
from user_service.src.services import user_service
from temporalio.client import Client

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
        


@strawberry.mutation
async def start_user_notification_workflow(user_id: int) -> str:
    client = await Client.connect("localhost:7233")

    handle = await client.start_workflow(
        workflow_type="UserNotificationWorkflow",
        task_queue="user-task-queue",
        id=f"user-workflow-{user_id}",
        args=[user_id],
    )
    result = await handle.result()
    return result
