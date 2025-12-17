import asyncio
from temporalio.client import Client
from temporalio.worker import Worker
from temporal_worker.workflows import UserNotificationWorkflow
from temporal_worker.activities import send_notification

async def main():
    client = await Client.connect("localhost:7233")

    worker = Worker(
        client,
        task_queue="user-task-queue",
        workflows=[UserNotificationWorkflow],
        activities=[send_notification],
    )

    print("Temporal Worker started, listening on 'user-task-queue'...")
    await worker.run()

if __name__ == "__main__":
    asyncio.run(main())
