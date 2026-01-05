from typing import Optional
from pydantic import BaseModel
import requests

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

