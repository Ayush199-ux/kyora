import app.config.environment

from fastapi import FastAPI

from app.routes.chat import router as chat_router

app = FastAPI(
    title="Kyora AI",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Kyora AI"
    }


app.include_router(chat_router)