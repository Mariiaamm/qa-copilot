from fastapi import FastAPI, HTTPException
from app.core.services import TCService
from app.core.models import Requirement
from app.core.exceptions import EmptyRequirementError
from app.validation.schemas import AITestCase

app = FastAPI()
service = TCService()

@app.post("/generate-test-cases", response_model=list[AITestCase])
def generate(req: Requirement):
    try:
        return service.generate_from_requirement(req)
    except EmptyRequirementError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

