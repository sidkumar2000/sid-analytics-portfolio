from flask import Blueprint, render_template

from app.database import fetch_all


certificate_bp = Blueprint("certificate", __name__)


@certificate_bp.route("/certifications")
def certifications():

    certifications = fetch_all("""
        SELECT *
        FROM certifications
        ORDER BY issue_date DESC
    """)

    return render_template(
        "certifications.html",
        certifications=certifications
    )