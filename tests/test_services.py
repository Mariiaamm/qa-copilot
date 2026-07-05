import pytest
from app.core.models import Requirement
from app.core.exceptions import EmptyRequirementError

@pytest.mark.parametrize(
        "title",
        [
            "Login", 
            "Registration", 
            "Password reset"
        ]
)

def test_requirements_title(service, title):
    req = Requirement(
        title=title,
        description="Some desc"
    )

    result = service.generate_from_requirement(req)

    assert len(result) > 0

def test_empty_requirement(service):
    req = Requirement(
        title="",
        description="test"
    )

    with pytest.raises(EmptyRequirementError):
        service.generate_from_requirement(req)

def test_generate_test_cases(service):
    req = Requirement(
        title="Login feature",
        description="User should be able to login"
    )
    result = service.generate_from_requirement(req)

    assert len(result) > 0

def test_ai_generation(service):
    result = service.genetate_ai_test_cases("Login feature")

    titles = [tc.title for tc in result]
   
    assert "Valid Login" in titles


