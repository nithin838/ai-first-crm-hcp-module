from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI-First CRM Backend",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "AI-First CRM Backend Running 🚀"
    }