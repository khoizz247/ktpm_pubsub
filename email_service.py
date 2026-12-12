"""Program 2: email notification consumer (console stand-in for an email API)."""
import json

from common import start_consumer


def handle(body):
    event = json.loads(body)
    print(
        f"[EMAIL] Sent registration confirmation to {event['student_id']} "
        f"for {event['course_id']} ({event['credits']} credits); "
        f"notification_id={event['notification_id']}",
        flush=True,
    )


if __name__ == "__main__":
    start_consumer("email", handle)
