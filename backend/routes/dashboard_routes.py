from flask import Blueprint, jsonify
from db import get_connection

dashboard_bp = Blueprint("dashboard_bp", __name__)

@dashboard_bp.route("/", methods=["GET"])
def dashboard_stats():
    con = get_connection()
    cur = con.cursor(dictionary=True)

    cur.execute("SELECT COUNT(*) AS total_doctors FROM doctors")
    doctors = cur.fetchone()["total_doctors"]

    cur.execute("SELECT COUNT(*) AS total_patients FROM patients")
    patients = cur.fetchone()["total_patients"]

    cur.execute("SELECT COUNT(*) AS total_appointments FROM appointments")
    appointments = cur.fetchone()["total_appointments"]

    cur.execute("""
        SELECT COUNT(*) AS today_appointments
        FROM appointments
        WHERE appointment_date = CURDATE()
    """)
    today = cur.fetchone()["today_appointments"]

    con.close()

    return jsonify({
        "doctors": doctors,
        "patients": patients,
        "appointments": appointments,
        "today": today
    })
