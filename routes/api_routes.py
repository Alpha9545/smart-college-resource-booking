from flask import Blueprint, jsonify
from models.db import get_db_connection

api = Blueprint("api", __name__)

@api.route("/api/bookings")
def get_bookings():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT bookings.*, 
           resources.name AS resource_name,
           users.name AS teacher_name
    FROM bookings
    JOIN resources ON bookings.resource_id = resources.id
    JOIN users ON bookings.user_id = users.id
    """

    cursor.execute(query)
    bookings = cursor.fetchall()

    events = []

    for b in bookings:

        if b["status"] == "approved":
            color = "green"
        elif b["status"] == "pending":
            color = "orange"
        else:
            color = "red"

        events.append({
            "title": f'{b["resource_name"]} - {b["teacher_name"]} ({b["status"]})',
            "start": f'{b["booking_date"]}T{b["start_time"]}',
            "end": f'{b["booking_date"]}T{b["end_time"]}',
            "color": color
        })

    cursor.close()
    connection.close()

    return jsonify(events)

@api.route("/api/upcoming-bookings")
def upcoming_bookings():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT bookings.booking_date,
           bookings.start_time,
           bookings.end_time,
           resources.name AS resource_name,
           users.name AS teacher_name
    FROM bookings
    JOIN resources ON bookings.resource_id = resources.id
    JOIN users ON bookings.user_id = users.id
    WHERE bookings.status = 'approved'
    ORDER BY booking_date ASC
    LIMIT 5
    """

    cursor.execute(query)
    data = cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify(data)