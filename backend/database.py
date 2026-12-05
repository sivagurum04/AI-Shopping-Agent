
import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent


def get_db_connection():
    config = {
        "host": os.getenv("DB_HOST"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_NAME")
    }

    if os.getenv("DB_SSL_ENABLED", "false").lower() == "true":
        config.update({
            "ssl_ca": str(
                BASE_DIR / os.getenv("DB_SSL_CA")
            ),
            "ssl_verify_cert": True,
            "ssl_verify_identity": True
        })

    return mysql.connector.connect(**config)


if __name__ == "__main__":
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT DATABASE(), VERSION()")

        database, version = cursor.fetchone()

        print("Database connection successful!")
        print("Database:", database)
        print("Version:", version)

    finally:
        cursor.close()
        connection.close()
