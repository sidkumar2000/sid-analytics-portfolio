from flask import Blueprint, render_template

from app.database import fetch_all

experience_bp = Blueprint("experience", __name__)


@experience_bp.route("/experience")
def experience():

    experiences = fetch_all("""
        SELECT *
        FROM experience
        ORDER BY start_date DESC
    """)

    return render_template(
        "experience.html",
        experiences=experiences
    )