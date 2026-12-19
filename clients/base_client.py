"""Shared HTTP layer: one session, base URL, timeout, logging and Allure attachments."""

import json

import allure
import requests

from utils.logger import get_logger


class BaseClient:
    def __init__(self, base_url: str, timeout_s: float = 15):
        self.base_url = base_url
        self.timeout_s = timeout_s
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})
        self.log = get_logger(self.__class__.__name__)

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{path}"
        kwargs.setdefault("timeout", self.timeout_s)
        resp = self.session.request(method, url, **kwargs)
        self.log.info(
            "%s %s -> %s (%.0f ms)",
            method,
            path,
            resp.status_code,
            resp.elapsed.total_seconds() * 1000,
        )
        allure.attach(
            json.dumps(
                {
                    "request": {"method": method, "url": url, "body": kwargs.get("json")},
                    "response": {"status": resp.status_code, "body": resp.text[:2000]},
                },
                indent=2,
            ),
            name=f"{method} {path}",
            attachment_type=allure.attachment_type.JSON,
        )
        return resp

    def get(self, path, **kw):
        return self.request("GET", path, **kw)

    def post(self, path, **kw):
        return self.request("POST", path, **kw)

    def put(self, path, **kw):
        return self.request("PUT", path, **kw)

    def patch(self, path, **kw):
        return self.request("PATCH", path, **kw)

    def delete(self, path, **kw):
        return self.request("DELETE", path, **kw)
