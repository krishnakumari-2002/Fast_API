from temporalio import activity

@activity.defn(name="send_notification")
async def send_notification(user_id: int) -> str:
    print(f"Sending notification to user {user_id}")
    return f"Notification sent to user {user_id}"
