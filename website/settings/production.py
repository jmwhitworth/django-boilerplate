from .base import *

ENVIRONMENT = "PRODUCTION"
DEBUG = False

ALLOWED_HOSTS = [
    "my.domain",
    ".my.domain",
]

CORS_ALLOW_CREDENTIALS = True
CORS_ALLOWED_ORIGINS = [
    "https://my.domain",
    "https://www.my.domain",
]

CSRF_TRUSTED_ORIGINS = [
    "https://my.domain",
    "https://*.my.domain",
]

INTERNAL_IPS = [
    "127.0.0.1",
]

if MEDIA_BUCKET_NAME:
    STORAGES["default"] = MEDIA_BUCKET_STORAGE
