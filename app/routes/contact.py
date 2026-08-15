from flask import Blueprint, render_template, request, redirect, url_for, flash

from app.database import get_db_connection


contact_bp = Blueprint(
    "contact",
    __name__
)


@contact_bp.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        subject = request.form.get("subject", "").strip()
        message = request.form.get("message", "").strip()

        # ==========================================
        # Validation
        # ==========================================

        errors = []

        if not name:
            errors.append("Name is required.")

        elif len(name) < 2:
            errors.append("Name must contain at least 2 characters.")

        if not email:
            errors.append("Email is required.")

        elif "@" not in email or "." not in email:
            errors.append("Please enter a valid email address.")

        if not subject:
            errors.append("Subject is required.")

        elif len(subject) < 3:
            errors.append("Subject must contain at least 3 characters.")

        if not message:
            errors.append("Message is required.")

        elif len(message) < 10:
            errors.append(
                "Message must contain at least 10 characters."
            )

        # ==========================================
        # Show validation errors
        # ==========================================

        if errors:

            for error in errors:
                flash(error, "danger")

            return render_template("contact.html")

        # ==========================================
        # Insert into MySQL
        # ==========================================

        connection = None
        cursor = None

        try:

            connection = get_db_connection()

            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT INTO contact_messages
                (name, email, subject, message)
                VALUES (%s, %s, %s, %s)
                """,
                (
                    name,
                    email,
                    subject,
                    message
                )
            )

            connection.commit()

            flash(
                "Your message has been sent successfully!",
                "success"
            )

            return redirect(url_for("contact.contact"))

        except Exception as e:

            if connection:
                connection.rollback()

            print("Contact form error:", e)

            flash(
                "Something went wrong. Please try again.",
                "danger"
            )

        finally:

            if cursor:
                cursor.close()

            if connection:
                connection.close()

    return render_template("contact.html")
