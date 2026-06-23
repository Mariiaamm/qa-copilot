from app.core.models import Requirement, TestCase
from app.core.logger import get_logger
from app.core.exceptions import EmptyRequirementError

logger = get_logger(__name__)

class TestCaseService:
    """
    Core service for generating test cases
    (AI will be added later)
    """
    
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