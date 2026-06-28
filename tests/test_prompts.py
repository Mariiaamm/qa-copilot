from app.ai.prompts import PromptBuilder

def test_prompt_contains_requirement():
    prompt = PromptBuilder.build_test_case_prompt("Login feature")
    assert "Login feature" in prompt
    assert "Return ONLY valid JSON" in prompt