from pydantic import BaseModel, Field
from typing import List, Optional

class FieldConfidence(BaseModel):
    value: Optional[str] = None
    confidence: float = Field(..., ge=0, le=1)

class SubjectMarks(BaseModel):
    subject: FieldConfidence
    max_marks: FieldConfidence
    obtained_marks: FieldConfidence
    grade: Optional[FieldConfidence] = None

class CandidateDetails(BaseModel):
    name: FieldConfidence
    father_name: FieldConfidence
    mother_name: FieldConfidence
    roll_no: FieldConfidence
    registration_no: FieldConfidence
    dob: FieldConfidence
    exam_year: FieldConfidence
    board_university: FieldConfidence
    institution: FieldConfidence

class MarksheetData(BaseModel):
    candidate_details: CandidateDetails
    subjects: List[SubjectMarks]
    overall_result: FieldConfidence
    issue_date: Optional[FieldConfidence]
    issue_place: Optional[FieldConfidence]

