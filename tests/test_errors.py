import pytest
from app.ai.parser import parse_ai_response
from app.core.exceptions import ParsingError

def test_invalid_json():
    bad_response = "This is not JSON"

    with pytest.raises(ParsingError):
        parse_ai_response(bad_response)