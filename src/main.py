import requests
from langchain_google_genai import ChatGoogleGenerativeAI

from extractor import SchemaExtractor
from repositories import NewsDataRepository
from schema_types import AllInjuries

import os

if __name__ == "__main__":
    llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")
    api_key = os.environ.get("news_data_api_key")
    newsdata_response = NewsDataRepository(api_key=api_key)

    for res in newsdata_response.results:

        news_response = requests.get(res.link)

        if news_response.status_code != 200:
            print(f"invalid website with status code: {news_response.status_code}")
            pass


        response = SchemaExtractor(llm).extract(schema=AllInjuries, text=news_response.text)

        print(f"title: {res.title}")
        print(f"Answer: {response}")
