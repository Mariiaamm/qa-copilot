import json
from app.ai.models import AITestCase

def parse_ai_response(response: str) -> list[AITestCase]:
    raw_items = json.loads(response)

    return [
        AITestCase(
            title=item["title"],
            expected_result=item["expected_result"]
        )
        for item in raw_items

    ]