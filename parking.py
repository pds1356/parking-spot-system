from datetime import datetime, timedelta
import math

class ParkingSpot:
    def __init__(self, spot_id, vehicle_type):
        self.spot_id = spot_id
        self.vehicle_type = vehicle_type

spot1 = ParkingSpot('A1',"Car")
spot2 = ParkingSpot('B1', "Bike")

print(spot1.spot_id, spot1.vehicle_type)
print(spot2.spot_id, spot2.vehicle_type)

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

print(booking1.spot.spot_id, booking1.start_time, booking1.end_time)
print(booking1.end_time - booking1.start_time)

def is_overlapping(start1, end1, start2, end2):
    return start1 < end2 and start2 < end1

bookings = [booking1]

def can_book(spot, start_time, end_time):
    for booking in bookings:
        if booking.spot == spot and is_overlapping(
            booking.start_time, booking.end_time, start_time, end_time
        ):
            return False
    return True

def book_spot(spot, start_time, end_time):
    if not can_book(spot, start_time, end_time):
        return "Spot not available"
    new_booking = Booking(spot, start_time, end_time)
    bookings.append(new_booking)
    return "Booking confirmed"


spots = [spot1, spot2]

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

print(calculate_overstay_fee(datetime(2026, 12, 23, 15, 0), datetime(2026, 12, 23, 15, 0)))
print(calculate_overstay_fee(datetime(2026, 12, 23, 15, 0), datetime(2026, 12, 23, 15, 15)))
print(calculate_overstay_fee(datetime(2026, 12, 23, 15, 0), datetime(2026, 12, 23, 15, 16)))
