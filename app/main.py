from fastapi import FastAPI
from app.routers.extraction_router import router as extraction_router

app = FastAPI(title="Marksheet Extraction API")

app.include_router(extraction_router)

@app.get("/")
def root():
    return {"message": "Marksheet Extraction API running"}


