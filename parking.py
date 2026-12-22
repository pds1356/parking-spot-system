class ParkingSpot:
    def __init__(self, spot_id, vehicle_type):
        self.spot_id = spot_id
        self.vehicle_type = vehicle_type

spot1 = ParkingSpot('A1',"Car")
spot2 = ParkingSpot('B1', "Bike")

print(spot1.spot_id, spot1.vehicle_type)
print(spot2.spot_id, spot2.vehicle_type)


