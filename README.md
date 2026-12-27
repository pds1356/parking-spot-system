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
