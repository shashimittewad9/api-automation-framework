import json
from datetime import date, timedelta
from pathlib import Path

from faker import Faker

fake = Faker("en_IN")
DATA_DIR = Path(__file__).resolve().parent.parent / "test_data"


def load_json(name: str):
    with open(DATA_DIR / name, encoding="utf-8") as f:
        return json.load(f)


def new_booking(**overrides) -> dict:
    checkin = date.today() + timedelta(days=fake.random_int(10, 60))
    booking = {
        "firstname": fake.first_name(),
        "lastname": fake.last_name(),
        "totalprice": fake.random_int(1000, 9000),
        "depositpaid": fake.boolean(),
        "bookingdates": {
            "checkin": checkin.isoformat(),
            "checkout": (checkin + timedelta(days=fake.random_int(1, 7))).isoformat(),
        },
        "additionalneeds": fake.random_element(["Breakfast", "Lunch", "Late checkout"]),
    }
    booking.update(overrides)
    return booking
