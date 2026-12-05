
from database import get_db_connection


def setup_database():
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            CREATE DATABASE IF NOT EXISTS shopagent_db
            CHARACTER SET utf8mb4
        """)

        cursor.execute("USE shopagent_db")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chats (
                id CHAR(36) PRIMARY KEY,
                title VARCHAR(255) NOT NULL DEFAULT 'New Chat',
                preferences JSON,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id BIGINT AUTO_INCREMENT PRIMARY KEY,
                chat_id CHAR(36) NOT NULL,
                role ENUM('user', 'assistant') NOT NULL,
                content TEXT NOT NULL,
                products JSON,
                comparisons JSON,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (chat_id)
                    REFERENCES chats(id)
                    ON DELETE CASCADE
            )
        """)

        connection.commit()

        cursor.execute("SHOW TABLES")

        print("Cloud database created successfully!")
        print("Available tables:")

        for table in cursor.fetchall():
            print(table[0])

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    setup_database()
