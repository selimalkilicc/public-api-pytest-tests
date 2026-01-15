from __future__ import annotations

from typing import Any, Dict, Iterable, List, Tuple


def assert_status(actual: int, expected: int) -> None:
    assert actual == expected, f"Expected status {expected}, got {actual}"


def assert_header_contains(headers: Dict[str, str], header_name: str, expected_substring: str) -> None:
    val = headers.get(header_name) or headers.get(header_name.lower())
    assert val is not None, f"Missing header: {header_name}"
    assert expected_substring.lower() in val.lower(), f"{header_name}='{val}' does not contain '{expected_substring}'"


def assert_response_time(elapsed_seconds: float, max_seconds: float) -> None:
    assert elapsed_seconds <= max_seconds, f"Response too slow: {elapsed_seconds:.3f}s > {max_seconds:.3f}s"


def assert_is_list(value: Any) -> List[Any]:
    assert isinstance(value, list), f"Expected list, got {type(value)}"
    return value


def assert_is_dict(value: Any) -> Dict[str, Any]:
    assert isinstance(value, dict), f"Expected dict, got {type(value)}"
    return value


def assert_keys(d: Dict[str, Any], required: Iterable[str]) -> None:
    missing = [k for k in required if k not in d]
    assert not missing, f"Missing keys: {missing}. Actual keys: {list(d.keys())}"


def assert_all(items: List[Dict[str, Any]], predicate, message: str) -> None:
    bad = [x for x in items if not predicate(x)]
    assert not bad, f"{message}. Bad sample: {bad[:2]}"
