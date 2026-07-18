from flask import Blueprint, request, jsonify
from db import get_connection

contact_bp = Blueprint("contact_bp", __name__)

@contact_bp.route("/", methods=["POST"])
def save_contact():
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    subject = data.get("subject")
    message = data.get("message")

    if not name or not email or not message:
        return jsonify({"success": False}), 400

    con = get_connection()
    cur = con.cursor()

    cur.execute("""
        INSERT INTO contact_messages (name, email, subject, message)
        VALUES (%s,%s,%s,%s)
    """, (name, email, subject, message))

    con.commit()
    con.close()

    return jsonify({"success": True})

# GET all contact messages (Admin)
@contact_bp.route("/all", methods=["GET"])
def get_all_messages():
    from flask import session

    if "admin_id" not in session:
        return jsonify({"success": False, "message": "Unauthorized"}), 401

    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("""
        SELECT * FROM contact_messages
        ORDER BY created_at DESC
    """)
    data = cur.fetchall()
    con.close()

    return jsonify(data)
