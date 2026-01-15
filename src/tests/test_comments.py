import pytest
from src.core.validators import (
    assert_status,
    assert_response_time,
    assert_is_list,
    assert_is_dict,
    assert_keys,
    assert_all,
)

@pytest.mark.parametrize("post_id", [1, 2, 3])
def test_get_comments_filtered_by_post(api, max_resp_time, post_id):
    res = api.get("/comments", params={"postId": post_id})

    assert_status(res.status_code, 200)
    assert_response_time(res.elapsed_seconds, max_resp_time)

    data = assert_is_list(res.json)
    assert len(data) > 0, "Expected at least 1 comment"

    first = assert_is_dict(data[0])
    assert_keys(first, ["postId", "id", "name", "email", "body"])

    assert_all(
        data,
        lambda x: x.get("postId") == post_id,
        message=f"Some comments do not match postId={post_id}",
    )
