# 🏥 Hospital Management System

A **Full Stack Hospital Management System** built using **Python Flask, MySQL, HTML, CSS, and JavaScript**. This application helps hospitals manage doctors and patient appointments through an easy-to-use web interface.

---

## 📌 Overview

The Hospital Management System is designed to simplify hospital operations by allowing patients to book appointments online while enabling administrators to manage doctors and appointments from a centralized dashboard.

---

## ✨ Features

### 👨‍⚕️ Patient Module

* Book appointments online
* Select doctor and appointment date
* User-friendly appointment form
* Instant booking confirmation

### 🔐 Admin Module

* Secure admin login
* Add new doctors
* Update doctor information
* Delete doctors
* View all appointments
* Manage patient records
* Dashboard with appointment details

### ⚙️ System Features

* Responsive web interface
* Real-time data management
* Dynamic doctor list
* REST API-based communication
* MySQL database integration

---

## 🛠️ Tech Stack

### Frontend

* HTML5
* CSS3
* JavaScript
* Bootstrap (if used)

### Backend

* Python
* Flask

### Database

* MySQL

### Tools

* Visual Studio Code
* Git & GitHub
* MySQL Workbench

---

i have use multiple apis in this project to swolved multiple problem and eassyshow it 

## 📂 Project Structure

```text
Hospital-Management-System/
│
├── app.py
├── config.py
├── requirements.txt
├── database/
├── templates/
│   ├── index.html
│   ├── admin/
│   └── patient/
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── audio/
├── routes/
├── models/
└── README.md
```

---

## 🔄 System Workflow

1. Patient opens the website.
2. Patient fills the appointment form.
3. JavaScript sends the form data to the Flask backend using the Fetch API.
4. Flask validates the request.
5. Appointment details are stored in the MySQL database.
6. The administrator can view and manage appointments from the dashboard.

---

## 🌐 Application Architecture

```text
Frontend (HTML, CSS, JavaScript)
            │
            ▼
      Flask REST APIs
            │
            ▼
      Python Business Logic
            │
            ▼
       MySQL Database
```

---

## 📡 Sample API Endpoints

| Method | Endpoint                | Description         |
| ------ | ----------------------- | ------------------- |
| GET    | /api/doctors            | Get all doctors     |
| POST   | /api/book-appointment   | Book an appointment |
| GET    | /api/appointments       | View appointments   |
| POST   | /api/add-doctor         | Add a new doctor    |
| DELETE | /api/delete-doctor/<id> | Delete a doctor     |

---

## 💾 Database

Main tables used in the project:

* Doctors
* Appointments
* Admin (if authentication is enabled)

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Hospital-Management-System.git
```

### Navigate to the Project

```bash
cd Hospital-Management-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure MySQL

* Create a MySQL database.
* Import the SQL file (if available).
* Update your database credentials in the Flask configuration.

### Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

---

## 📚 What I Learned

* Building Full Stack Web Applications
* Flask Routing and REST APIs
* CRUD Operations
* MySQL Database Integration
* JavaScript Fetch API
* Form Validation
* Backend and Frontend Communication
* Project Structure and Code Organization

---

## 🔮 Future Enhancements

* Patient Login & Registration
* Doctor Login Panel
* Online Payment Integration
* Email Notifications
* SMS Appointment Alerts
* Medical Report Upload
* Prescription Management
* Dashboard Analytics
* Role-Based Authentication

---

## 👨‍💻 Author

**Roshan Pardeshi**

* 🎓 B.E. Computer Engineering Student
* 💻 Python Full Stack Developer
* 📊 Aspiring Data Analyst & AI Developer

---

## 📄 License

This project is developed for educational and learning purposes.
