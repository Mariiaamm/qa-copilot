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
        return f"""
    Requirement:
    {requirement}

    Generated Test Cases:

    1. Valid Login
    Expected: User logs in successfully

    2. Invalid Password
    Expected: Error message displayed

    3. Empty Credentials
    Expected: Validation message displayed
    """
        
