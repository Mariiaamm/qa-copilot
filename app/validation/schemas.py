from pydantic import BaseModel, ConfigDict

class AITestCase(BaseModel):
    model_config = ConfigDict(strict=True)
    
    title: str
    expected_result: str