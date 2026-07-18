from flask import (
    Flask,
    render_template,
    request,
    jsonify,
    redirect,
    send_from_directory,
    session
)
from flask_cors import CORS
from flask_mail import Mail, Message
import os
from werkzeug.security import check_password_hash
from db import get_connection

# ---------------- PATH CONFIG ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "../admin"),
    static_folder=os.path.join(BASE_DIR, "../admin")
)

app.secret_key = "supersecretkey123"
CORS(app)

# =========================================================
# 📧 EMAIL CONFIGURATION
# =========================================================

# app.config['MAIL_SERVER'] = 'smtp.gmail.com'
# app.config['MAIL_PORT'] = 587
# app.config['MAIL_USE_TLS'] = True
# app.config['MAIL_USERNAME'] = 'roshanpardeshi35@gmail.com'   # <-- Tujha Gmail
# app.config['MAIL_PASSWORD'] = 'roshan2006rp'     # <-- Gmail App Password

# mail = Mail(app)

# =========================================================
# ---------------- API BLUEPRINTS -------------------------
# =========================================================

from routes.appointment_routes import appointment_bp
from routes.doctor_routes import doctor_bp
from routes.scheme_routes import scheme_bp
from routes.patient_routes import patient_bp
from routes.dashboard_routes import dashboard_bp
from routes.services_routes import services_bp
from routes.contact_routes import contact_bp

app.register_blueprint(contact_bp, url_prefix="/api/contact")
app.register_blueprint(services_bp, url_prefix="/api/services")
app.register_blueprint(dashboard_bp, url_prefix="/api/dashboard")
app.register_blueprint(appointment_bp, url_prefix="/api/appointments")
app.register_blueprint(doctor_bp, url_prefix="/api/doctors")
app.register_blueprint(scheme_bp, url_prefix="/api/schemes")
app.register_blueprint(patient_bp, url_prefix="/api/patients")

# =========================================================
# 🌍 PUBLIC WEBSITE
# =========================================================

@app.route("/")
def public_home():
    return send_from_directory(ROOT_DIR, "index.html")

@app.route("/appointment")
def public_appointment_page():
    return send_from_directory(ROOT_DIR, "appointment.html")

@app.route("/assets/<path:filename>")
def public_assets(filename):
    return send_from_directory(os.path.join(ROOT_DIR, "assets"), filename)

@app.route("/services")
def public_services():
    return send_from_directory(ROOT_DIR, "services.html")

@app.route("/contact")
def public_contact():
    return send_from_directory(ROOT_DIR, "contact.html")

@app.route("/schemes")
def public_schemes():
    return send_from_directory(ROOT_DIR, "schemes.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/track")
def public_track():
    return send_from_directory(ROOT_DIR, "track.html")

@app.route("/doctors")
def public_doctors():
    return send_from_directory(ROOT_DIR, "doctors.html")

# =========================================================
# 🔐 ADMIN LOGIN
# =========================================================

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "GET":
        return render_template("login.html")

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"success": False}), 400

    username = data.get("username")
    password = data.get("password")

    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM admin WHERE username=%s", (username,))
    admin = cur.fetchone()
    con.close()

    if admin and check_password_hash(admin["password"], password):
        session["admin_id"] = admin["id"]
        return jsonify({"success": True, "redirect": "/dashboard"})
    else:
        return jsonify({"success": False}), 401

# =========================================================
# 👨‍⚕️ DOCTOR LOGIN
# =========================================================

@app.route("/doctor/login", methods=["GET", "POST"])
def doctor_login():

    if request.method == "GET":
        return render_template("doctor_login.html")

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"success": False}), 400

    username = data.get("username")
    password = data.get("password")

    con = get_connection()
    cur = con.cursor(dictionary=True)
    cur.execute("SELECT * FROM doctors WHERE username=%s", (username,))
    doctor = cur.fetchone()
    con.close()

    if doctor and check_password_hash(doctor["password"], password):
        session["doctor_id"] = doctor["id"]
        return jsonify({"success": True, "redirect": "/doctor/dashboard"})
    else:
        return jsonify({"success": False}), 401

# =========================================================
# 🔐 ADMIN PROTECTED PAGES
# =========================================================

@app.route("/dashboard")
def dashboard():
    if "admin_id" not in session:
        return redirect("/admin/login")
    return render_template("dashboard.html")

@app.route("/doctors")
def doctors_page():
    if "admin_id" not in session:
        return redirect("/admin/login")
    return render_template("doctors.html")

@app.route("/appointments")
def appointments_page():
    if "admin_id" not in session:
        return redirect("/admin/login")
    return render_template("appointments.html")

@app.route("/patients")
def patients_page():
    if "admin_id" not in session:
        return redirect("/admin/login")
    return render_template("patients.html")

@app.route("/messages")
def admin_messages():
    if "admin_id" not in session:
        return redirect("/admin/login")
    return render_template("messages.html")

# =========================================================
# 👨‍⚕️ DOCTOR DASHBOARD
# =========================================================

@app.route("/doctor/dashboard")
def doctor_dashboard():
    if "doctor_id" not in session:
        return redirect("/doctor/login")
    return render_template("doctor_dashboard.html")


@app.route("/admin/doctors")
def admin_doctors():
    if "admin_id" not in session:
        return redirect("/admin/login")
    return render_template("doctors.html")


# ================= 🔔 ADMIN NOTIFICATION =================

@app.route("/admin/new_appointments")
def new_appointments():

    if "admin_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM appointments WHERE is_seen = FALSE")
    count = cur.fetchone()[0]
    con.close()

    return jsonify({"new_count": count})


@app.route("/admin/mark_seen", methods=["POST"])
def mark_seen():

    if "admin_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    con = get_connection()
    cur = con.cursor()
    cur.execute("UPDATE appointments SET is_seen = TRUE WHERE is_seen = FALSE")
    con.commit()
    con.close()

    return jsonify({"success": True})

@app.route("/admin/update_appointment_status/<int:appointment_id>", methods=["PUT"])
def update_appointment_status(appointment_id):

    if "admin_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.json
    new_status = data.get("status")

    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "UPDATE appointments SET status=%s WHERE id=%s",
        (new_status, appointment_id)
    )
    con.commit()
    con.close()

    return jsonify({"success": True})


# =========================================================
# 🚪 LOGOUT
# =========================================================

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# =========================================================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True) #10.43.210.75