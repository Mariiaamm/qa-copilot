import pytest

from app.core.services import TestCaseService

@pytest.fixture
def service():
    return TestCaseService()