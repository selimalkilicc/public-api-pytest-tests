from src.core.validators import (
    assert_status,
    assert_response_time,
    assert_is_list,
    assert_is_dict,
    assert_keys,
)

def test_get_users_contract(api, max_resp_time):
    res = api.get("/users")

    assert_status(res.status_code, 200)
    assert_response_time(res.elapsed_seconds, max_resp_time)

    users = assert_is_list(res.json)
    assert len(users) == 10, f"Expected 10 users, got {len(users)}"

    u = assert_is_dict(users[0])
    assert_keys(u, ["id", "name", "username", "email", "address", "phone", "website", "company"])
    assert isinstance(u["address"], dict)
    assert isinstance(u["company"], dict)
