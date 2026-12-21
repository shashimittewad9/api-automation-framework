"""Token handling: only a token issued by /auth may change data.

Restful Booker tokens do not expire on a clock, so "expired" is covered here as a token that
was valid in shape but is no longer (or never was) known to the server.
"""

import base64
import secrets

import allure
import pytest

from clients.booking_client import BookingClient
from utils.data_factory import new_booking


def _client_with_token(settings, token: str) -> BookingClient:
    return BookingClient(settings.base_url, settings.timeout_s, token=token)


@allure.feature("Auth: tokens")
@pytest.mark.security
@pytest.mark.negative
def test_tampered_token_cannot_update(settings, token, booking):
    tampered = token[:-1] + ("a" if token[-1] != "a" else "b")
    resp = _client_with_token(settings, tampered).update(booking["id"], new_booking())
    assert resp.status_code == 403


@allure.feature("Auth: tokens")
@pytest.mark.security
@pytest.mark.negative
def test_unknown_token_cannot_delete(settings, booking, anonymous_api):
    stale = secrets.token_hex(8)  # same length and format as a real token
    resp = _client_with_token(settings, stale).remove(booking["id"])
    assert resp.status_code == 403
    assert anonymous_api.get_booking(booking["id"]).status_code == 200, "booking was deleted"


@allure.feature("Auth: tokens")
@pytest.mark.security
@pytest.mark.regression
def test_each_auth_call_issues_a_new_token(auth_client, settings, token):
    resp = auth_client.create_token(settings.username, settings.password)
    assert resp.status_code == 200
    assert resp.json()["token"] != token


@allure.feature("Auth: tokens")
@pytest.mark.security
@pytest.mark.regression
def test_basic_auth_header_also_allows_update(settings, booking):
    """The API documents Basic auth as the alternative to the token cookie."""
    creds = base64.b64encode(f"{settings.username}:{settings.password}".encode()).decode()
    client = BookingClient(settings.base_url, settings.timeout_s)
    updated = new_booking(additionalneeds="Breakfast")
    resp = client.update(booking["id"], updated, headers={"Authorization": f"Basic {creds}"})
    assert resp.status_code == 200
    assert resp.json() == updated


@allure.feature("Auth: tokens")
@pytest.mark.security
@pytest.mark.negative
def test_wrong_basic_auth_is_rejected(settings, booking):
    creds = base64.b64encode(b"admin:not-the-password").decode()
    client = BookingClient(settings.base_url, settings.timeout_s)
    resp = client.update(booking["id"], new_booking(), headers={"Authorization": f"Basic {creds}"})
    assert resp.status_code == 403
