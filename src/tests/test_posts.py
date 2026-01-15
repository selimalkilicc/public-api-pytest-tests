import pytest
from src.core.validators import (
    assert_status,
    assert_header_contains,
    assert_response_time,
    assert_is_list,
    assert_is_dict,
    assert_keys,
)

# 1) GET /posts -> list validation + headers + perf
def test_get_posts_list(api, max_resp_time):
    res = api.get("/posts")

    assert_status(res.status_code, 200)
    assert_response_time(res.elapsed_seconds, max_resp_time)
    assert_header_contains(res.headers, "Content-Type", "application/json")

    data = assert_is_list(res.json)
    assert len(data) == 100, f"Expected 100 posts, got {len(data)}"
    first = assert_is_dict(data[0])
    assert_keys(first, ["userId", "id", "title", "body"])


# 2) GET /posts/{id} -> parametrize positive ids
@pytest.mark.parametrize("post_id", [1, 2, 3, 10])
def test_get_post_by_id(api, max_resp_time, post_id):
    res = api.get(f"/posts/{post_id}")

    assert_status(res.status_code, 200)
    assert_response_time(res.elapsed_seconds, max_resp_time)

    obj = assert_is_dict(res.json)
    assert_keys(obj, ["userId", "id", "title", "body"])
    assert obj["id"] == post_id


# 3) Negative /posts/{id} -> 404 validation
@pytest.mark.parametrize("post_id", [0, 9999, -1])
def test_get_post_not_found(api, post_id):
    res = api.get(f"/posts/{post_id}")
    assert_status(res.status_code, 404)


# 4) POST /posts -> create validation
def test_create_post(api, max_resp_time):
    payload = {"title": "hello", "body": "world", "userId": 1}
    res = api.post("/posts", json_body=payload)

    assert_status(res.status_code, 201)
    assert_response_time(res.elapsed_seconds, max_resp_time)

    obj = assert_is_dict(res.json)
    assert_keys(obj, ["title", "body", "userId", "id"])
    assert obj["title"] == payload["title"]
    assert obj["body"] == payload["body"]
    assert obj["userId"] == payload["userId"]
    assert isinstance(obj["id"], int)
