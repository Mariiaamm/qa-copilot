import json
from abc import ABC, abstractmethod
from app.core.logger import get_logger


logger = get_logger(__name__)

class AIClient(ABC):
    @abstractmethod
    def generate(
        self, 
        prompt: str
    ) -> str:
        pass

class MockAIClient(AIClient):

    def generate(self, prompt: str) -> str:

        logger.debug("=== AI CLIENT CALLED ===")
        logger.debug(f"Prompt received:\n{prompt}")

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
        response = json.dumps(result)
        logger.debug(f"Response generated: {response}")
        return response
    

class OpenAIClient(AIClient):
    def generate(self, prompt:str) -> str:
        pass
        
