import os

os.environ["PARKING_DB"] = "test_parking.db"

import sqlite3
import pytest


@pytest.fixture(autouse=True)
def clean_bookings():
    connection = sqlite3.connect(os.environ["PARKING_DB"])
    connection.execute("DELETE FROM bookings")
    connection.commit()
    connection.close()
    yield
