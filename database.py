import os

DB_FILE = os.environ.get("PARKING_DB", "parking.db")

import sqlite3

def create_table():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        spot_id TEXT NOT NULL,
        start_time TEXT NOT NULL,
        end_time TEXT NOT NULL
    )
    """)

    connection.commit()
    connection.close()

def save_booking(spot_id, start_time, end_time):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO bookings (spot_id, start_time, end_time) VALUES (?, ?, ?)",
        (spot_id, start_time, end_time),
    )
    connection.commit()
    connection.close()

def get_bookings():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute("SELECT spot_id, start_time, end_time FROM bookings")
    rows = cursor.fetchall()
    connection.close
    return rows

def get_bookings_with_id():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute("SELECT id, spot_id, start_time, end_time FROM bookings")
    rows = cursor.fetchall()
    connection.close()
    return rows

def update_booking_spot(booking_id, new_spot_id):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE bookings SET spot_id = ? WHERE id = ?",
        (new_spot_id, booking_id),
    )
    connection.commit()
    connection.close()

def delete_booking(booking_id):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute("DELETE FROM bookings WHERE id = ?", (booking_id,))
    deleted = cursor.rowcount
    connection.commit()
    connection.close()
    return deleted

def create_spots_table():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS spots (
        spot_id TEXT PRIMARY KEY,
        vehicle_type TEXT NOT NULL
    )
    """)
    connection.commit()
    connection.close()


def add_spot(spot_id, vehicle_type):
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO spots (spot_id, vehicle_type) VALUES (?, ?)",
        (spot_id, vehicle_type),
    )
    connection.commit()
    connection.close()


def get_all_spots():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    cursor.execute("SELECT spot_id, vehicle_type FROM spots")
    rows = cursor.fetchall()
    connection.close()
    return rows
def seed_spots():
    starting_spots = [("A1", "car"), ("B1", "bike"), ("B2", "bike")]
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    for spot_id, vehicle_type in starting_spots:
        cursor.execute(
            "INSERT OR IGNORE INTO spots (spot_id, vehicle_type) VALUES (?, ?)",
            (spot_id, vehicle_type),
        )
    connection.commit()
    connection.close()

if __name__ == "__main__":
    if __name__ == "__main__":
        print(get_all_spots())
