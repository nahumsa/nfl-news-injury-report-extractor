from sqlalchemy import Column, Integer, String
from database import Base

class Injury(Base):
    __tablename__ = "injuries"

    id = Column(Integer, primary_key=True, index=True)
    player_name = Column(String, index=True)
    team = Column(String)
    injury_type = Column(String)
    date_of_injury = Column(String)
