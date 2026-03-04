from flask import Flask, render_template
from config import Config
from models.db import get_db_connection
from routes.auth_routes import auth
from routes.admin_routes import admin
from routes.teacher_routes import teacher
from routes.student_routes import student
from routes.api_routes import api



app = Flask(__name__)
app.config.from_object(Config)

app.register_blueprint(auth)
app.register_blueprint(admin)
app.register_blueprint(teacher)
app.register_blueprint(student)
app.register_blueprint(api)

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/test-db")
def test_db():
    connection = get_db_connection()
    if connection:
        connection.close()
        return "Database Connection Successful!"
    else:
        return "Database Connection Failed!"


if __name__ == "__main__":
    app.run(debug=True)