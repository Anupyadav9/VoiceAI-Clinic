from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="QuensultingAI Dental Clinic API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to QuensultingAI Dental Clinic API"
    }


@app.get("/health")
def health():
    return {
        "status": "Server is running"
    }


app.include_router(router)