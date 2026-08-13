from utils.assertions import assert_response_field, assert_status_code
from utils.data_loader import load_json_data


def test_create_post(api_client):
    payload = load_json_data("create_post.json")

    response = api_client.post("/posts", json=payload)

    assert_status_code(response, 201)
    assert_response_field(response, "title", payload["title"])
    assert_response_field(response, "body", payload["body"])
    assert_response_field(response, "userId", payload["userId"])
