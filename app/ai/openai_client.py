from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_test_cases(requirement: str) -> str:
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=f"""
        Generate software test cases for:

        {requirement}
        """
    )

    return response.output_text