
import os
from datetime import datetime, timezone

from fastapi import HTTPException
from dotenv import load_dotenv
from database import get_db_connection

load_dotenv()


def check_usage_limit():

    daily_limit = int(os.getenv("DAILY_SEARCH_LIMIT", "10"))
    monthly_limit = int(os.getenv("MONTHLY_SEARCH_LIMIT", "100"))

    today = datetime.now(timezone.utc).date()
    month_start = today.replace(day=1)

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        connection.start_transaction()

        # Ensure today's usage record exists
        cursor.execute("""
            INSERT INTO api_usage (usage_date, request_count)
            VALUES (%s, 0)
            ON DUPLICATE KEY UPDATE usage_date = usage_date
        """, (today,))

        # Lock today's usage record
        cursor.execute("""
            SELECT request_count
            FROM api_usage
            WHERE usage_date = %s
            FOR UPDATE
        """, (today,))

        daily_count = cursor.fetchone()[0]

        if daily_count >= daily_limit:
            raise HTTPException(
                status_code=429,
                detail="Daily demo usage limit reached."
            )

        cursor.execute("""
            SELECT COALESCE(SUM(request_count), 0)
            FROM api_usage
            WHERE usage_date >= %s
            AND usage_date <= %s
        """, (month_start, today))

        monthly_count = cursor.fetchone()[0]

        if monthly_count >= monthly_limit:
            raise HTTPException(
                status_code=429,
                detail="Monthly demo usage limit reached."
            )

        cursor.execute("""
            UPDATE api_usage
            SET request_count = request_count + 1
            WHERE usage_date = %s
        """, (today,))

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()
