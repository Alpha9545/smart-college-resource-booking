from flask import Blueprint, render_template, request, redirect, session, url_for
from models.db import get_db_connection

auth = Blueprint("auth", __name__)
@auth.route("/login", methods=["GET","POST"])
def login():

    error = None

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Check user credentials
        query = "SELECT * FROM users WHERE email=%s AND password=%s"
        cursor.execute(query,(email,password))

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        # If user does not exist
        if not user:
            error = "Invalid email or password."

        # If teacher account is not approved
        elif user["role"] == "teacher" and user["status"] != "approved":
            error = "Your account is waiting for admin approval."

        else:

            session["user_id"] = user["id"]
            session["role"] = user["role"]
            session["name"] = user["name"]

            if user["role"] == "admin":
                return redirect("/admin/dashboard")

            elif user["role"] == "teacher":
                return redirect("/teacher/dashboard")

            elif user["role"] == "student":
                return redirect("/student/dashboard")

    return render_template("login.html", error=error)

@auth.route("/register-teacher", methods=["GET","POST"])
def register_teacher():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        faculty_name = request.form["faculty_name"]

        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO users (name,email,password,role,faculty_name,status)
        VALUES (%s,%s,%s,'teacher',%s,'pending')
        """

        cursor.execute(query,(name,email,password,faculty_name))
        connection.commit()

        cursor.close()
        connection.close()

        return "Registration submitted. Wait for admin approval."

    return render_template("register_teacher.html")

# LOGOUT
@auth.route("/logout")
def logout():
    session.clear()
    return redirect("/login")