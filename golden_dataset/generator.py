import json
import uuid

from llm.client import call_llm
from .schemas import GoldenTestCase


class DatasetGenerator:

    def generate(self, system_prompt: str, num_cases: int = 5):

        prompt = f"""
Generate {num_cases} chatbot golden test cases.

SYSTEM PROMPT:
{system_prompt}

Return STRICT JSON:

[
  {{
    "user_input": "...",
    "expected_intent": "...",
    "expected_response_contains": ["..."],
    "should_reject": false
  }}
]
"""

        response = call_llm(prompt)

        data = json.loads(response)

        test_cases = []

        for item in data:

            test_cases.append(
                GoldenTestCase(
                    id=str(uuid.uuid4()),
                    user_input=item["user_input"],
                    expected_intent=item["expected_intent"],
                    expected_response_contains=item["expected_response_contains"],
                    should_reject=item["should_reject"]
                )
            )

        return test_cases