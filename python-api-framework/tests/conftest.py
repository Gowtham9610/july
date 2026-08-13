import pytest

from config.config import get_base_url
from framework.base_client import BaseAPIClient


@pytest.fixture(scope="session")
def api_client():
    return BaseAPIClient(get_base_url())
