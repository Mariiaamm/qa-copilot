from app.core.services import TCService

def test_service_flow():
    service = TCService()

    result = service.genetate_ai_test_cases("Login feature")
    assert result
    assert all(hasattr(tc, "title") for tc in result)