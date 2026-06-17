import json
import re

from openai import AsyncOpenAI

from app.config import settings
from app.llm.base import SYSTEM_PROMPT, BaseLLMClient, normalize_learning_task
from app.schemas import CodeReviewResult


class OpenAIClient(BaseLLMClient):
    def __init__(self) -> None:
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)

    async def review(self, code: str) -> CodeReviewResult:
        response = await self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"```python\n{code}\n```"},
            ],
            response_format={"type": "json_object"},
        )

        raw = response.choices[0].message.content or "{}"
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
