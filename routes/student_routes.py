from flask import Blueprint, session, render_template

student = Blueprint("student", __name__)

@student.route("/student/dashboard")
def student_dashboard():
    if session.get("role") != "student":
        return "Access Denied"
    return render_template("dashboard_student.html")