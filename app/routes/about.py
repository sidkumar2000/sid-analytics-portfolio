# from flask import Blueprint, render_template

# from app.database import fetch_one

# about_bp = Blueprint("about", __name__)


# @about_bp.route("/about")
# def about():

#     profile = fetch_one("""
#         SELECT *
#         FROM personal_info
#         LIMIT 1
#     """)

#     summary = fetch_one("""
#         SELECT *
#         FROM professional_summary
#         LIMIT 1
#     """)

#     return render_template(
#         "about.html",
#         profile=profile,
#         summary=summary
#     )

from flask import Blueprint, render_template

from app.database import fetch_one, fetch_all

about_bp = Blueprint("about", __name__)


@about_bp.route("/about")
def about():

    profile = fetch_one("""
        SELECT * FROM personal_info
        LIMIT 1
    """)

    summary = fetch_one("""
        SELECT * FROM professional_summary
        LIMIT 1
    """)

    experience = fetch_all("""

        SELECT *

        FROM experience

        ORDER BY start_date DESC

    """)

    return render_template(

        "about.html",

        profile=profile,
        summary=summary,
        experience=experience,
        resume_url="/static/resume/resume.pdf"

    )