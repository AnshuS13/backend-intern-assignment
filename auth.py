import hashlib
from jose import jwt

SECRET_KEY = "mysecretkey"

ALGORITHM = "HS256"


def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


def verify_password(
        plain_password,
        hashed_password):

    return (
        hashlib.sha256(
            plain_password.encode()
        ).hexdigest()
        == hashed_password
    )


def create_access_token(data):

    return jwt.encode(
        data,
        SECRET_KEY,
        algorithm=ALGORITHM
    )