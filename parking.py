from datetime import datetime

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

print(is_overlapping(
    datetime(2026, 12, 23, 14, 0), datetime(2026, 12, 23, 15, 0),
    datetime(2026, 12, 23, 18, 00), datetime(2026, 12, 23, 19, 00),
))
