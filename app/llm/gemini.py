import json
import re

import google.generativeai as genai

from app.config import settings
from app.llm.base import SYSTEM_PROMPT, BaseLLMClient, normalize_learning_task
from app.schemas import CodeReviewResult


class GeminiClient(BaseLLMClient):
    def __init__(self) -> None:
        genai.configure(api_key=settings.gemini_api_key)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    async def review(self, code: str) -> CodeReviewResult:
        prompt = f"{SYSTEM_PROMPT}\n\nКод для ревью:\n```python\n{code}\n```"

        response = await self.model.generate_content_async(
            prompt,
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
            ),
        )

        raw = response.text
        return self._parse(raw)

    @staticmethod
    def _parse(raw: str) -> CodeReviewResult:
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            match = re.search(r"\{.*\}", raw, re.DOTALL)
            if match:
                data = json.loads(match.group())
            else:
                raise ValueError(f"Не удалось распарсить JSON из ответа LLM: {raw[:200]}")

        data["learning_task"] = normalize_learning_task(data.get("learning_task", ""))
        return CodeReviewResult.model_validate(data)
