"""Program 4: update a student's timetable from registration events."""
import json
from collections import defaultdict

from common import start_consumer

schedule = defaultdict(list)


def handle(body):
    event = json.loads(body)
    course_id = event["course_id"]
    if course_id not in schedule[event["student_id"]]:
        schedule[event["student_id"]].append(course_id)
    courses = ", ".join(schedule[event["student_id"]])
    print(
        f"[TIMETABLE] Added {course_id} for {event['student_id']}; "
        f"current process list: {courses}; "
        f"notification_id={event['notification_id']}",
        flush=True,
    )


if __name__ == "__main__":
    start_consumer("timetable", handle)
