from app.config import settings
from app.llm.base import BaseLLMClient
from app.llm.gemini import GeminiClient
from app.llm.openai_client import OpenAIClient
from app.schemas import CodeReviewResult


class CodeReviewService:
    def __init__(self) -> None:
        self._client = self._create_client()

    @staticmethod
    def _create_client() -> BaseLLMClient:
        provider = settings.lm_provider.lower()
        if provider == "openai":
            return OpenAIClient()
        return GeminiClient()

    async def review(self, code: str) -> CodeReviewResult:
        return await self._client.review(code)
