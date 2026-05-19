import json

from llm.client import call_llm
from utils.json_parser import extract_json

class StressTestGenerator:

    def generate(self, context: str):

        prompt = f"""
Generate chatbot session stress tests.

CONTEXT:
{context}

Include:
- long conversations
- contradictory instructions
- memory drift
- repeated prompts
- session corruption scenarios

Return STRICT JSON:

[
    {{
    "scenario": "...",
    "steps": ["..."]
  }}
]
"""

        response = call_llm(prompt)
        return extract_json(response)