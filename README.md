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
