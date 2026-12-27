# Parking Spot Reservation System

A REST API for reserving parking spots by time window. It prevents double bookings, lists free spots for any time range, and handles drivers who overstay by moving the next booking to a free spot.

## Features

- **Time-window bookings** that never overlap on the same spot (back-to-back bookings are allowed)
- **Availability search** that returns every free spot for a given time range
- **Overstay handling**: when a car leaves late, the affected booking moves to another free spot, or is flagged for a refund if none is free
- **Overstay fees** charged per 15-minute block, with a partly used block counted as a full one
- **Input validation** with proper HTTP status codes (400, 404, 409)
- **Automated tests** with pytest, using a separate test database

## Tech stack

Python, FastAPI, SQLite, pytest

## Getting started

1. Clone the repository:
   ```
   git clone https://github.com/pds1356/parking-spot-system.git
   cd parking-spot-system
   ```
2. Create and activate a virtual environment (Windows PowerShell):
   ```
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
3. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Start the server:
   ```
   fastapi dev main.py
   ```
5. Open http://127.0.0.1:8000/docs to try the endpoints.
6. Run the tests:
   ```
   pytest
   ```

The database file is created automatically on first run, with three starting spots (A1, B1, A2).

## API endpoints

| Method | Path | Description | Status codes |
|---|---|---|---|
| GET | `/` | Health check | 200 |
| GET | `/spots` | List all parking spots | 200 |
| GET | `/bookings` | List all bookings, with their ids | 200 |
| POST | `/bookings` | Create a booking | 200, 400 (end not after start), 404 (unknown spot), 409 (spot already booked) |
| DELETE | `/bookings/{booking_id}` | Cancel a booking | 200, 404 (unknown booking) |
| GET | `/availability?start_time=...&end_time=...` | List the spots free for a time window | 200, 400 (end not after start) |
| POST | `/overstay` | Report a late exit: moves the affected booking and returns the overstay fee | 200 |

### Example: create a booking

`POST /bookings`

```json
{
  "spot_id": "A1",
  "start_time": "2026-12-23T14:00:00",
  "end_time": "2026-12-23T15:00:00"
}
```

Response:

```json
{ "message": "Booking confirmed" }
```

Sending the same request again returns `409` with `"Spot not available"`.
