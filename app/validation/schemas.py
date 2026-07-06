from pydantic import BaseModel, ConfigDict

class AITestCase(BaseModel):
    model_config = ConfigDict(
        strict=True,
        extra='forbid'
    )
    
    title: str
    expected_result: str

class Requirement(BaseModel):
    title: str
    description: str