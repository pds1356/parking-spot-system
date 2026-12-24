import sqlite3

def create_table():
    connection = sqlite3.connect("parking.db")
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
    connection = sqlite3.connect("parking.db")
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO bookings (spot_id, start_time, end_time) VALUES (?, ?, ?)",
        (spot_id, start_time, end_time),
    )
    connection.commit()
    connection.close()

def get_bookings():
    connection = sqlite3.connect("parking.db")
    cursor = connection.cursor()
    cursor.execute("SELECT spot_id, start_time, end_time FROM bookings")
    rows = cursor.fetchall()
    connection.close
    return rows

if __name__ == "__main__":
    create_table()
    save_booking("A1", "2026-12-23T14:00:00", "2026-12-23T15:00:00")
    print(get_bookings())
