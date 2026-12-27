from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

BOOKING = {
    "spot_id": "A1",
    "start_time": "2026-12-23T14:00:00",
    "end_time": "2026-12-23T15:00:00",
}


def test_booking_is_confirmed():
    response = client.post("/bookings", json=BOOKING)
    assert response.status_code == 200
    assert response.json() == {"message": "Booking confirmed"}


def test_double_booking_is_rejected_with_409():
    client.post("/bookings", json=BOOKING)
    response = client.post("/bookings", json=BOOKING)
    assert response.status_code == 409
