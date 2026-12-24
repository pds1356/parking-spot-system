from datetime import datetime, timedelta
import math
from database import create_table, get_bookings, save_booking

create_table()

class ParkingSpot:
    def __init__(self, spot_id, vehicle_type):
        self.spot_id = spot_id
        self.vehicle_type = vehicle_type

spot1 = ParkingSpot('A1',"car")
spot2 = ParkingSpot('B1', "bike")
spot3 = ParkingSpot('A2', "car")


class Booking:
    def __init__(self, spot, start_time, end_time):
        self.spot = spot
        self.start_time = start_time
        self.end_time = end_time

booking1 = Booking(
    spot1,
    datetime(2026, 12, 23, 14, 0),
    datetime(2026, 12, 23, 15, 0)
)


def is_overlapping(start1, end1, start2, end2):
    return start1 < end2 and start2 < end1

bookings = [booking1]

def can_book(spot, start_time, end_time):
    for spot_id, start_text, end_text in get_bookings():
        existing_start = datetime.fromisoformat(start_text)
        existing_end = datetime.fromisoformat(end_text)
        if spot_id == spot.spot_id and is_overlapping(
            existing_start, existing_end, start_time, end_time
        ):
            return False
    return True

def book_spot(spot, start_time, end_time):
    if not can_book(spot, start_time, end_time):
        return "Spot not available"
    save_booking(spot.spot_id, start_time.isoformat(), end_time.isoformat())
    return "Booking confirmed"


spots = [spot1, spot2, spot3]

def find_free_spot(start_time, end_time):
    for spot in spots:
        if can_book(spot, start_time, end_time):
            return spot
    return None

def handle_overstay(overstaying_booking, expected_exit):
    for booking in bookings:
        if booking.spot == overstaying_booking.spot and is_overlapping(
            booking.start_time, booking.end_time, overstaying_booking.end_time,
            expected_exit):
            new_spot = find_free_spot(booking.start_time, booking.end_time)
            if new_spot is None:
                return "No spot available, refund needed"
            booking.spot = new_spot
            return "Moved booking to " + new_spot.spot_id
    return "No booking affected"

def calculate_overstay_fee(end_time, exit_time):
    overstay = exit_time - end_time
    if overstay <= timedelta(0):
        return 0
    minutes = overstay.total_seconds()/60
    blocks = math.ceil(minutes/15)
    return blocks * 50

if __name__ == "__main__":
    print(book_spot(spot1, datetime(2026, 12, 23, 14, 0), datetime(2026, 12, 23, 15, 0)))
    print(book_spot(spot1, datetime(2026, 12, 23, 14, 30), datetime(2026, 12, 23, 15, 30)))
    print(book_spot(spot1, datetime(2026, 12, 23, 15, 0), datetime(2026, 12, 23, 16, 0)))
    print(book_spot(spot2, datetime(2026, 12, 23, 14, 30), datetime(2026, 12, 23, 15, 30)))
