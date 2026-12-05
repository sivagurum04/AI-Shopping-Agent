
import os
import secrets

from dotenv import load_dotenv
from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

load_dotenv()

security = HTTPBearer(auto_error=False)


def verify_access(
    credentials: HTTPAuthorizationCredentials = Security(security)
):
    expected_key = os.getenv("DEMO_ACCESS_KEY")

    if not expected_key:
        raise HTTPException(
            status_code=503,
            detail="Demo access is not configured."
        )

    if not credentials or not secrets.compare_digest(
        credentials.credentials.encode("utf-8"),
        expected_key.encode("utf-8")
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid demo access key."
        )

    return True
