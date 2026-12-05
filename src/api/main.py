"""FastAPI application entry point."""
from fastapi import FastAPI

app = FastAPI(title="MatchLens API")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
