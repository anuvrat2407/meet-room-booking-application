from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.exceptions import HTTPException

class IdempotencyMiddleware(BaseHTTPMiddleware):
    def __init__(self, app):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):
        redis_client = request.app.state.redis  # ✅ get Redis from app.state
        idempotency_key = request.headers.get("Idempotency-Key")
        
        if idempotency_key:
            if redis_client.exists(idempotency_key):
                raise HTTPException(status_code=409, detail="Duplicate request")
            else:
                response = await call_next(request)
                # Store the response in Redis with an expiration time
                redis_client.set(idempotency_key, response.body, ex=60)  # Expires in 60 seconds
                return response
        else:
            return await call_next(request)
