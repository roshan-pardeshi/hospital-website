from flask import Blueprint, request, jsonify
from db import get_connection

admin_bp = Blueprint("admin_bp", __name__)

# ===============================
# ADMIN LOGIN
# ===============================
@admin_bp.route("/login", methods=["POST"])
def admin_login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM admin WHERE username=%s AND password=%s",
        (username, password)
    )
    admin = cursor.fetchone()

    cursor.close()
    conn.close()

    if admin:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"message": "Invalid credentials"}), 401


# ===============================
# VIEW ALL APPOINTMENTS
# ===============================
@admin_bp.route("/appointments", methods=["GET"])
def get_all_appointments():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT a.id, p.name, p.mobile, d.name AS doctor,
               a.appointment_date, a.problem, a.status
        FROM appointment a
        JOIN patient p ON a.patient_id = p.id
        JOIN doctor d ON a.doctor_id = d.id
        ORDER BY a.id DESC
    """)

    appointments = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(appointments)


# ===============================
# APPROVE / REJECT APPOINTMENT
# ===============================
@admin_bp.route("/appointment/status", methods=["PUT"])
def update_appointment_status():
    data = request.json
    appointment_id = data.get("appointment_id")
    status = data.get("status")  # Approved / Rejected

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE appointment SET status=%s WHERE id=%s",
        (status, appointment_id)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Appointment status updated"})
