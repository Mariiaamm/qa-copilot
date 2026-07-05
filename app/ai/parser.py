import json
from app.core.exceptions import ParsingError
from app.validation.schemas import AITestCase

def parse_ai_response(response: str) -> list[AITestCase]:
    try:
        raw_items = json.loads(response)
    except json.JSONDecodeError as e:
        raise ParsingError(f"Invalid JSON from AI: {e}")
    
    result = []

    for item in raw_items:
        try:
            validated = AITestCase(**item)
            result.append(validated)                
        except Exception as e:
            raise ParsingError(f"Invalid structure in AI reaponse: {e}")
        
    return result