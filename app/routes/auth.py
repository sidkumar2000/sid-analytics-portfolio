from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash

from app.database import fetch_one


auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        admin = fetch_one("""
            SELECT admin_id, full_name, email, password
            FROM admin_users
            WHERE email = %s
            LIMIT 1
        """, (email,))

        if admin and check_password_hash(admin["password"], password):

            session["admin_id"] = admin["admin_id"]
            session["admin_name"] = admin["full_name"]
            session["admin_email"] = admin["email"]

            return redirect(url_for("admin.dashboard"))

        flash("Invalid email or password.", "danger")

    return render_template("admin/login.html")


@auth_bp.route("/admin/logout")
def admin_logout():

    session.clear()

    return redirect(url_for("auth.admin_login"))