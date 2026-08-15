from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import check_password_hash

from app.database import fetch_one


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        # Validate empty fields
        if not email or not password:
            flash("Please enter email and password.", "error")
            return render_template("admin/login.html")

        # Find admin by email
        admin = fetch_one(
            """
            SELECT admin_id, full_name, email, password
            FROM admin_users
            WHERE email = %s
            """,
            (email,)
        )

        # Check password
        if admin and check_password_hash(admin["password"], password):

            session["admin_id"] = admin["admin_id"]
            session["admin_name"] = admin["full_name"]
            session["admin_email"] = admin["email"]

            flash("Login successful.", "success")

            return redirect(url_for("admin.dashboard"))

        flash("Invalid email or password.", "error")

    return render_template("admin/login.html")


@admin_bp.route("/dashboard")
def dashboard():

    if "admin_id" not in session:
        return redirect(url_for("admin.login"))

    return render_template(
        "admin/dashboard.html",
        admin_name=session.get("admin_name")
    )


@admin_bp.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out.", "success")

    return redirect(url_for("admin.login"))