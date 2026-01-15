import os

BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")

# Basit ve makul bir SLA (public API olduğu için gevşek)
MAX_RESPONSE_TIME_SEC = float(os.getenv("MAX_RESPONSE_TIME_SEC", "2.5"))

# Retry ayarları (flakiness azaltmak için)
RETRY_TOTAL = int(os.getenv("RETRY_TOTAL", "3"))
RETRY_BACKOFF_FACTOR = float(os.getenv("RETRY_BACKOFF_FACTOR", "0.3"))
