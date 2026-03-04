from flask import Blueprint, render_template, request, redirect, session
from models.db import get_db_connection

admin = Blueprint("admin", __name__)

# ADMIN DASHBOARD
@admin.route("/admin/dashboard")
def admin_dashboard():
    if session.get("role") != "admin":
        return "Access Denied"
    return render_template("dashboard_admin.html")


# ADD RESOURCE
@admin.route("/admin/add-resource", methods=["GET", "POST"])
def add_resource():
    if session.get("role") != "admin":
        return "Access Denied"

    if request.method == "POST":
        name = request.form["name"]
        r_type = request.form["type"]
        capacity = request.form["capacity"]
        description = request.form["description"]

        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO resources (name, type, capacity, description)
        VALUES (%s, %s, %s, %s)
        """
        cursor.execute(query, (name, r_type, capacity, description))
        connection.commit()

        cursor.close()
        connection.close()

        return redirect("/admin/view-resources")

    return render_template("add_resource.html")


# VIEW RESOURCES
@admin.route("/admin/view-resources")
def view_resources():
    if session.get("role") != "admin":
        return "Access Denied"

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM resources")
    resources = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("view_resources.html", resources=resources)

# VIEW ALL BOOKINGS (Admin)
@admin.route("/admin/bookings")
def view_bookings():
    if session.get("role") != "admin":
        return "Access Denied"

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT bookings.*, users.name AS teacher_name, resources.name AS resource_name
    FROM bookings
    JOIN users ON bookings.user_id = users.id
    JOIN resources ON bookings.resource_id = resources.id
    ORDER BY booking_date DESC
    """

    cursor.execute(query)
    bookings = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("admin_bookings.html", bookings=bookings)


# APPROVE BOOKING
@admin.route("/admin/approve/<int:booking_id>")
def approve_booking(booking_id):
    if session.get("role") != "admin":
        return "Access Denied"

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("UPDATE bookings SET status='approved' WHERE id=%s", (booking_id,))
    connection.commit()

    cursor.close()
    connection.close()

    return redirect("/admin/bookings")


# REJECT BOOKING
@admin.route("/admin/reject/<int:booking_id>")
def reject_booking(booking_id):
    if session.get("role") != "admin":
        return "Access Denied"

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("UPDATE bookings SET status='rejected' WHERE id=%s", (booking_id,))
    connection.commit()

    cursor.close()
    connection.close()

    return redirect("/admin/bookings")

# ADMIN ANALYTICS
@admin.route("/admin/analytics")
def admin_analytics():
    if session.get("role") != "admin":
        return "Access Denied"

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Resource Usage
    resource_query = """
    SELECT resources.name, COUNT(bookings.id) AS total
    FROM resources
    LEFT JOIN bookings ON resources.id = bookings.resource_id
    GROUP BY resources.id
    """
    cursor.execute(resource_query)
    resource_data = cursor.fetchall()

    # Booking Status Count
    status_query = """
    SELECT status, COUNT(*) AS total
    FROM bookings
    GROUP BY status
    """
    cursor.execute(status_query)
    status_data = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "admin_analytics.html",
        resource_data=resource_data,
        status_data=status_data
    )

@admin.route("/admin/teachers")
def view_teachers():

    if session.get("role") != "admin":
        return "Access Denied"

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users WHERE role='teacher'")
    teachers = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("admin_teachers.html",teachers=teachers)

@admin.route("/admin/approve-teacher/<int:id>")
def approve_teacher(id):

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("UPDATE users SET status='approved' WHERE id=%s",(id,))
    connection.commit()

    cursor.close()
    connection.close()

    return redirect("/admin/teachers")