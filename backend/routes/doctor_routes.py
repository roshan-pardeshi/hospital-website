from flask import Blueprint, request, jsonify
from db import get_connection

doctor_bp = Blueprint("doctor_bp", __name__)

# ================= GET ALL DOCTORS =================
@doctor_bp.route("/", methods=["GET"])
def get_doctors():
    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM doctors")
    data = cur.fetchall()
    con.close()

    # 🔥 Convert timedelta to string
    for doctor in data:
        for key, value in doctor.items():
            if hasattr(value, "total_seconds"):  # means timedelta
                doctor[key] = str(value)

    return jsonify(data)



# ================= ADD DOCTOR =================
@doctor_bp.route("/", methods=["POST"])
def add_doctor():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"success": False, "message": "No JSON received"}), 400

    name = data.get("name")
    specialization = data.get("specialization")
    phone = data.get("phone")
    available_days = data.get("available_days")
    start_time = data.get("start_time")
    end_time = data.get("end_time")

    print("DATA RECEIVED:", data)

    if not name or not specialization or not phone:
        return jsonify({"success": False, "message": "Missing required fields"}), 400

    con = get_connection()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO doctors
        (name, specialization, phone, available_days, start_time, end_time)
        VALUES (%s,%s,%s,%s,%s,%s)
    """, (name, specialization, phone, available_days, start_time, end_time))

    con.commit()
    con.close()

    return jsonify({"success": True})


# ================= DELETE DOCTOR =================
@doctor_bp.route("/<int:id>", methods=["DELETE"])
def delete_doctor(id):

    con = get_connection()
    cur = con.cursor()

    cur.execute("DELETE FROM doctors WHERE id=%s", (id,))
    con.commit()
    con.close()

    return jsonify({"success": True})


# ================= UPDATE DOCTOR =================
@doctor_bp.route("/<int:id>", methods=["PUT"])
def update_doctor(id):

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"success": False, "message": "No JSON received"}), 400

    name = data.get("name")
    specialization = data.get("specialization")
    phone = data.get("phone")
    available_days = data.get("available_days")
    start_time = data.get("start_time")
    end_time = data.get("end_time")

    if not name or not specialization or not phone:
        return jsonify({"success": False, "message": "Missing required fields"}), 400

    con = get_connection()
    cur = con.cursor()

    cur.execute("""
        UPDATE doctors
        SET name=%s,
            specialization=%s,
            phone=%s,
            available_days=%s,
            start_time=%s,
            end_time=%s
        WHERE id=%s
    """, (name, specialization, phone,
          available_days, start_time, end_time, id))

    con.commit()
    con.close()

    return jsonify({"success": True})
