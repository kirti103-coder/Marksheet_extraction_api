from google.genai import Client
from app.core.config import settings

class GeminiService:
    @staticmethod
    def normalize_data(raw_text: str):
        client = Client(api_key=settings.GEMINI_API_KEY)

        prompt = f"""
Extract structured marksheet data from the following text and return STRICT JSON.

Confidence Scoring Rules:
- confidence between 0 and 1
- final_confidence = (ocr_confidence * 0.6) + (llm_confidence * 0.4)

Required JSON format:
{{
 "candidate_details": {{}},
 "subjects": [],
 "overall_result": {{}},
 "issue_date": {{}},
 "issue_place": {{}}
}}

Only output valid JSON. No explanation.
Text:
{raw_text}
"""

        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt
        )
        return response.text



