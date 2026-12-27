from datetime import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import database
from parking import spots, book_spot, can_book, get_free_spots, handle_overstay, calculate_overstay_fee

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Parking system is running"}

@app.get("/spots")
def get_spots():
    result = []
    for spot in spots:
        result.append({"spot_id": spot.spot_id, "vehicle_type": spot.vehicle_type})
    return result

class BookingRequest(BaseModel):
    spot_id: str
    start_time: datetime
    end_time: datetime

@app.post("/bookings")
def create_booking(request: BookingRequest):
    if request.end_time <= request.start_time:
        raise HTTPException(status_code=400, detail="End time must be after start time")
    for spot in spots:
        if spot.spot_id == request.spot_id:
            if not can_book(spot, request.start_time, request.end_time):
                raise HTTPException(status_code=409, detail="Spot not available")
            message = book_spot(spot, request.start_time, request.end_time)
            return {"message": message}
    raise HTTPException(status_code=404, detail="Spot not found")

@app.get("/bookings")
def get_bookings():
    result = []
    for booking_id, spot_id, start_text, end_text in database.get_bookings_with_id():
        result.append({
            "id": booking_id,
            "spot_id": spot_id,
            "start_time": start_text,
            "end_time": end_text
        })
    return result

class OverstayRequest(BaseModel):
    spot_id: str
    end_time: datetime
    exit_time: datetime


@app.post("/overstay")
def report_overstay(request: OverstayRequest):
    action = handle_overstay(request.spot_id, request.end_time, request.exit_time)
    fee = calculate_overstay_fee(request.end_time, request.exit_time)
    return {"action": action, "fee": fee}

@app.delete("/bookings/{booking_id}")
def cancel_booking(booking_id: int):
    deleted = database.delete_booking(booking_id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Booking not found")
    return {"message": "Booking cancelled"}

@app.get("/availability")
def get_availability(start_time: datetime, end_time: datetime):
    if end_time <= start_time:
        raise HTTPException(status_code=400, detail="End time must be after start time")
    result = []
    for spot in get_free_spots(start_time, end_time):
        result.append({"spot_id": spot.spot_id, "vehicle_type": spot.vehicle_type})
    return result
