from app.ai.openai_client import generate_test_cases
from app.core.services import TestCaseService
from app.ai.parser import parse_ai_response

service = TestCaseService()

result = service.genetate_ai_test_cases("Login feature")

for tc in result:
    print(tc.title)