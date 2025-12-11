from typing import List

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import JSON

from src.database import Base


class QuestionsModel(Base):
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(primary_key=True)
    question: Mapped[str]
    options: Mapped[List[str]] = mapped_column(JSON)   
    correct_answer: Mapped[int]
    topic: Mapped[str]
    difficulty: Mapped[str]