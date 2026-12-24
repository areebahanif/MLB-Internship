
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app.routers import authentication, users, videos


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create database tables
    Base.metadata.create_all(bind=engine)

    yield

    # Application shutdown
    engine.dispose()


app = FastAPI(
    title="Secure AI Video Processing API",
    description=(
        "YOLO-based video processing with "
        "JWT authentication and role-based access."
    ),
    version="1.0.0",
    lifespan=lifespan
)


# Register API routers
app.include_router(authentication.router)
app.include_router(users.router)
app.include_router(videos.router)


@app.get("/")
def home():

    return {
        "message": "Secure AI Video Processing API is running"
    }


@app.get("/health")
def health_check(db: Session = Depends(get_db)):

    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:

        return {
            "status": "unhealthy",
            "database": "disconnected"
        }
