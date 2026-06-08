# backend/main.py
# Entry point for the Red Team Report Generator
# Tech stack: FastAPI (async, modern, auto-docs) + SQLite (simple, portable)

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Red Team Report Generator",
    description="A platform for offensive security professionals to document, "
                "manage, and report red team engagements.",
    version="0.1.0"
)

# CORS — later you'll lock this to your frontend origin only
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten in production
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "Red Team Report Generator API",
        "status": "operational",
        "warning": "For authorized engagements only."
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}