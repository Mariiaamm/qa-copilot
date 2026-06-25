from app.ai.openai_client import generate_test_cases
from app.core.services import TestCaseService

service = TestCaseService()

result = service.genetate_ai_test_cases("User should be able to login")


""" result = generate_test_cases("User should be able to login")
"""
print(result)