import secrets
import string
import redis
from myapp.redis_settings import REDIS_URL


class RedisCacheService:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, "_redis"):
            self._redis = redis.from_url(REDIS_URL, decode_responses=True)

    def cache_url_mapping(self, short_code: str, original_url: str) -> None:
        self._redis.set(short_code, original_url)

    def get_original_url(self, short_code: str) -> str | None:
        return self._redis.get(short_code)


class URLShortenerUtils:
    _redis_service:RedisCacheService = RedisCacheService()

    @staticmethod
    def generate_short_code(length: int = 6) -> str:
        characters = string.ascii_letters + string.digits
        return "".join(secrets.choice(characters) for _ in range(length))

    @classmethod
    def shorten_url(cls, original_url: str) -> str:
        short_code = cls.generate_short_code()
        cls._redis_service.cache_url_mapping(short_code, original_url)
        short_url = f"http://localhost:8000/abc/{short_code}/"
        return short_url
    
    @classmethod
    def get_original_url(cls, short_url: str) -> str | None:
        return cls._redis_service.get_original_url(short_url)