from flask import Blueprint, request, jsonify
from db import get_connection

services_bp = Blueprint("services_bp", __name__)

# GET all services
@services_bp.route("/", methods=["GET"])
def get_services():
    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM services")
    data = cur.fetchall()
    con.close()
    return jsonify(data)

# ADD service (Admin use)
@services_bp.route("/", methods=["POST"])
def add_service():
    data = request.get_json()

    title = data.get("title")
    description = data.get("description")
    status = data.get("status")

    if not title or not description:
        return jsonify({"success": False}), 400

    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO services (title, description, status) VALUES (%s,%s,%s)",
        (title, description, status)
    )
    con.commit()
    con.close()

    return jsonify({"success": True})
