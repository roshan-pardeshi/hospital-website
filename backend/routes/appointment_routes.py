from flask import Blueprint, request, jsonify, session, current_app
from flask_mail import Message
from db import get_connection
import requests

appointment_bp = Blueprint("appointment_bp", __name__)

# =========================================================
# 🔹 GET ALL APPOINTMENTS (Admin / Doctor)
# =========================================================
@appointment_bp.route("/", methods=["GET"])
def get_appointments():

    con = get_connection()
    cur = con.cursor(dictionary=True)

    if "doctor_id" in session:
        cur.execute("""
            SELECT a.id, p.name AS patient_name,
                   p.age, p.gender,
                   a.appointment_date, a.status
            FROM appointments a
            JOIN patients p ON a.patient_id = p.id
            WHERE a.doctor_id = %s
            ORDER BY a.appointment_date DESC
        """, (session["doctor_id"],))
    else:
        cur.execute("""
            SELECT a.id, p.name AS patient_name,
                   p.age, p.gender,
                   d.name AS doctor_name,
                   a.appointment_date, a.status
            FROM appointments a
            JOIN patients p ON a.patient_id = p.id
            JOIN doctors d ON a.doctor_id = d.id
            ORDER BY a.appointment_date DESC
        """)

    data = cur.fetchall()
    con.close()

    return jsonify(data)


# =========================================================
# 🔹 ADMIN ADD APPOINTMENT
# =========================================================
@appointment_bp.route("/", methods=["POST"])
def add_appointment():

    data = request.get_json()

    patient_id = data.get("patient_id")
    doctor_id = data.get("doctor_id")
    appointment_date = data.get("appointment_date")
    status = data.get("status", "Pending")

    if not patient_id or not doctor_id or not appointment_date:
        return jsonify({"success": False}), 400

    con = get_connection()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO appointments
        (patient_id, doctor_id, appointment_date, status)
        VALUES (%s, %s, %s, %s)
    """, (patient_id, doctor_id, appointment_date, status))

    appointment_id = cur.lastrowid
    con.commit()
    con.close()

    return jsonify({
        "success": True,
        "appointment_id": appointment_id
    })


# =========================================================
# 🔹 PUBLIC BOOK APPOINTMENT (AGE + GENDER + EMAIL)
# =========================================================
@appointment_bp.route("/public", methods=["POST"])
def public_appointment():

    data = request.get_json()

    patient_name = data.get("patient_name")
    doctor_id = data.get("doctor_id")
    appointment_date = data.get("appointment_date")
    patient_email = data.get("patient_email")
    age = data.get("age")
    gender = data.get("gender")

    if not patient_name or not doctor_id or not appointment_date:
        return jsonify({"success": False, "message": "Missing data"}), 400

    con = get_connection()
    cur = con.cursor()

    # 🔹 Insert Patient (Age + Gender + Email)
    cur.execute(
        "INSERT INTO patients (name, email, age, gender) VALUES (%s, %s, %s, %s)",
        (patient_name, patient_email, age, gender)
    )

    patient_id = cur.lastrowid

    # 🔹 Insert Appointment
    cur.execute(
        "INSERT INTO appointments (patient_id, doctor_id, appointment_date, status) VALUES (%s,%s,%s,%s)",
        (patient_id, doctor_id, appointment_date, "Pending")
    )

    appointment_id = cur.lastrowid

    con.commit()
    con.close()

    # =========================================================
    # 📧 EMAIL SECTION
    # =========================================================
    try:
        mail = current_app.extensions['mail']

        # Patient Email
        if patient_email:
            msg_patient = Message(
                "Appointment Confirmation - Shri Gajanan Hospital",
                sender=current_app.config['MAIL_USERNAME'],
                recipients=[patient_email]
            )

            msg_patient.body = f"""
Hello {patient_name},

Your appointment request has been received successfully.

Appointment ID: {appointment_id}
Date: {appointment_date}
Age: {age}
Gender: {gender}

Our hospital team will contact you soon.

Thank You,
Shri Gajanan Hospital
"""

            mail.send(msg_patient)

        # Admin Email
        msg_admin = Message(
            "New Appointment Received",
            sender=current_app.config['MAIL_USERNAME'],
            recipients=["admin@gmail.com"]
        )

        msg_admin.body = f"""
New Appointment Booked:

