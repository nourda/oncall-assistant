from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
async def root():
	return {"message": "Hello from FastAPI!!!"}

@app.get("/health")
def healthcheck():
	return {"status": "alive"}

@app.get("/raedy")
def ready():
	return {"ready": True}
