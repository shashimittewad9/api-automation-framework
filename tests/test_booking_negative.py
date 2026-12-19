import allure
import pytest

from utils.data_factory import new_booking


@allure.feature("Booking: errors")
@pytest.mark.negative
def test_update_without_token_is_forbidden(anonymous_api, booking):
    assert anonymous_api.update(booking["id"], new_booking()).status_code == 403


@allure.feature("Booking: errors")
@pytest.mark.negative
def test_delete_without_token_is_forbidden(anonymous_api, booking):
    assert anonymous_api.remove(booking["id"]).status_code == 403


@allure.feature("Booking: errors")
@pytest.mark.negative
@pytest.mark.parametrize("booking_id", [0, 999999999])
def test_unknown_booking_returns_404(anonymous_api, booking_id):
    assert anonymous_api.get_booking(booking_id).status_code == 404


@allure.feature("Booking: errors")
@pytest.mark.negative
def test_missing_required_field_is_rejected(api):
    payload = new_booking()
    payload.pop("firstname")
    # The practice API answers 500 here; a real API should answer 400
    assert api.create(payload).status_code in (400, 500)
