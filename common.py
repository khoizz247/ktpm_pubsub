"""Shared RabbitMQ topology and connection helpers."""
import os

import pika

EXCHANGE = "course.registration"
QUEUES = {
    "email": "course.email",
    "tuition": "course.tuition",
    "timetable": "course.timetable",
    "statistics": "course.statistics",
}


def connect():
    url = os.getenv("RABBITMQ_URL", "amqp://guest:guest@localhost:5672/%2F")
    params = pika.URLParameters(url)
    params.heartbeat = 30
    return pika.BlockingConnection(params)


def declare_exchange(channel):
    channel.exchange_declare(exchange=EXCHANGE, exchange_type="fanout", durable=True)


def declare_queue(channel, name):
    queue = QUEUES[name]
    channel.queue_declare(queue=queue, durable=True)
    channel.queue_bind(exchange=EXCHANGE, queue=queue)
    return queue


def start_consumer(name, callback):
    connection = connect()
    channel = connection.channel()
    declare_exchange(channel)
    queue = declare_queue(channel, name)
    channel.basic_qos(prefetch_count=1)

    def on_message(ch, method, properties, body):
        try:
            callback(body)
            ch.basic_ack(delivery_tag=method.delivery_tag)
        except Exception as exc:
            print(f"[ERROR] {name}: {exc}; message will be retried", flush=True)
            ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)

    channel.basic_consume(queue=queue, on_message_callback=on_message, auto_ack=False)
    print(f"[{name}] Listening on durable queue {queue}. Ctrl+C to stop.", flush=True)
    try:
        channel.start_consuming()
    except KeyboardInterrupt:
        print(f"[{name}] Stopping.", flush=True)
        if connection.is_open:
            channel.stop_consuming()
    finally:
        if connection.is_open:
            connection.close()
