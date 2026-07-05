import pytest
from app.ai.parser import parse_ai_response

def test_parser_valid_json():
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
    assert result[0].expected_result == "Success"

def test_parser_invalid_json():
        with pytest.raises(Exception):
              parse_ai_response("broken json")