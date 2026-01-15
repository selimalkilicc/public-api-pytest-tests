import os
import sys
import pytest

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.config.settings import BASE_URL, MAX_RESPONSE_TIME_SEC, RETRY_TOTAL, RETRY_BACKOFF_FACTOR
from src.core.client import ApiClient


@pytest.fixture(scope="session")
def api() -> ApiClient:
    return ApiClient(
        base_url=BASE_URL,
        retry_total=RETRY_TOTAL,
        backoff_factor=RETRY_BACKOFF_FACTOR,
    )


@pytest.fixture(scope="session")
def max_resp_time() -> float:
    return MAX_RESPONSE_TIME_SEC
