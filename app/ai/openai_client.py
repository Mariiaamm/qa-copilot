from openai import OpenAI
from dotenv import load_dotenv
from app.core.exceptions import AIClientError
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_test_cases(requirement: str) -> str:
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=f"""
            Generate software test cases for:

            {requirement}
            """
        )

        return response.output_text
    
    except Exception as e:
        raise AIClientError(f"OpenAI request failed: {e}")