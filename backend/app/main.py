from fastapi import FastAPI

app = FastAPI(title="Doomscroll Text API")

@app.get("/health")
def health_check():
    return {"status": "ok"}