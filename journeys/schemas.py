from pydantic import BaseModel
from typing import List


class JourneyStep(BaseModel):
    user_message: str


class UserJourney(BaseModel):
    id: str
    title: str
    steps: List[JourneyStep]