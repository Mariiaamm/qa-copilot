from fastapi import APIRouter, HTTPException
from app.core.services import TCService
from app.core.models import Requirement
from app.validation.schemas import AITestCase
from app.core.exceptions import EmptyRequirementError

router = APIRouter()
service = TCService()

@router.post("/generate-test-cases", response_model=list[AITestCase])
def generate(req: Requirement):
    try:
        return service.generate_from_requirement(req)
    except EmptyRequirementError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )