from app.ai.openai_client import generate_test_cases
from app.core.services import TCService
from app.ai.parser import parse_ai_response

service = TCService()

def print_test_cases(test_cases):
    print("\n=== GENERATED TEST CASES ===\n")

    for i, tc in enumerate(test_cases, 1):
        print(f"{i}. {tc.title}")
        print(f"   Expected: {tc.expected_result}\n")
        
result = service.generate_ai_test_cases("Login feature")
print_test_cases(result)