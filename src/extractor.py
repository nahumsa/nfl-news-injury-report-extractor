from typing import Any, Protocol
from pydantic import BaseModel

class LLM(Protocol):
    def with_structured_output(
        self,
            schema: dict | type[BaseModel]) -> Any:
        pass

class SchemaExtractor:
    def __init__(self, llm: LLM) -> None:
        self._llm = llm

    def extract(self, schema: type[BaseModel], text: str) -> BaseModel | dict[Any, Any]:
        chain = self._llm.with_structured_output(schema=schema)
        return chain.invoke(text)

