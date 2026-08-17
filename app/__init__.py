from flask import Flask

from app.config import Config
from app.database import get_db_connection

from app.routes.home import home_bp
from app.routes.about import about_bp
from app.routes.experience import experience_bp
from app.routes.skills import skills_bp
from app.routes.project import project_bp
from app.routes.certificate import certificate_bp
from app.routes.coding_profile import coding_profile_bp
from app.routes.contact import contact_bp
from flask_login import LoginManager
from app.routes.admin import admin_bp


def create_app():

    app = Flask(
        __name__,static_folder="static", 
        static_url_path="/static", 
        template_folder="templates"
        )
    login_manager = LoginManager()

    login_manager.login_view = "admin.login"

    login_manager.init_app(app)
    
    @login_manager.user_loader
    def load_user(user_id):
        from app.database import fetch_one
        admin = fetch_one(
          """
          SELECT admin_id, username, password_hash
          FROM admin_users
          WHERE admin_id = %s
          """,
          (user_id,)
        )
        
        if admin:
            from app.routes.admin import AdminUser
            
            return AdminUser(
                admin["admin_id"],
                admin["username"],
                admin["password_hash"]
            )  
            
        return None    
    

    app.config["SECRET_KEY"] = Config.SECRET_KEY

    # Test MySQL connection
    try:
        connection = get_db_connection()

        if connection:
            print("✅ MySQL Connected Successfully")
            connection.close()

    except Exception as e:
        print("❌ MySQL Connection Failed")
        print(e)

    # Register Blueprints
    app.register_blueprint(home_bp)
    app.register_blueprint(about_bp)
    app.register_blueprint(experience_bp)
    app.register_blueprint(skills_bp)
    app.register_blueprint(project_bp)
    app.register_blueprint(certificate_bp)
    app.register_blueprint(coding_profile_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(admin_bp)

    return app