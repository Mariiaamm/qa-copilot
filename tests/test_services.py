from app.core.models import Requirement
from app.core.services import TestCaseService

def test_generate_test_cases():
    service = TestCaseService()
    req = Requirement(
        title="Login feature",
        description="User should be able to login"
    )
    result = service.generate_from_requirement(req)

    assert len(result) == 1
    assert "Login" in result[0].title
