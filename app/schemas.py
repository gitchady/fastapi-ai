from enum import Enum

from pydantic import BaseModel, Field


class Severity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class Issue(BaseModel):
    title: str = Field(description="Название проблемы")
    severity: Severity = Field(description="Уровень критичности: low, medium, high")
    recommendation: str = Field(description="Рекомендация по исправлению")


class CodeReviewResult(BaseModel):
    summary: str = Field(description="Краткое резюме ревью")
    positives: list[str] = Field(description="Список плюсов кода")
    issues: list[Issue] = Field(description="Список найденных проблем")
    improved_code: str = Field(description="Улучшенная версия кода")
    learning_task: str = Field(description="Обучающее задание для джуниора")
