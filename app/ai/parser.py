import json
from app.core.exceptions import ParsingError
from app.ai.models import AITestCase

def parse_ai_response(response: str) -> list[AITestCase]:
    try:
        raw_items = json.loads(response)
    except json.JSONDecodeError as e:
        raise ParsingError(f"Invalid JSON from AI: {e}")

    try:
        return [
            AITestCase(**item)
            for item in raw_items

        ]
    except Exception as e:
        raise ParsingError(f"Invalid structure in AI reaponse: {e}")