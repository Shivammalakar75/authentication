# app/main.py
from fastapi import FastAPI
from routes import auth

app = FastAPI(title="Production Auth API")

app.include_router(auth.router)
