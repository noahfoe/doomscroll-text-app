from app.api.routes import auth, posts, users
from fastapi import FastAPI

app = FastAPI(title="Doomscroll Text API")

app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(users.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

