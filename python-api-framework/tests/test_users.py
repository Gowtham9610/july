from utils.assertions import assert_status_code


def test_get_users(api_client):
    response = api_client.get("/users")

    assert_status_code(response, 200)
    assert len(response.json()) > 0
