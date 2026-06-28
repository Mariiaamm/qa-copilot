import json
from abc import ABC, abstractmethod


class AIClient(ABC):
    @abstractmethod
    def generate_test_cases(
        self, 
        requirement: str
    ) -> str:
        pass

class MockAIClient(AIClient):

    def generate_test_cases(self, requirement: str) -> str:

        result = [
        {
            "title": "Valid Login",
            "expected_result": "User logs in successfully"
        },
        {
            "title": "Invalid Password",
            "expected_result": "Error message displayed"
        },
        {
            "title": "Empty Credentials",
            "expected_result": "Validation message displayed"
        }
    ]

        return json.dumps(result)
        
