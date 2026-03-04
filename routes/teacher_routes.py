from flask import Blueprint, render_template, request, redirect, session
from models.db import get_db_connection

teacher = Blueprint("teacher", __name__)


# TEACHER DASHBOARD
@teacher.route("/teacher/dashboard")
def teacher_dashboard():
    if session.get("role") != "teacher":
        return "Access Denied"
    return render_template("dashboard_teacher.html")


# CREATE BOOKING REQUEST
@teacher.route("/teacher/book-resource", methods=["GET", "POST"])
def book_resource():
    if session.get("role") != "teacher":
        return "Access Denied"

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Fetch resources for dropdown
    cursor.execute("SELECT * FROM resources")
    resources = cursor.fetchall()

    if request.method == "POST":
        resource_id = request.form["resource_id"]
        booking_date = request.form["booking_date"]
        start_time = request.form["start_time"]
        end_time = request.form["end_time"]
        user_id = session["user_id"]

        # 🔴 CONFLICT CHECK
        conflict_query = """
        SELECT * FROM bookings
        WHERE resource_id = %s
        AND booking_date = %s
        AND status = 'approved'
        AND (%s < end_time AND %s > start_time)
        """

        cursor.execute(conflict_query, (resource_id, booking_date, start_time, end_time))
        conflict = cursor.fetchone()

        if conflict:
            cursor.close()
            connection.close()
            return "Time Slot Conflict! Resource Already Booked."

        # Insert booking as PENDING
        insert_query = """
        INSERT INTO bookings (user_id, resource_id, booking_date, start_time, end_time, status)
        VALUES (%s, %s, %s, %s, %s, 'pending')
        """

        cursor.execute(insert_query, (user_id, resource_id, booking_date, start_time, end_time))
        connection.commit()

        cursor.close()
        connection.close()

        return redirect("/teacher/my-bookings")

    cursor.close()
    connection.close()
    return render_template("book_resource.html", resources=resources)


# VIEW MY BOOKINGS
@teacher.route("/teacher/my-bookings")
def my_bookings():
    if session.get("role") != "teacher":
        return "Access Denied"

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT bookings.*, resources.name AS resource_name
    FROM bookings
    JOIN resources ON bookings.resource_id = resources.id
    WHERE bookings.user_id = %s
    ORDER BY booking_date DESC
    """

    cursor.execute(query, (session["user_id"],))
    bookings = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("my_bookings.html", bookings=bookings)