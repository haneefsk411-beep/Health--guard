from fastapi import FastAPI
from .api.v1 import router as v1_router

app = FastAPI(title="Health Guard API")

app.include_router(v1_router, prefix="/api/v1")

@app.get("/", tags=["root"])
def read_root():
    return {"message": "Health Guard API running"}
