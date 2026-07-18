from flask import Blueprint, request, jsonify, session
from db import get_connection

scheme_bp = Blueprint("scheme_bp", __name__)

# ================= GET ALL SCHEMES (PUBLIC) =================
@scheme_bp.route("/", methods=["GET"])
def get_schemes():

    con = get_connection()
    cur = con.cursor(dictionary=True)

    cur.execute("""
        SELECT s.id, s.title, s.description,
               s.discount, s.valid_till,
               d.name AS doctor_name
        FROM schemes s
        JOIN doctors d ON s.doctor_id = d.id
        ORDER BY s.valid_till DESC
    """)

    data = cur.fetchall()
    con.close()

    return jsonify(data)


# ================= DOCTOR ADD SCHEME =================
@scheme_bp.route("/", methods=["POST"])
def add_scheme():

    if "doctor_id" not in session:
        return jsonify({"success": False, "message": "Unauthorized"}), 401

    data = request.get_json()

    title = data.get("title")
    description = data.get("description")
    discount = data.get("discount")
    valid_till = data.get("valid_till")

    if not title or not description or not discount or not valid_till:
        return jsonify({"success": False}), 400

    con = get_connection()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO schemes
        (doctor_id, title, description, discount, valid_till)
        VALUES (%s,%s,%s,%s,%s)
    """, (
        session["doctor_id"],
        title,
        description,
        discount,
        valid_till
    ))

    con.commit()
    con.close()

    return jsonify({"success": True})
