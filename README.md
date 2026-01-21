# Marksheet Extraction API (AI + OCR + Gemini)

This API extracts fields from student marksheets (PDF/Image) and returns a structured JSON with confidence scores.

## Features
- Supports JPG, PNG, PDF
- OCR via Tesseract
- Gemini-based normalization
- JSON output with confidence score
- Error handling
- Modular architecture
- Environment variable based config

## Tech Stack
- Python
- FastAPI
- Tesseract OCR
- Gemini LLM

## How to Run
1. Install requirements:
   pip install -r requirements.txt

2. Start server:
   uvicorn app.main:app --reload

## Endpoint
POST /extract

Upload file: JPG/PNG/PDF (max 10MB)

## Output
Returns JSON with extracted fields + confidence scores.

## Bonus Features Implemented

### 1. API Authentication
The API uses header-based API Key protection.
Header:
  x-api-key: <your_key>

### 2. Batch Processing
The endpoint `/extract/batch` supports multiple PDFs/Images and returns an array of results.

### 3. Confidence Calibration
Confidence scores are derived based on:
- OCR clarity
- LLM certainty
- Field completeness

Confidence scale: 0 to 1
Calibration rule:
final_confidence = (ocr_confidence * 0.6) + (llm_confidence * 0.4)

