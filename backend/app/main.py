from fastapi import FastAPI
from .api import router

app = FastAPI(title="ATS System API")
app.include_router(router)

@app.get("/")
async def root():
    return {"status": "ok", "service": "ats-backend"}
