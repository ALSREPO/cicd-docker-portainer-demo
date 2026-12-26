import os
from fastapi import FastAPI

app = FastAPI(title="CI/CD Demo API")

APP_ENV = os.getenv("APP_ENV", "local")
APP_VERSION = os.getenv("APP_VERSION", "0.1.1-test")


@app.get("/")
def read_root():
    return {
        "status": "ok",
        "environment": APP_ENV,
        "version": APP_VERSION,
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/test")
def test_check():
    return {"status": "test_ok"}