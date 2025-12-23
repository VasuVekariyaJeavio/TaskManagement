from .utils import *
from backend.routes.auth import (
    get_db,
    authenticate_user,
    create_access_token,
    SECRET_KEY,
    ALGORITHM,
    get_current_user,
    oauth2_bearer
)
from jose import jwt
from datetime import timedelta
import pytest
from fastapi import HTTPException

# Override dependencies
app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[oauth2_bearer] = lambda: "testtoken"


# ==============================
# AUTHENTICATE USER
# ==============================
def test_authenticate_user(test_user):
    db = TestingSessionLocal()
    try:
        authenticated_user = authenticate_user(
            test_user.email,
            "testpassword",
            db
        )
        assert authenticated_user is not False
        assert authenticated_user.email == test_user.email

        wrong_email_user = authenticate_user(
            "wrong@email.com",
            "testpassword",
            db
        )
        assert wrong_email_user is False

        wrong_password_user = authenticate_user(
            test_user.email,
            "wrongpassword",
            db
        )
        assert wrong_password_user is False
    finally:
        db.close()


# ==============================
# CREATE ACCESS TOKEN
# ==============================
def test_create_access_token():
    email = "testuser@example.com"
    user_id = 1
    expires_delta = timedelta(minutes=30)

    token = create_access_token(
        email=email,
        user_id=user_id,
        expires_delta=expires_delta
    )

    decoded_token = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
        options={"verify_signature": False}
    )

    assert decoded_token["sub"] == email
    assert decoded_token["id"] == user_id
    assert "exp" in decoded_token


# ==============================
# GET CURRENT USER – VALID TOKEN
# ==============================
@pytest.mark.asyncio
async def test_get_current_user_valid_token():
    payload = {
        "sub": "testuser@example.com",
        "id": 1
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    user = await get_current_user(token=token)

    assert user == {
        "email": "testuser@example.com",
        "id": 1
    }


# ==============================
# GET CURRENT USER – INVALID TOKEN
# ==============================
@pytest.mark.asyncio
async def test_get_current_user_missing_payload():
    payload = {"foo": "bar"}
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    with pytest.raises(HTTPException) as excinfo:
        await get_current_user(token=token)

    assert excinfo.value.status_code == 401
    assert excinfo.value.detail == "Could not validate user."
