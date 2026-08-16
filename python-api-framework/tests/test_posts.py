import pytest

from utils.assertions import assert_matches_schema, assert_response_field, assert_status_code
from utils.data_loader import load_json_data


@pytest.mark.smoke
@pytest.mark.api
def test_create_post(api_client):
    payload = load_json_data("create_post.json")

    response = api_client.post("/posts", json=payload)

    assert_status_code(response, 201)
    assert_matches_schema(response, "schemas/post_schema.json")
    assert_response_field(response, "title", payload["title"])
