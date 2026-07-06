from fastapi import APIRouter, HTTPException, Depends
from app.core.services import TCService
from app.core.models import Requirement
from app.validation.schemas import AITestCase
from app.core.exceptions import EmptyRequirementError
from app.api.dependencies import get_tc_service

router = APIRouter()
service = TCService()

@router.post("/generate-test-cases", response_model=list[AITestCase])
def generate(req: Requirement, service: TCService = Depends(get_tc_service)):
    return service.generate_from_requirement(req)