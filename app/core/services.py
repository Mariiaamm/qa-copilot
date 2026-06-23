from app.core.models import Requirement, TestCase

class TestCaseService():
    """
    Core service for generating test cases
    (AI will be added later)
    """
    def generate_from_requirement(self, req: Requirement) -> list[TestCase]:
        #mock logic
        return [
            TestCase(
                title=f"Test {req.title}",
                steps=[
                    "Open App",
                    "Access Feature",
                    "Execute Action"
                ],
                expected_result="System behaves as expected"
            )
        ]
