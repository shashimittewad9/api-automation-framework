from clients.base_client import BaseClient


class BookingClient(BaseClient):
    """One method per Booking endpoint. Write calls need a token cookie."""

    def __init__(self, base_url: str, timeout_s: float = 15, token: str | None = None):
        super().__init__(base_url, timeout_s)
        if token:
            self.session.cookies.set("token", token)

    def list_ids(self, **filters):
        return self.get("/booking", params=filters)

    def get_booking(self, booking_id: int):
        return self.get(f"/booking/{booking_id}")

    def create(self, booking: dict):
        return self.post("/booking", json=booking)

    def update(self, booking_id: int, booking: dict, **kwargs):
        return self.put(f"/booking/{booking_id}", json=booking, **kwargs)

    def partial_update(self, booking_id: int, fields: dict):
        return self.patch(f"/booking/{booking_id}", json=fields)

    def remove(self, booking_id: int):
        return self.delete(f"/booking/{booking_id}")

    def health(self):
        return self.get("/ping")