Patient Name: {patient_name}
Age: {age}
Gender: {gender}
Doctor ID: {doctor_id}
Appointment Date: {appointment_date}
Appointment ID: {appointment_id}
"""

        mail.send(msg_admin)

    except Exception as e:
        print("Email Error:", e)

    return jsonify({
        "success": True,
        "appointment_id": appointment_id
    })


# =========================================================
# 👨‍⚕️ DOCTOR APPOINTMENTS
# =========================================================
@appointment_bp.route("/doctor", methods=["GET"])
def doctor_appointments():

    if "doctor_id" not in session:
        return jsonify({"success": False, "message": "Unauthorized"}), 401

    con = get_connection()
    cur = con.cursor(dictionary=True)

    cur.execute("""
        SELECT a.id, a.appointment_date, a.status,
               p.name AS patient_name,
               p.age, p.gender
        FROM appointments a
        JOIN patients p ON a.patient_id = p.id
        WHERE a.doctor_id = %s
        ORDER BY a.appointment_date DESC
    """, (session["doctor_id"],))

    data = cur.fetchall()
    con.close()

    return jsonify(data)


# =========================================================
# 👨‍⚕️ DOCTOR UPDATE STATUS
# =========================================================
@appointment_bp.route("/doctor/update/<int:appointment_id>", methods=["PUT"])
def doctor_update_status(appointment_id):

    if "doctor_id" not in session:
        return jsonify({"success": False}), 401

    data = request.get_json()
    new_status = data.get("status")

    if new_status not in ["Completed", "Cancelled"]:
        return jsonify({"success": False}), 400

    con = get_connection()
    cur = con.cursor()

    cur.execute("""
        UPDATE appointments
        SET status=%s
        WHERE id=%s AND doctor_id=%s
    """, (new_status, appointment_id, session["doctor_id"]))

    con.commit()
    con.close()

    return jsonify({"success": True})

# =========================================================
# 🔔 ADMIN UPDATE STATUS + SEND SMS
# =========================================================
@appointment_bp.route("/admin/update/<int:appointment_id>", methods=["PUT"])
def admin_update_status(appointment_id):

    if "admin_id" not in session:
        return jsonify({"success": False}), 401

    data = request.get_json()
    new_status = data.get("status")

    con = get_connection()
    cur = con.cursor(dictionary=True)

    # Get appointment details
    cur.execute("""
        SELECT a.id, a.appointment_date,
               p.name AS patient_name,
               p.phone,
               d.name AS doctor_name
        FROM appointments a
        JOIN patients p ON a.patient_id = p.id
        JOIN doctors d ON a.doctor_id = d.id
        WHERE a.id=%s
    """, (appointment_id,))

    appointment = cur.fetchone()

    if not appointment:
        con.close()
        return jsonify({"success": False}), 404

    # Update status
    cur.execute("""
        UPDATE appointments
        SET status=%s
        WHERE id=%s
    """, (new_status, appointment_id))

    con.commit()

    # Send SMS only if confirmed
    if new_status == "Confirmed":
        try:
            import requests

            url = "https://www.fast2sms.com/dev/bulkV2"

            message = f"""
Hello {appointment['patient_name']},
Your appointment has been CONFIRMED.

Doctor: {appointment['doctor_name']}
Date: {appointment['appointment_date']}

Shri Gajanan Hospital
"""

            payload = {
                'sender_id': 'FSTSMS',
                'message': message,
                'language': 'english',
                'route': 'q',
                'numbers': appointment['phone']
            }

            headers = {
                'authorization': 'IlViFm9TfB92LSa3LlPsWAm5sdOVIAV3YlybFTUfXUIB2DDWXwzsizZeO3NZ',
                'Content-Type': "application/x-www-form-urlencoded"
            }

            response = requests.post(url, data=payload, headers=headers)
            print("SMS Response:", response.text)

        except Exception as e:
            print("SMS Error:", e)

    con.close()
    return jsonify({"success": True})

# =========================================================
# 🔍 PUBLIC TRACK APPOINTMENT
# =========================================================
@appointment_bp.route("/track/<int:appointment_id>", methods=["GET"])
def track_appointment(appointment_id):

    con = get_connection()
    cur = con.cursor(dictionary=True)

    cur.execute("""
        SELECT id, appointment_date, status
        FROM appointments
        WHERE id=%s
    """, (appointment_id,))

    data = cur.fetchone()
    con.close()

    if data:
        return jsonify(data)
    else:
        return jsonify({
            "success": False,
            "message": "Invalid Appointment ID"
        }), 404