import json
from app.ai.models import AITestCase

def parse_ai_response(response: str) -> list[AITestCase]:
    raw_items = json.loads(response)

    return [
        AITestCase(**item)
        for item in raw_items

    ]