from fastapi import FastAPI

app = FastAPI(
    title="Sync Service",
    description="Service to sync internal Support Desk data with HubSpot CRM",
    version="0.1.0",
)


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok"}
