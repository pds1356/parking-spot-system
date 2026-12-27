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

def test_end_before_start_is_400():
    bad = {**BOOKING, "start_time": "2026-12-23T15:00:00", "end_time": "2026-12-23T14:00:00"}
    response = client.post("/bookings", json=bad)
    assert response.status_code == 400


def test_unknown_spot_is_404():
    response = client.post("/bookings", json={**BOOKING, "spot_id": "Z9"})
    assert response.status_code == 404


def test_cancelling_missing_booking_is_404():
    response = client.delete("/bookings/999999")
    assert response.status_code == 404
