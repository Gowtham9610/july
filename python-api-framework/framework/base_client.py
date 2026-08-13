import logging

import requests

logger = logging.getLogger(__name__)


class BaseAPIClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def _request(self, method, endpoint, **kwargs):
        url = self.base_url + endpoint
        logger.info("Request: %s %s", method, url)

        response = self.session.request(method, url, **kwargs)

        logger.info("Response: %s %s", response.status_code, response.url)
        return response

    def get(self, endpoint, **kwargs):
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self._request("PUT", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self._request("DELETE", endpoint, **kwargs)
