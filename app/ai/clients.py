import json
from abc import ABC, abstractmethod
from app.core.logger import logging


class AIClient(ABC):
    @abstractmethod
    def generate_test_cases(
        self, 
        requirement: str
    ) -> str:
        logging.info("Sending prompt to AI")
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
        
