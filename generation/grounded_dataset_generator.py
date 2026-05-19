import json
import uuid

from llm.client import call_llm


class GroundedDatasetGenerator:

    def __init__(self, retriever):
        self.retriever = retriever

    def generate(self, query: str, num_cases: int = 5):

        chunks = self.retriever.retrieve(query)

        context = "\n\n".join(chunks)

        prompt = f"""
Generate grounded chatbot golden test cases.

Use ONLY the knowledge base context.

KB CONTEXT:
{context}

RULES:
- Generate realistic queries
- Include edge cases
- Include expected intent
- Include expected response signals
- Include rejection behavior if needed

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

        dataset = []

        for item in data:

            dataset.append({
                "id": str(uuid.uuid4()),
                "user_input": item["user_input"],
                "expected_intent": item["expected_intent"],
                "expected_response_contains": item[
                    "expected_response_contains"
                ],
                "should_reject": item.get("should_reject", False)
            })

        return dataset