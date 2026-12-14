from fastapi import FastAPI

from app.routes.chat import router

app = FastAPI(
    title="AccessGuide AI"
)

app.include_router(router)

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }