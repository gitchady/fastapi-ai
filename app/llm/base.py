from abc import ABC, abstractmethod
import json
from typing import Any

from app.schemas import CodeReviewResult

SYSTEM_PROMPT = (
    "Ты — Senior Python разработчик. Проведи ревью кода. "
    "Ответь строго в формате JSON с полями: "
    "summary (краткое резюме), positives (список плюсов), "
    "issues (список объектов с полями title, severity [low, medium, high], recommendation), "
    "improved_code (улучшенный код), "
    "learning_task (строка с обучающим заданием для джуниора, не объект). "
    "Весь ответ должен быть валидным JSON без markdown-обёрток."
)


def normalize_learning_task(value: Any) -> str:
    if isinstance(value, str):
        return value

    if isinstance(value, dict):
        title = value.get("title")
        recommendation = value.get("recommendation")
        if title and recommendation:
            return f"{title}. {recommendation}"
        if title:
            return str(title)
        if recommendation:
            return str(recommendation)
        return json.dumps(value, ensure_ascii=False)

    if value is None:
        return ""

    return str(value)


class BaseLLMClient(ABC):
    @abstractmethod
    async def review(self, code: str) -> CodeReviewResult:
        ...
