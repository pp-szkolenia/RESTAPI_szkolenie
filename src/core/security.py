import asyncio
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from passlib.context import CryptContext

from core.config import JWT_SECRET_KEY, config
from models import TokenData

pwd_context: CryptContext = CryptContext(schemes=["bcrypt"], deprecated="auto")

bearer_scheme: HTTPBearer = HTTPBearer(auto_error=False)

ALGORITHM: str = config["auth"]["algorithm"]
ACCESS_TOKEN_EXPIRE_MINUTES: int = config["auth"]["access_token_expire_minutes"]


async def hash_password(password: str) -> str:
    return await asyncio.to_thread(pwd_context.hash, password)


async def verify_password(raw_password: str, hashed_password: str) -> bool:
    return await asyncio.to_thread(pwd_context.verify, raw_password, hashed_password)


def create_access_token(data: dict) -> str:
    expire: datetime = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode({**data, "exp": expire}, JWT_SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
) -> TokenData:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if credentials is None:
        raise credentials_exception

    try:
        payload: dict = jwt.decode(credentials.credentials, JWT_SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.InvalidTokenError:
        raise credentials_exception

    user_id: int | None = payload.get("user_id")
    if user_id is None:
        raise credentials_exception
    return TokenData(user_id=user_id, is_admin=bool(payload.get("is_admin", False)))


def ensure_admin(actor: TokenData) -> None:
    if not actor.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Only admin can perform this operation"
        )


def ensure_owner_or_admin(actor: TokenData, owner_id: int | None) -> None:
    if not (actor.is_admin or actor.user_id == owner_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You are not authorized to perform this operation",
        )
