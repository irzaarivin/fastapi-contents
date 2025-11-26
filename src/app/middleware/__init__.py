from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from src.infrastructure.config.config import settings
import jwt

async def auth_middleware(request: Request, call_next):
    token = request.headers.get("Authorization")
    if not token:
        return JSONResponse(status_code=401, content={"error": "Unauthorized"})
    try:
        jwt.decode(token.replace("Bearer ", ""), settings.SECRET_KEY, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    return await call_next(request)


async def middlewares():
    return {
        "auth": auth_middleware,
    }
