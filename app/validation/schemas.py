from pydantic import BaseModel

class AITestCase(BaseModel):
    title: str
    expected_result: str