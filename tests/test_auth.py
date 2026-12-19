import allure
import pytest

from utils.data_factory import load_json


@allure.feature("Auth")
@pytest.mark.smoke
def test_valid_credentials_return_token(auth_client, settings):
    resp = auth_client.create_token(settings.username, settings.password)
    assert resp.status_code == 200
    assert len(resp.json()["token"]) > 0


@allure.feature("Auth")
@pytest.mark.negative
@pytest.mark.parametrize("data", load_json("invalid_auth.json"), ids=lambda d: d["case"])
def test_invalid_credentials_return_no_token(auth_client, data):
    resp = auth_client.create_token(data["username"], data["password"])
    # Restful Booker answers 200 with a "Bad credentials" reason instead of a 401
    assert resp.status_code == 200
    assert "token" not in resp.json()
    assert resp.json().get("reason") == "Bad credentials"
