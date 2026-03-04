# 🎓 Smart College Resource Booking System

A **web-based resource management system** that allows colleges to manage and schedule the booking of **classrooms, labs, seminar halls, and other resources** efficiently.

This system prevents **double booking**, provides a **calendar view of availability**, and allows administrators to **approve or reject booking requests**.

---

## 🚀 Features

✔️ Admin Resource Management  
✔️ Teacher Resource Booking Requests  
✔️ Admin Approval Workflow  
✔️ Conflict Prevention (No Double Booking)  
✔️ Calendar View for Resource Availability  
✔️ Teacher Registration with Admin Approval  
✔️ Analytics Dashboard  
✔️ Modern Responsive UI (Tailwind CSS)

---

## 👥 User Roles

### 🛠️ Admin
- Add and manage resources
- Approve or reject booking requests
- View booking analytics
- Manage teacher accounts

### 👨‍🏫 Teacher
- Register account
- Request booking for labs/classrooms
- View booking status (Pending / Approved / Rejected)

### 🎓 Student
- View resource availability
- Access calendar showing bookings

---

## 🖥️ Tech Stack

| Layer | Technology |
|------|-------------|
| Backend | Python Flask |
| Database | MySQL (XAMPP) |
| Frontend | HTML, Tailwind CSS, JavaScript |
| Calendar | FullCalendar.js |
| Charts | Chart.js |
| Version Control | Git & GitHub |

---

## 📅 Booking Workflow

1️⃣ Teacher submits booking request  
2️⃣ Request status becomes **Pending**  
3️⃣ Admin reviews request  
4️⃣ Admin **Approves / Rejects** request  
5️⃣ Approved bookings appear in the **calendar view**

---

## 🔒 Conflict Prevention Logic

The system prevents overlapping bookings using time-slot validation:
(new_start < existing_end) AND (new_end > existing_start)


This ensures that **no two bookings can occupy the same resource at the same time**.

---

## 📊 System Modules

- Authentication System
- Resource Management
- Teacher Booking System
- Admin Approval System
- Calendar Visualization
- Analytics Dashboard

---

## 📂 Project Structure
smart-college-resource-booking/
│
├── app.py
├── config.py
│
├── database/
│ └── schema.sql
│
├── models/
│ └── db.py
│
├── routes/
│ ├── auth_routes.py
│ ├── admin_routes.py
│ ├── teacher_routes.py
│ ├── student_routes.py
│ └── api_routes.py
│
├── templates/
│ ├── home.html
│ ├── login.html
│ ├── dashboard_admin.html
│ ├── dashboard_teacher.html
│ └── dashboard_student.html
│
├── static/
│ ├── css
│ ├── js
│ └── images
│
└── README.md



---

## ⚙️ Installation Guide

### 1️⃣ Clone the Repository

---

### 2️⃣ Install Dependencies
pip install flask mysql-connector-python python-dotenv

---

### 3️⃣ Start XAMPP

Start:

- Apache
- MySQL

---

### 4️⃣ Import Database

Open **phpMyAdmin**

Import:
database/schema.sql


---

### 5️⃣ Run the Project


---

## 📸 Screenshots


## 🎯 Future Improvements

- Email notifications for booking approval
- Resource search & filters
- Mobile app integration
- Real-time notifications

---

## 👨‍💻 Author

**Prajwal Shekhar Maka**  
TY BBA-CA Major Project

---

## 📜 License

This project is created for **educational purposes**.
