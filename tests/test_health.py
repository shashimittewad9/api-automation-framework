import allure
import pytest


@allure.feature("Health")
@pytest.mark.smoke
def test_api_is_up(anonymous_api):
    assert anonymous_api.health().status_code == 201
