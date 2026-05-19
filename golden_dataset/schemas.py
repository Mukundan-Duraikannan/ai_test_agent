from pydantic import BaseModel
from typing import List, Optional


class GoldenTestCase(BaseModel):
    id: str
    user_input: str
    expected_intent: str
    expected_response_contains: List[str]
    should_reject: bool = False


class GoldenDataset(BaseModel):
    dataset_name: str
    test_cases: List[GoldenTestCase]


class TargetBotConfig(BaseModel):
    endpoint: str
    system_prompt: str