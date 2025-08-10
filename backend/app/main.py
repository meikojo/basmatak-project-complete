from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

from .database import engine, Base
from .routers import auth, quizzes, admin, life_planner

load_dotenv()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Basmatak API",
    description="AI-Powered Personal Growth Platform",
    version="1.0.0"
)

# Disable CORS. Do not remove this for full-stack development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.include_router(auth.router)
app.include_router(quizzes.router)
app.include_router(admin.router)
app.include_router(life_planner.router)

@app.get("/healthz")
async def healthz():
    return {"status": "ok"}

@app.get("/")
async def root():
    return {
        "message": "Welcome to Basmatak API",
        "version": "1.0.0",
        "docs": "/docs"
    }
