import os
from datetime import datetime, timedelta
from typing import Optional, Dict

import jwt
from passlib.context import CryptContext

# Password hashing context using passlib. Using `pbkdf2_sha256` here
# because it's portable and doesn't require native bcrypt bindings,
# which keeps the project simple for a learning environment.
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

# Secret key from environment or fallback development key
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-me")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(data: Dict[str, str], expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    now = datetime.utcnow()
    if expires_delta:
        expire = now + expires_delta
    else:
        expire = now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    # claims: sub (user id), role, exp, iat
    to_encode.update({"exp": expire, "iat": now})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> Dict:
    # raises jwt exceptions on failure; caller should handle them
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
