from flask import Blueprint, render_template, request

from app.database import fetch_all, fetch_one


project_bp = Blueprint("project", __name__)


# ==========================================
# Projects Page
# ==========================================

@project_bp.route("/projects")
def projects():

    category = request.args.get("category")
    print("PROJECT CATEGORY:", category)

    if category:

        projects = fetch_all("""
            SELECT *
            FROM projects
            WHERE category = %s
            ORDER BY display_order ASC, project_id DESC
        """, (category,))

    else:

        projects = fetch_all("""
            SELECT *
            FROM projects
            ORDER BY display_order ASC, project_id DESC
        """)

    categories = fetch_all("""
        SELECT DISTINCT category
        FROM projects
        WHERE category IS NOT NULL
        AND category != ''
        ORDER BY category
    """)

    return render_template(
        "projects.html",
        projects=projects,
        categories=categories,
        selected_category=category
    )


# ==========================================
# Project Details Page
# ==========================================

@project_bp.route("/projects/<int:project_id>")
def project_details(project_id):

    project = fetch_one("""
        SELECT *
        FROM projects
        WHERE project_id = %s
    """, (project_id,))

    if not project:
        return "Project not found", 404

    return render_template(
        "project_details.html",
        project=project
    )