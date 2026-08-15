# from flask import Blueprint, render_template

# from app.database import fetch_one

# home_bp = Blueprint("home", __name__)


# @home_bp.route("/")
# def home():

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
#         "index.html",
#         profile=profile,
#         summary=summary
#     )

from flask import Blueprint, render_template

from app.database import fetch_one, fetch_all

home_bp = Blueprint("home", __name__)


@home_bp.route("/")
def home():

    # ==========================
    # Personal Information
    # ==========================

    profile = fetch_one("""
        SELECT *
        FROM personal_info
        LIMIT 1
    """)

    # ==========================
    # Professional Summary
    # ==========================

    summary = fetch_one("""
        SELECT *
        FROM professional_summary
        LIMIT 1
    """)
    
    skills_data = fetch_all("""
        SELECT category, skill_name 
        FROM technical_skills 
        ORDER BY category, skill_name
    """)
    skills = fetch_all("""
        SELECT category, skill_name
        FROM technical_skills
        ORDER BY category, skill_name
        LIMIT 12
    """)

    # ==========================
    # Featured Projects
    # ==========================

    projects = fetch_all("""
        SELECT *
        FROM projects
        ORDER BY project_id DESC
        LIMIT 3
    """)

    return render_template(
        "index.html",
        profile=profile,
        summary=summary,
        skills=skills,
        projects=projects
    )