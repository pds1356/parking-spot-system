from fastapi import FastAPI
from parking import spots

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
