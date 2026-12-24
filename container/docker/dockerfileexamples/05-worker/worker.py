import os
import signal
import sys

import redis

signal.signal(signal.SIGTERM, lambda *args: sys.exit(0))  # stop cleanly
queue = redis.Redis(host=os.environ.get("QUEUE_HOST", "queue"), decode_responses=True)

print("Worker ready, waiting for tasks")
while True:
    _, task = queue.brpop("tasks")  # waits until a task arrives
    print(f"Done: {task}")
