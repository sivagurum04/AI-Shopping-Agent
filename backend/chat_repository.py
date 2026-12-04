
import json
from database import get_db_connection


# Create a new chat
def create_chat(chat_id, title="New Chat"):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO chats (id, title)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE id = id
            """,
            (str(chat_id), title)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve all chats
def get_chats():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT * FROM chats
            ORDER BY updated_at DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# Save a message
def save_message(
    chat_id,
    role,
    content,
    products=None,
    comparisons=None
):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO messages
            (chat_id, role, content, products, comparisons)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                str(chat_id),
                role,
                content,
                json.dumps(products or []),
                json.dumps(comparisons or [])
            )
        )

        cursor.execute(
            """
            UPDATE chats
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve messages from a chat
def get_messages(chat_id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT * FROM messages
            WHERE chat_id = %s
            ORDER BY id ASC
            """,
            (str(chat_id),)
        )

        messages = cursor.fetchall()

        for message in messages:

            for field in ["products", "comparisons"]:

                value = message[field]

                message[field] = (
                    json.loads(value)
                    if isinstance(value, str)
                    else value or []
                )

        return messages

    finally:
        cursor.close()
        connection.close()


# Rename a chat
def rename_chat(chat_id, title):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            UPDATE chats
            SET title = %s
            WHERE id = %s
            """,
            (title, str(chat_id))
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Delete a chat
def delete_chat(chat_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM chats
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()

import json
from database import get_db_connection


# Create a new chat
def create_chat(chat_id, title="New Chat"):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO chats (id, title)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE id = id
            """,
            (str(chat_id), title)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve all chats
def get_chats():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT * FROM chats
            ORDER BY updated_at DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# Save a message
def save_message(
    chat_id,
    role,
    content,
    products=None,
    comparisons=None
):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO messages
            (chat_id, role, content, products, comparisons)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                str(chat_id),
                role,
                content,
                json.dumps(products or []),
                json.dumps(comparisons or [])
            )
        )

        cursor.execute(
            """
            UPDATE chats
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve messages from a chat
def get_messages(chat_id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT * FROM messages
            WHERE chat_id = %s
            ORDER BY id ASC
            """,
            (str(chat_id),)
        )

        messages = cursor.fetchall()

        for message in messages:

            for field in ["products", "comparisons"]:

                value = message[field]

                message[field] = (
                    json.loads(value)
                    if isinstance(value, str)
                    else value or []
                )

        return messages

    finally:
        cursor.close()
        connection.close()


# Rename a chat
def rename_chat(chat_id, title):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            UPDATE chats
            SET title = %s
            WHERE id = %s
            """,
            (title, str(chat_id))
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Delete a chat
def delete_chat(chat_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM chats
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()

import json
from database import get_db_connection


# Create a new chat
def create_chat(chat_id, title="New Chat"):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO chats (id, title)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE id = id
            """,
            (str(chat_id), title)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve all chats
def get_chats():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT * FROM chats
            ORDER BY updated_at DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# Save a message
def save_message(
    chat_id,
    role,
    content,
    products=None,
    comparisons=None
):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO messages
            (chat_id, role, content, products, comparisons)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                str(chat_id),
                role,
                content,
                json.dumps(products or []),
                json.dumps(comparisons or [])
            )
        )

        cursor.execute(
            """
            UPDATE chats
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve messages from a chat
def get_messages(chat_id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT * FROM messages
            WHERE chat_id = %s
            ORDER BY id ASC
            """,
            (str(chat_id),)
        )

        messages = cursor.fetchall()

        for message in messages:

            for field in ["products", "comparisons"]:

                value = message[field]

                message[field] = (
                    json.loads(value)
                    if isinstance(value, str)
                    else value or []
                )

        return messages

    finally:
        cursor.close()
        connection.close()


# Rename a chat
def rename_chat(chat_id, title):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            UPDATE chats
            SET title = %s
            WHERE id = %s
            """,
            (title, str(chat_id))
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Delete a chat
def delete_chat(chat_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM chats
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()

import json
from database import get_db_connection


# Create a new chat
def create_chat(chat_id, title="New Chat"):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO chats (id, title)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE id = id
            """,
            (str(chat_id), title)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve all chats
def get_chats():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT * FROM chats
            ORDER BY updated_at DESC
            """
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# Save a message
def save_message(
    chat_id,
    role,
    content,
    products=None,
    comparisons=None
):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO messages
            (chat_id, role, content, products, comparisons)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                str(chat_id),
                role,
                content,
                json.dumps(products or []),
                json.dumps(comparisons or [])
            )
        )

        cursor.execute(
            """
            UPDATE chats
            SET updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve messages from a chat
def get_messages(chat_id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT * FROM messages
            WHERE chat_id = %s
            ORDER BY id ASC
            """,
            (str(chat_id),)
        )

        messages = cursor.fetchall()

        for message in messages:

            for field in ["products", "comparisons"]:

                value = message[field]

                message[field] = (
                    json.loads(value)
                    if isinstance(value, str)
                    else value or []
                )

        return messages

    finally:
        cursor.close()
        connection.close()


# Rename a chat
def rename_chat(chat_id, title):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            UPDATE chats
            SET title = %s
            WHERE id = %s
            """,
            (title, str(chat_id))
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Delete a chat
def delete_chat(chat_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM chats
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()

# Save shopping preferences
def save_preferences(chat_id, preferences):

    connection = get_db_connection()
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            UPDATE chats
            SET preferences = %s
            WHERE id = %s
            """,
            (
                preferences.model_dump_json(),
                str(chat_id)
            )
        )

        connection.commit()

    finally:
        cursor.close()
        connection.close()


# Retrieve shopping preferences
def get_preferences(chat_id):

    from schemas import ShoppingPreferences

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        cursor.execute(
            """
            SELECT preferences
            FROM chats
            WHERE id = %s
            """,
            (str(chat_id),)
        )

        result = cursor.fetchone()

        if not result or not result["preferences"]:
            return None

        preferences = result["preferences"]

        if isinstance(preferences, str):
            preferences = json.loads(preferences)

        return ShoppingPreferences.model_validate(
            preferences
        )

    finally:
        cursor.close()
        connection.close()

