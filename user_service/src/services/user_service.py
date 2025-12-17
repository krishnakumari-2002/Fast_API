from user_service.src.models.models import User, Role, RoleMapping
from user_service.src.core.database import async_session_maker
from user_service.src.utils.auth import get_password_hash, verify_password, create_access_token
from sqlalchemy.future import select
from temporalio.client import Client


async def create_user_service(input):
    async with async_session_maker() as db:
        
        result = await db.execute(select(Role).where(Role.role_name == input.role_name))
        role = result.scalars().first()
        if not role:
            role = Role(role_name=input.role_name)
            db.add(role)
            await db.flush()
        
        hashed_password = get_password_hash(input.password)

        user = User(
            mobile_number=input.mobile_number,
            hashed_password=hashed_password,
            name=input.name,
            location=input.location,
            email=input.email
        )
        db.add(user)
        await db.flush()
        
        role_mapping = RoleMapping(user_id=user.id, role_id=role.id)
        db.add(role_mapping)

        await db.commit()
        client = await Client.connect("localhost:7233")
        handle = await client.start_workflow(
        "UserNotificationWorkflow",
        user.id,
        id=f"user_welcome_notify_{user.id}",
        task_queue="user-task-queue",
    )
    print(f"Started Temporal workflow for user notification: {handle.id}, run_id: {handle.run_id}")

    return user

async def login_user_service(input):
    async with async_session_maker() as db:
        result = await db.execute(select(User).where(User.mobile_number == input.mobile_number))
        user = result.scalars().first()
        if user is None or not verify_password(input.password, user.hashed_password):
            raise Exception("Invalid credentials")

        result = await db.execute(
            select(Role).join(RoleMapping).where(RoleMapping.user_id == user.id)
        )
        role = result.scalars().first()
        role_name = role.role_name if role else "unknown"

        token = create_access_token({"sub": str(user.id), "role": role_name})

        return {"token": token, "role": role_name, "user_id": user.id}


async def get_user_by_id_service(user_id: int):
    async with async_session_maker() as db:
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalars().first()
    
async def get_all_user_service():
    async with async_session_maker() as db:
        result = await db.execute(select(User))
        return result.scalars().all()
