from fastapi import FastAPI
from app.presentation.api.v1.routers import router as api_v1
from app.infrastructure.db.mongo import connect, close, get_db

app = FastAPI(title="AI Agents")

@app.on_event("startup")
async def startup_event():
    await connect()
    await get_db().agents.create_index(
        [("agent_name", 1), ("company_name", 1)],
        unique=True,
        name="uniq_company_name"
    )

@app.on_event("shutdown")
async def shutdown_event():
    await close()

app.include_router(api_v1, prefix="/v1")

@app.get("/", tags=["Health"])
async def health():
    return {"status": "ok"}
