import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="slot_user",     # ✅ CORRECT
        password="1234",      # ✅ your password
        database="slot_booking"
    )