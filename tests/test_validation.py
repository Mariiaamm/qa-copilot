import pytest
from app.ai.parser import parse_ai_response
from app.core.exceptions import ParsingError

def test_valid_response():
    response = """
        [
            {
                "title": "Valid Login",
                "expected_result": "Success"
            }
        ]
        """
    
    result = parse_ai_response(response)
    assert len(result) == 1
    assert result[0].title == "Valid Login"

def test_invalid_json_content():
    response = "This Is Not JSON file"

    with pytest.raises(ParsingError):
        parse_ai_response(response)


def test_invalid_schema():
    response = """[
            {
                "title": 123,
                "expected_result": True
            }
        ]"""

    with pytest.raises(ParsingError):
        parse_ai_response(response)

def test_missing_expected_result():
    response = """
    [
        {
                "title": "Valid Login"
        }
    ]
    """

    with pytest.raises(Exception):
        parse_ai_response(response)

    
