import json
from collections import Counter
from common import start_consumer

counts = Counter()

def handle(body):
    event = json.loads(body)
    course = event["course_id"]
    counts[course] += 1
    print(f"[STATISTICS] {course}: {counts[course]} đăng ký", flush=True)

if __name__ == "__main__":
    start_consumer("statistics", handle)
