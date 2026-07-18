from flask import Blueprint, request, jsonify
from db import get_connection

doctor_bp = Blueprint("doctor_bp", __name__)

# GET all doctors
@doctor_bp.route("/", methods=["GET"])
def get_doctors():
    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM doctors")
    data = cur.fetchall()
    con.close()
    return jsonify(data)


# ADD doctor
@doctor_bp.route("/", methods=["POST"])
def add_doctor():
    data = request.get_json()

    if not data:
        return jsonify({"success": False, "message": "No JSON data received"}), 400

    name = data.get("name")
    specialization = data.get("specialization")
    contact = data.get("contact")

    if not name or not specialization or not contact:
        return jsonify({"success": False, "message": "Missing data"}), 400

    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO doctors (name, specialization, phone) VALUES (%s,%s,%s)",
        (name, specialization, contact)
    )
    con.commit()
    con.close()

    return jsonify({"success": True, "message": "Doctor added successfully"})
