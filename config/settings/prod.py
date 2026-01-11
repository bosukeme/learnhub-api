from .base import *  # noqa: F401,F403

DEBUG = False

ALLOWED_HOSTS = ["yourdomain.com"]

# Placeholder for Postgres, env vars later
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "learnhub",
        "USER": "learnhub",
        "PASSWORD": "strongpassword",
        "HOST": "localhost",
        "PORT": "5432",
    }
}
