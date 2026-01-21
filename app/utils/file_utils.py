import os
from fastapi import HTTPException

def validate_file(file):
    size_mb = file.size / (1024 * 1024)
    if size_mb > 200:
        raise HTTPException(status_code=400, detail="File too large. Max 200 MB allowed.")

    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in [".pdf", ".png", ".jpg", ".jpeg"]:
        raise HTTPException(status_code=400, detail="Invalid file format.")


