import os

import django
import redis
from rq import Worker

redis_url = os.getenv("REDISTOGO_URL", "redis://localhost:6379")

conn = redis.from_url(redis_url)
django.setup()

if __name__ == "__main__":
    worker = Worker(["high", "default"], connection=conn)
    worker.work(with_scheduler=True)
