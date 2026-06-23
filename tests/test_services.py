import pytest
from app.core.models import Requirement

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

    with pytest.raises(ValueError):
        service.generate_from_requirement(req)

def test_generate_test_cases(service):
    req = Requirement(
        title="Login feature",
        description="User should be able to login"
    )
    result = service.generate_from_requirement(req)

    assert len(result) > 1
    assert "Login" in result[0].title
