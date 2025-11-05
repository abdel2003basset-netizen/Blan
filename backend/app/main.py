from fastapi import FastAPI
from app.api.v1.routers.artisans import router as artisans_router

app = FastAPI(title="Blan API")

@app.get("/api/health")
def health() -> dict:
	return {"status": "ok"}

# Include v1 routers
app.include_router(artisans_router, prefix="/api")
