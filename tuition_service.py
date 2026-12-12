"""Program 3: charge tuition once per notification, even after redelivery."""
import json
import os
import sqlite3
from decimal import Decimal

from common import start_consumer

DB_PATH = os.getenv("TUITION_DB", "tuition.db")
PRICE_PER_CREDIT = Decimal(os.getenv("PRICE_PER_CREDIT", "1000000"))


def handle(body):
    event = json.loads(body)
    amount = PRICE_PER_CREDIT * int(event["credits"])
    with sqlite3.connect(DB_PATH, timeout=30) as db:
        db.execute("PRAGMA journal_mode=WAL")
        db.execute(
            "CREATE TABLE IF NOT EXISTS charges ("
            "notification_id TEXT PRIMARY KEY, student_id TEXT NOT NULL, "
            "course_id TEXT NOT NULL, credits INTEGER NOT NULL, amount TEXT NOT NULL)"
        )
        db.execute("BEGIN IMMEDIATE")
        inserted = db.execute(
            "INSERT OR IGNORE INTO charges "
            "(notification_id, student_id, course_id, credits, amount) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                event["notification_id"],
                event["student_id"],
                event["course_id"],
                int(event["credits"]),
                str(amount),
            ),
        ).rowcount
        total = db.execute(
            "SELECT COALESCE(SUM(CAST(amount AS INTEGER)), 0) "
            "FROM charges WHERE student_id = ?",
            (event["student_id"],),
        ).fetchone()[0]
        db.commit()

    if inserted:
        print(
            f"[TUITION] Charged {event['student_id']} {amount} "
            f"({event['credits']} credits x {PRICE_PER_CREDIT}); "
            f"student total={total}; notification_id={event['notification_id']}",
            flush=True,
        )
    else:
        print(
            f"[TUITION] Duplicate ignored: {event['notification_id']}; "
            f"student total remains {total}",
            flush=True,
        )


if __name__ == "__main__":
    start_consumer("tuition", handle)
