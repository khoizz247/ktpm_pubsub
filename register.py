"""Program 1: publish a course-registration notification."""
import argparse
import json
import uuid
from datetime import datetime, timezone

import pika

from common import EXCHANGE, connect, declare_exchange


def main():
    parser = argparse.ArgumentParser(description="Send a course registration event")
    parser.add_argument("student_id", help="Student code, e.g. SV001")
    parser.add_argument("course_id", help="Course code, e.g. CS101")
    parser.add_argument("credits", type=int, help="Number of course credits")
    parser.add_argument(
        "--notification-id",
        help="Stable unique event ID; reuse it when retrying the same notification",
    )
    args = parser.parse_args()
    if args.credits <= 0:
        parser.error("credits must be a positive integer")

    notification_id = args.notification_id or str(uuid.uuid4())
    event = {
        "notification_id": notification_id,
        "student_id": args.student_id,
        "course_id": args.course_id,
        "credits": args.credits,
        "registered_at": datetime.now(timezone.utc).isoformat(),
    }
    body = json.dumps(event, ensure_ascii=False).encode("utf-8")

    connection = connect()
    try:
        channel = connection.channel()
        declare_exchange(channel)
        channel.confirm_delivery()
        channel.basic_publish(
            exchange=EXCHANGE,
            routing_key="",
            body=body,
            properties=pika.BasicProperties(
                delivery_mode=pika.DeliveryMode.Persistent,
                content_type="application/json",
                message_id=notification_id,
            ),
            mandatory=True,
        )
        print(f"Published: {json.dumps(event, ensure_ascii=False)}")
    finally:
        if connection.is_open:
            connection.close()


if __name__ == "__main__":
    main()
