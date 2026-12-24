from fastapi import FastAPI
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "On-Call Assistant API"

settings = Settings()
app = FastAPI()


@app.get("/")
async def root():
    return {
        "message": "Hello from FastAPI!!!",
        "app_name": settings.app_name
    }

@app.get("/health")
def healthcheck():
    return {"status": "alive"}

@app.get("/ready")
def ready():
    return {"ready": True}
