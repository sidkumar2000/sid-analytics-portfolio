# import pymysql
# from app.config import Config


# def get_db_connection():
#     connection = pymysql.connect(
#         host=Config.MYSQL_HOST,
#         port=Config.MYSQL_PORT,
#         user=Config.MYSQL_USER,
#         password=Config.MYSQL_PASSWORD,
#         database=Config.MYSQL_DATABASE,
#         cursorclass=pymysql.cursors.DictCursor,
#         autocommit=True
#     )

#     return connection

import pymysql
from app.config import Config


def get_db_connection():
    """
    Create and return MySQL connection.
    """

    try:

        connection = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE,
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )

        return connection

    except Exception as e:

        print(f"MySQL Connection Error : {e}")

        return None


# ==========================================
# Fetch Multiple Records
# ==========================================

def fetch_all(query, params=None):

    connection = get_db_connection()

    if connection is None:
        return []

    try:

        cursor = connection.cursor()

        cursor.execute(query, params or ())

        result = cursor.fetchall()

        cursor.close()

        return result

    except Exception as e:

        print(f"Fetch All Error : {e}")

        return []

    finally:

        connection.close()


# ==========================================
# Fetch Single Record
# ==========================================

def fetch_one(query, params=None):

    connection = get_db_connection()

    if connection is None:
        return None

    try:

        cursor = connection.cursor()

        cursor.execute(query, params or ())

        result = cursor.fetchone()

        cursor.close()

        return result

    except Exception as e:

        print(f"Fetch One Error : {e}")

        return None

    finally:

        connection.close()


# ==========================================
# Execute INSERT / UPDATE / DELETE
# ==========================================

def execute_query(query, params=None):

    connection = get_db_connection()

    if connection is None:
        return False

    try:

        cursor = connection.cursor()

        cursor.execute(query, params or ())

        cursor.close()

        return True

    except Exception as e:

        print(f"Execute Query Error : {e}")

        return False

    finally:

        connection.close()


# ==========================================
# Execute Multiple Inserts
# ==========================================

def execute_many(query, values):

    connection = get_db_connection()

    if connection is None:
        return False

    try:

        cursor = connection.cursor()

        cursor.executemany(query, values)

        cursor.close()

        return True

    except Exception as e:

        print(f"Execute Many Error : {e}")

        return False

    finally:

        connection.close()
        