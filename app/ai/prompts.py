class PromptBuilder:
    @staticmethod
    def build_test_case_prompt(requirement: str) -> str:
        return f"""
            You are a Senior QA Automation Engineer.

            Generate comprehensive functional test cases.

            Return ONLY valid JSON.

            Requirement:
            {requirement}

            Expected JSON format:

            [
                {{
                    "title": "...",
                    "expected_result": "..."
                }}
            ]

            Do not include explanations.

            Do not use markdown.
        """