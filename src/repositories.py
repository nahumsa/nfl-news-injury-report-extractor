from typing import Optional
from pydantic import BaseModel
import requests
from sqlalchemy.orm import Session

from schema_types import AllInjuries
from models import Injury
from database import SessionLocal


class NewsDataResult(BaseModel):
    link: str
    pubDate: str
    title: str

class NewsDataResponse(BaseModel):
    status: str
    results: list[NewsDataResult]

class NewsDataRepository:
    def __init__(self, api_key: Optional[str]) -> None:
        if not api_key:
            raise ValueError("API Key for newsdata is not present")

        self._api_key = api_key

    def get_data(self) -> NewsDataResponse:
        base_url = "https://newsdata.io/api/1/latest"
        params = {"apikey": self._api_key, "qInTitle": "nfl injury", "country": "us", "category": "sports"}

        website_info = requests.get(base_url, params=params)

        return NewsDataResponse.model_validate(website_info.json())

class InjuryRepository:
    def __init__(self):
        self.db: Session = SessionLocal()

    def insert_injury_data(self, all_injuries: AllInjuries, date_of_injury: str):
        with self.db as conn:
            for injury_data in all_injuries.injuries:
                injury = Injury(
                    player_name=injury_data.name,
                    team=injury_data.team,
                    injury_type=injury_data.injury,
                    date_of_injury=date_of_injury
                )
                conn.add(injury)
            conn.commit()




