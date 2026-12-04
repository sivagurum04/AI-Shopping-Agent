import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


# Test database connection
if __name__ == "__main__":

    connection = None
    cursor = None

    try:

        connection = get_db_connection()

        if connection.is_connected():

            print("MySQL connected successfully!")

            cursor = connection.cursor()

            cursor.execute("SELECT DATABASE()")

            print("Database:", cursor.fetchone()[0])

            cursor.execute("SHOW TABLES")

            print("\nAvailable tables:")

            for table in cursor.fetchall():
                print("-", table[0])

    except mysql.connector.Error as error:

        print("Database connection failed:", error)

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

            print("\nConnection closed.")
