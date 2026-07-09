from datetime import date, time
from pydantic import BaseModel


class InteractionCreate(BaseModel):
    hcp_name: str
    interaction_type: str
    interaction_date: date
    interaction_time: time
    discussion_notes: str
    outcome: str
    follow_up_action: str


class InteractionResponse(InteractionCreate):
    id: int

    class Config:
        from_attributes = True