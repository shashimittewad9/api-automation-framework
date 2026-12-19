import pytest

from clients.auth_client import AuthClient
from clients.booking_client import BookingClient
from config.settings import Settings, load_settings
from utils.data_factory import new_booking


@pytest.fixture(scope="session")
def settings() -> Settings:
    return load_settings()


@pytest.fixture(scope="session")
def auth_client(settings) -> AuthClient:
    return AuthClient(settings.base_url, settings.timeout_s)


@pytest.fixture(scope="session")
def token(auth_client, settings) -> str:
    resp = auth_client.create_token(settings.username, settings.password)
    assert resp.status_code == 200, resp.text
    return resp.json()["token"]


@pytest.fixture(scope="session")
def api(settings, token) -> BookingClient:
    """Client with a valid token, for calls that change data."""
    return BookingClient(settings.base_url, settings.timeout_s, token=token)


@pytest.fixture(scope="session")
def anonymous_api(settings) -> BookingClient:
    """Client with no token, for read calls and permission checks."""
    return BookingClient(settings.base_url, settings.timeout_s)


@pytest.fixture
def booking(api):
    """Creates a booking for the test and deletes it afterwards."""
    payload = new_booking()
    resp = api.create(payload)
    assert resp.status_code == 200, resp.text
    created = {"id": resp.json()["bookingid"], "payload": payload}
    yield created
    api.remove(created["id"])
