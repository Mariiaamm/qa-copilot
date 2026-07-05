import json
from app.core.exceptions import ParsingError
from app.validation.schemas import AITestCase
from app.core.logger import get_logger

logger = get_logger(__name__)

def parse_ai_response(response: str) -> list[AITestCase]:
    print("PARSER ENTERED")
    logger.info("Parsing AI response")
    try:
        raw_items = json.loads(response)
    except json.JSONDecodeError as e:
        raise ParsingError(f"Invalid JSON from AI: {e}")
    
    logger.debug(f"Raw response length: {len(response)}")
    
    result = []

    for item in raw_items:
        try:
            validated = AITestCase(**item)
            result.append(validated)                
        except Exception as e:
            raise ParsingError(f"Invalid structure in AI reaponse: {e}")
        
    logger.debug(f"Parsed items count: {len(raw_items)}")
        
    return result