from app.core.config import settings
from redis import Redis

redis_client = Redis.from_url(settings.redis_url) # redis_client e redis_url = redis