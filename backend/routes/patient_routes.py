from flask import Blueprint, request, jsonify
from db import get_connection

patient_bp = Blueprint("patient_bp", __name__)

# GET all patients
@patient_bp.route("/", methods=["GET"])
def get_patients():
    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM patients ORDER BY id DESC")
    data = cur.fetchall()
    con.close()
    return jsonify(data)

# ADD patient
@patient_bp.route("/", methods=["POST"])
def add_patient():
    data = request.get_json()

    name = data.get("name")
    age = data.get("age")
    gender = data.get("gender")
    phone = data.get("phone")

    if not name or not age or not gender or not phone:
        return jsonify({"success": False, "message": "All fields required"}), 400

    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO patients (name, age, gender, phone) VALUES (%s,%s,%s,%s)",
        (name, age, gender, phone)
    )
    con.commit()
    con.close()

    return jsonify({"success": True})
