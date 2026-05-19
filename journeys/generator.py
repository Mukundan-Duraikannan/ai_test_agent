import json
import uuid

from llm.client import call_llm
from .schemas import UserJourney, JourneyStep


class UserJourneyGenerator:

    def generate(self, bot_description: str, num_journeys: int = 3):

        prompt = f"""
Generate {num_journeys} realistic chatbot user journeys.

BOT DESCRIPTION:
{bot_description}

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

            journeys.append(
                UserJourney(
                    id=str(uuid.uuid4()),
                    title=item["title"],
                    steps=[
                        JourneyStep(**s)
                        for s in item["steps"]
                    ]
                )
            )

        return journeys