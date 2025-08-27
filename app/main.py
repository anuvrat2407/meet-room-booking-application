from fastapi import FastAPI
from contextlib import asynccontextmanager

from .db import Base, engine
from .routes import bookings as bookings_routes, availability as availability_routes
from .redis import init_redis, close_redis
from .middleware.idempotency import IdempotencyMiddleware

Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    redis_client = init_redis()
    app.state.redis = redis_client
    yield
    close_redis(redis_client)


app = FastAPI(title="Room Booking API", lifespan=lifespan)


@app.get("/")
def root():
    return {"message": "Room Booking API is running 🚀"}


# Routers
app.include_router(bookings_routes.router)
app.include_router(availability_routes.router)

# Middleware
app.add_middleware(IdempotencyMiddleware)
