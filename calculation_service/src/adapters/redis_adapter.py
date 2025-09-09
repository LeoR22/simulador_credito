import aioredis
import os

REDIS_URL = os.getenv('REDIS_URL', 'redis://redis:6379')
redis = aioredis.from_url(REDIS_URL)
psub = redis.pubsub()
pub = aioredis.Redis.from_url(REDIS_URL, decode_responses=True)