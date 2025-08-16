import os

HEADLINE_DURATION = 10  # segundos
TEMPLATE_MODE = "random"  # "random" ou "fixed"
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
TELEGRAM_WEBHOOK_HOST = os.getenv("TELEGRAM_WEBHOOK_HOST", "")
