from flask import Blueprint, render_template

from app.database import fetch_all

skills_bp = Blueprint("skills", __name__)


@skills_bp.route("/skills")
def skills():

    skills = fetch_all("""
        SELECT *
        FROM skills
        ORDER BY category, proficiency DESC
    """)

    return render_template(
        "skills.html",
        skills=skills
    )