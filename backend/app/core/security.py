from datetime import datetime, timedelta, timezone
from typing import Any, Dict
from jose import jwt
from app.core.config import settings

# Structure-only JWT utility. Replace/extend in future auth implementation.
def create_access_token(data: Dict[str, Any], expires_minutes: int | None = None) -> str:
	to_encode = data.copy()
	expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes or settings.access_token_expire_minutes)
	to_encode.update({"exp": expire})
	token = jwt.encode(to_encode, settings.secret_key, algorithm=settings.algorithm)
	return token
