from config.config import get_base_url
from framework.base_client import BaseAPIClient


def test_get_users():
    client = BaseAPIClient(get_base_url())

    response = client.get("/users")
    print(response.json())

    assert response.status_code == 200
    assert len(response.json()) > 0
