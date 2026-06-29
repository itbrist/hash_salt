import hashlib


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def hash_password_with_salt(password: str, salt: bytes) -> str:
    return hashlib.sha256(salt + password.encode()).hexdigest()
