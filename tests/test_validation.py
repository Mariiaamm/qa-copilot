import pytest
from app.ai.parser import parse_ai_response

def test_parse_valid_response():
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

def test_wrong_type_responce():
    response = """[
        {
            "title": 123,
            "expected_result": True
        }
    ]"""

    with pytest.raises(Exception):
        parse_ai_response(response)
    
