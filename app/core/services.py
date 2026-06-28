from app.core.models import Requirement, TestCase
from app.core.logger import get_logger
from app.core.exceptions import EmptyRequirementError
from app.ai.factory import get_ai_client
from app.ai.parser import parse_ai_response
from app.ai.prompts import PromptBuilder

logger = get_logger(__name__)

class TestCaseService:
    """
    Core service for generating test cases
    (AI will be added later)
    """
    def __init__(self):
        self.ai_client = get_ai_client()

    def genetate_ai_test_cases(self, requirement:str) -> str:
        
        prompt = PromptBuilder.build_test_case_prompt(
        requirement
        )

        response = self.ai_client.generate_test_cases(
            prompt
        )

        return parse_ai_response(response)
    
    def generate_from_requirement(self, req: Requirement) -> list[TestCase]:
        #mock logic
        logger.info(f"Generating test cases for: {req.title}")
        if not req.title:
            logger.error("Empty requirement title received")
            raise EmptyRequirementError("Requirement title is empty")
        
        result = [
            TestCase(
                title=f"Valid flow for {req.title}",
                steps=["Open App", "Execute Action"],
                expected_result="System works"
            )
        ]

        logger.info(f"Generated {len(result)} test cases")

        return result