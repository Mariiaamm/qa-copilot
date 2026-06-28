from app.core.config import settings
from app.ai.clients import MockAIClient, OpenAIClient

def get_ai_client():
    if settings.AI_PROVIDER == "openai":
        return OpenAIClient(api_key=settings.OPENAI_API_KEY)
    
    return MockAIClient()