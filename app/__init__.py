from flask import Flask
from app.config import Config
from app.database import get_db_connection


def create_app():

    app = Flask(__name__)

    app.config["SECRET_KEY"] = Config.SECRET_KEY

    try:
        connection = get_db_connection()

        print("✅ MySQL Connected Successfully")

        connection.close()

    except Exception as e:

        print("❌ MySQL Connection Failed")

        print(e)

    @app.route("/")
    def home():
        return "<h1>Welcome to Sid Analytics Portfolio</h1>"

    return app