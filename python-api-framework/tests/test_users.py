import pytest

from utils.assertions import assert_response_field, assert_status_code


@pytest.mark.smoke
@pytest.mark.api
def test_get_users(api_client):
    response = api_client.get("/users")

    assert_status_code(response, 200)
    assert len(response.json()) > 0


@pytest.mark.regression
@pytest.mark.api
@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_user_by_id(api_client, user_id):
    response = api_client.get(f"/users/{user_id}")

    assert_status_code(response, 200)
    assert_response_field(response, "id", user_id)
