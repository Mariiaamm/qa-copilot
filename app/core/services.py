from app.core.models import Requirement, TestCase

class TestCaseService:
    """
    Core service for generating test cases
    (AI will be added later)
    """
    
    def generate_from_requirement(self, req: Requirement) -> list[TestCase]:
        #mock logic
        if not req.title:
            raise ValueError("Requirement title is empty")
        
        base_tests = [
            TestCase(
                title=f"Test {req.title}",
                steps=[
                    "Open App",
                    "Access Feature",
                    "Execute Action"
                ],
                expected_result="System behaves as expected"
            ),
            TestCase(
                title="Invalid Password",
                steps=[
                    "Open login page",
                    "Enter wrong password",
                    "Click Login"
                ],
                expected_result="Error message displayed"
            ),
            TestCase(
                title="Empty Credentials",
                steps=[
                    "Open login page",
                    "Leave fields empty",
                    "Click Login"
                ],
                expected_result="Validation message displayed"
            )
        ]
        return base_tests