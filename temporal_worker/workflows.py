from temporalio import workflow

@workflow.defn
class UserNotificationWorkflow:
    @workflow.run
    async def run(self, user_id: int) -> str:
        result = await workflow.execute_activity(
            "send_notification",
            user_id,
            schedule_to_close_timeout=10
        )
        return result
