from dataclasses import dataclass

@dataclass
class AITestCase:
    title: str
    expected_result: str
    