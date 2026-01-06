import requests
from langchain_google_genai import ChatGoogleGenerativeAI

from extractor import SchemaExtractor
from repositories import NewsDataRepository, InjuryRepository
from schema_types import AllInjuries
from settings import settings
from database import init_db
from logs import get_logger

logger = get_logger(__name__)


if __name__ == "__main__":
    llm = ChatGoogleGenerativeAI(model=settings.gemini_model, google_api_key=settings.gemini_api_key)

    # Database connection
    logger.info("init DB")
    init_db()
    injury_repo = InjuryRepository()

    # News data fetching
    newsdata_repo = NewsDataRepository(api_key=settings.news_data_api_key)
    newsdata_response = newsdata_repo.get_data()

    for res in newsdata_response.results:
        try:
            logger.info(f"getting data from {res.link}")
            news_response = requests.get(res.link)
            news_response.raise_for_status() 

            response = SchemaExtractor(llm).extract(schema=AllInjuries, text=news_response.text)

            if response:
                injury_repo.insert_injury_data(response, res.pubDate)
                logger.info(f"Title: {res.title}")
                logger.info(f"Answer: {response}")

        except requests.exceptions.RequestException as e:
            logger.error(f"Could not process link {res.link}: {e}")


