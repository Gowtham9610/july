from utils.data_loader import load_json_data


def test_create_post(api_client):
    payload = load_json_data("create_post.json")

    response = api_client.post("/posts", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
