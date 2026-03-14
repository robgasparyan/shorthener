import os


REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
CACHES = {
	"default": {
		"BACKEND": "django.core.cache.backends.redis.RedisCache",
		"LOCATION": REDIS_URL,
	}
}