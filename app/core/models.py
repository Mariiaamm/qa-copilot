from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Requirement():
    title: str
    description: str
    priority: Optional[str] = "medium"


@dataclass
class TestCase():
    title: str
    steps: List
    expected_result: str
    