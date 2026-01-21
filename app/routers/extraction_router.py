from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from PIL import Image
import io
from typing import List

from app.utils.file_utils import validate_file
from app.utils.pdf_utils import pdf_to_images
from app.services.ocr_service import OCRService
from app.services.llm_service import GeminiService
from app.services.parser_service import ParserService
from app.utils.auth import verify_api_key

router = APIRouter(
    prefix="/extract",
    tags=["Marksheet Extraction"],
    dependencies=[Depends(verify_api_key)]
)

@router.post("/", summary="Extract marksheet from a single file")
async def extract_marksheet(file: UploadFile = File(...)):
    validate_file(file)
    content = await file.read()

    if file.filename.lower().endswith(".pdf"):
        try:
            images = pdf_to_images(content)
            raw_text = ""
            for img in images:
                raw_text += OCRService.extract_text_from_image(img) + "\n"
        except:
            raise HTTPException(status_code=400, detail="Invalid PDF file")
    else:
        try:
            img = Image.open(io.BytesIO(content))
            img.verify()
            img = Image.open(io.BytesIO(content))
            img.load()
            raw_text = OCRService.extract_text_from_image(img)
        except:
            raise HTTPException(status_code=400, detail="Invalid image file")

    llm_output = GeminiService.normalize_data(raw_text)
    parsed = ParserService.parse_llm_output(llm_output)
    return parsed


@router.post("/batch", summary="Extract marksheets from multiple files")
async def extract_batch(files: List[UploadFile] = File(...)):
    results = []

    for file in files:
        validate_file(file)
        content = await file.read()
        file.file.seek(0)

        if file.filename.lower().endswith(".pdf"):
            try:
                images = pdf_to_images(content)
                raw_text = ""
                for img in images:
                    raw_text += OCRService.extract_text_from_image(img) + "\n"
            except:
                raise HTTPException(status_code=400, detail=f"Invalid PDF: {file.filename}")
        else:
            try:
                img = Image.open(io.BytesIO(content))
                img.verify()
                img = Image.open(io.BytesIO(content))
                img.load()
                raw_text = OCRService.extract_text_from_image(img)
            except:
                raise HTTPException(status_code=400, detail=f"Invalid Image: {file.filename}")

        llm_output = GeminiService.normalize_data(raw_text)
        parsed_json = ParserService.parse_llm_output(llm_output)
        
        results.append({
            "filename": file.filename,
            "data": parsed_json
        })

    return {"results": results}





