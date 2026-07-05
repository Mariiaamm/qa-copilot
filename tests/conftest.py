import pytest

from app.core.services import TCService

@pytest.fixture
def service():
    return TCService()