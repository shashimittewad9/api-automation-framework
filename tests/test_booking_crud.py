import allure
import pytest

from utils.data_factory import new_booking
from utils.schema import assert_schema


@allure.feature("Booking")
@pytest.mark.smoke
def test_create_booking(api):
    payload = new_booking()
    resp = api.create(payload)
    assert resp.status_code == 200
    body = resp.json()
    assert_schema(body, "create_booking_response.json")
    assert body["booking"] == payload
    api.remove(body["bookingid"])


@allure.feature("Booking")
@pytest.mark.regression
def test_get_booking_matches_created_data(anonymous_api, booking):
    resp = anonymous_api.get_booking(booking["id"])
    assert resp.status_code == 200
    assert_schema(resp.json(), "booking.json")
    assert resp.json() == booking["payload"]


@allure.feature("Booking")
@pytest.mark.regression
def test_list_and_filter_bookings(anonymous_api, booking):
    name = booking["payload"]["firstname"]
    resp = anonymous_api.list_ids(firstname=name)
    assert resp.status_code == 200
    assert_schema(resp.json(), "booking_ids.json")
    assert booking["id"] in [b["bookingid"] for b in resp.json()]


@allure.feature("Booking")
@pytest.mark.regression
def test_full_update(api, booking):
    updated = new_booking(additionalneeds="Airport pickup")
    resp = api.update(booking["id"], updated)
    assert resp.status_code == 200
    assert resp.json() == updated


@allure.feature("Booking")
@pytest.mark.regression
def test_partial_update_changes_only_given_fields(api, booking):
    resp = api.partial_update(booking["id"], {"totalprice": 7777})
    assert resp.status_code == 200
    body = resp.json()
    assert body["totalprice"] == 7777
    assert body["firstname"] == booking["payload"]["firstname"]


@allure.feature("Booking")
@pytest.mark.regression
def test_delete_booking(api):
    booking_id = api.create(new_booking()).json()["bookingid"]
    assert api.remove(booking_id).status_code == 201
    assert api.get_booking(booking_id).status_code == 404


@allure.feature("Booking")
@pytest.mark.regression
def test_response_time_is_acceptable(anonymous_api, booking):
    resp = anonymous_api.get_booking(booking["id"])
    assert resp.elapsed.total_seconds() < 3
