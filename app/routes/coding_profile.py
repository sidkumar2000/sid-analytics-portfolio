from flask import Blueprint, render_template

from app.database import fetch_all


coding_profile_bp = Blueprint(
    "coding_profile",
    __name__
)


@coding_profile_bp.route("/coding-profiles")
def coding_profiles():

    profiles = fetch_all("""
        SELECT *
        FROM coding_profiles
        ORDER BY profile_id ASC
    """)

    return render_template(
        "coding_profiles.html",
        profiles=profiles
    )