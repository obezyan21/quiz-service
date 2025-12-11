from enum import StrEnum
from typing import List

from pydantic import BaseModel, field_validator

class DifficultyLevel(StrEnum):
    EASY = "Легко"
    MEDIUM = "Средне"
    HARD = "Сложно"

class QuestionDTO(BaseModel):
    question: str
    options: List[str]
    correct_answer: int
    topic: str
    difficulty: DifficultyLevel

    @field_validator("difficulty")
    def validate_difficulty(cls, v):
            allowed_values = ["Легко", "Средне", "Сложно"]
            if v not in allowed_values:
                 raise ValueError(f"Сложность должны быть: {', '.join(allowed_values)}")
            return v
    
    @field_validator("options")
    def validate_options(cls, v):
         if len(v) != 4:
              raise ValueError("Вопросов должно быть 4 штуки")
         return v
    
    @field_validator("correct_answer")
    def validate_correct_answer(cls, v):
         if v >= 4:
              raise ValueError("Ответ должен быть от 0 до 3")
         if v < 0:
              raise ValueError("Ответ не может быть меньше нуля")
         return v
    

class QuestionsResponse(BaseModel):
     id: int
     question: str
     options: List[str]
     correct_answer: int
     topic: str
     difficulty: str


class QuestionShema(QuestionDTO):
    id: int