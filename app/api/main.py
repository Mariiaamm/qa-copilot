from fastapi import FastAPI
from app.core.services import TCService
from app.core.models import Requirement
from app.core.exceptions import EmptyRequirementError

app = FastAPI()
service = TCService()


@app.get("/")
def generate(req: Requirement):
    try:
        return service.generate_from_requirement(req)
    except EmptyRequirementError as e:
        return {
            "error": str(e),
            "code": "EMPTY REQUIREMENT"
        }

