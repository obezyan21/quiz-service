from typing import List

from fastapi import APIRouter, HTTPException, Depends

from src.models.questions import QuestionsModel
from src.dto.questions import QuestionDTO
from src.service.questions_service import QuestionsService
from src.service.database_service import DatabaseService
from src.service.dependencies import get_database_service, get_questions_service
from src.dto.questions import DifficultyLevel, QuestionsResponse

router = APIRouter()

@router.post("/db", tags=["База данных"])
async def setup_database(database_service: DatabaseService = Depends(get_database_service)):
    res = await database_service.setup_database()
    return {"ok": res}

@router.post("/questions", tags=["Post"], summary="Добавить вопрос")
async def add_question(data: QuestionDTO, question_service: QuestionsService = Depends(get_questions_service)):
    new_question = QuestionsModel(
            question=data.question,
            options=data.options,
            correct_answer=data.correct_answer,
            topic=data.topic,
            difficulty=data.difficulty,
        )
    return await question_service.add_question(new_question)

@router.get("/questions/{id}", tags=["Get"], summary="Получить вопрос по id")
async def get_question_by_id(id: int, question_service: QuestionsService = Depends(get_questions_service)):
    res = await question_service.get_question_by_id(id)
    if not res:
        raise HTTPException(status_code=404, detail="Вопрос не найден")
    return res

@router.get("/questions/quest/{difficulty}", tags=["Get"], summary="Получить вопрос по сложности")
async def get_question_by_difficulty(difficulty: DifficultyLevel, question_service: QuestionsService = Depends(get_questions_service)):
    res = await question_service.get_question_by_difficulty(difficulty)
    return res

@router.get("/questions", tags=["Get"], summary="Все вопросы", response_model=List[QuestionsResponse])
async def get_questions(question_service: QuestionsService = Depends(get_questions_service)):
    res = await question_service.get_questions()
    return res

@router.delete("/questions/{id}", tags=["Delete"], summary="Удалить вопрос по id")
async def delete_question_by_id(id: int, question_service: QuestionsService = Depends(get_questions_service)):
    return await question_service.delete_question_by_id(id)

@router.patch("/questions/{id}", tags=["Patch"], summary="Поменять вопрос")
async def patch_question_by_id(id: int, data: QuestionDTO,question_service: QuestionsService = Depends(get_questions_service)):
    patched_question = data.model_dump(exclude_unset=True)
    res = await question_service.patch_question_by_id(id, patched_question)
    return res
