from sqlalchemy import Column, Integer, String, Date, Time, Text

from app.database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)

    hcp_name = Column(String(150), nullable=False)

    interaction_type = Column(String(50), nullable=False)

    interaction_date = Column(Date, nullable=False)

    interaction_time = Column(Time, nullable=False)

    discussion_notes = Column(Text)

    outcome = Column(Text)

    follow_up_action = Column(Text)