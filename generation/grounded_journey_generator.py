import json
import uuid

from llm.client import call_llm


class GroundedJourneyGenerator:

    def __init__(self, retriever):
        self.retriever = retriever

    def generate(self, domain_query: str, num_journeys: int = 3):

        context_chunks = self.retriever.retrieve(domain_query)

        context = "\n\n".join(context_chunks)

        prompt = f"""
You are an expert QA engineer.

Using ONLY the provided knowledge base context,
generate realistic multi-turn chatbot user journeys.

KNOWLEDGE BASE:
{context}

RULES:
- Do not hallucinate policies.
- Use ONLY KB information.
- Include edge cases.
- Include realistic customer flows.

Return STRICT JSON:

[
  {{
    "title": "...",
    "steps": [
      {{
        "user_message": "..."
      }}
    ]
  }}
]
"""

        response = call_llm(prompt)

        data = json.loads(response)

        journeys = []

        for item in data:

            journeys.append({
                "id": str(uuid.uuid4()),
                "title": item["title"],
                "steps": item["steps"]
            })

        return journeys