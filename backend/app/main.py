from app.api.routes import posts
from fastapi import FastAPI

app = FastAPI(title="Doomscroll Text API")

app.include_router(posts.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
