from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional, Tuple
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


@dataclass(frozen=True)
class ApiResponse:
    status_code: int
    elapsed_seconds: float
    headers: Dict[str, str]
    json: Any
    url: str


class ApiClient:

    def __init__(self, base_url: str, retry_total: int = 3, backoff_factor: float = 0.3):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self._mount_retries(retry_total, backoff_factor)

    def _mount_retries(self, retry_total: int, backoff_factor: float) -> None:
        retry = Retry(
            total=retry_total,
            read=retry_total,
            connect=retry_total,
            status=retry_total,
            backoff_factor=backoff_factor,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=("GET", "POST", "PUT", "PATCH", "DELETE"),
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retry)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def request(
        self,
        method: str,
        path: str,
        params: Optional[Dict[str, Any]] = None,
        json_body: Optional[Dict[str, Any]] = None,
        timeout: Tuple[int, int] = (10, 20),
    ) -> ApiResponse:
        url = f"{self.base_url}{path}"
        r = self.session.request(
            method=method.upper(),
            url=url,
            params=params,
            json=json_body,
            timeout=timeout,
        )

        elapsed = getattr(r, "elapsed", None)
        elapsed_seconds = float(elapsed.total_seconds()) if elapsed else 0.0

        try:
            payload = r.json()
        except Exception:
            payload = r.text

        return ApiResponse(
            status_code=r.status_code,
            elapsed_seconds=elapsed_seconds,
            headers=dict(r.headers),
            json=payload,
            url=r.url,
        )

    def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> ApiResponse:
        return self.request("GET", path, params=params)

    def post(self, path: str, json_body: Dict[str, Any]) -> ApiResponse:
        return self.request("POST", path, json_body=json_body)
