from sqlalchemy import select, delete, update

from src.models.questions import QuestionsModel
from src.api.dependencies import SessionDep
from src.models.questions import QuestionsModel
from src.api.dependencies import SessionDep
    
class QuestionsService:
    def __init__(self, session: SessionDep):
        self.session = session
        
    async def add_question(self, new_question):
        self.session.add(new_question)
        await self.session.commit()
        return {"ok": True}
    
    async def get_question_by_id(self, id: int):
        query = select(QuestionsModel).where(QuestionsModel.id == id)
        res = await self.session.execute(query)
        return res.scalar_one_or_none()
    
    async def get_question_by_difficulty(self, difficulty):
        query = select(QuestionsModel).where(QuestionsModel.difficulty == difficulty)
        res = await self.session.execute(query)
        return res.scalars().all()
    
    async def get_questions(self):
        query = select(QuestionsModel)
        res = await self.session.execute(query)
        return res.scalars().all()

    async def delete_question_by_id(self, id: int):
        query = delete(QuestionsModel).where(QuestionsModel.id == id)
        await self.session.execute(query)
        await self.session.commit()
        return {"ok": True}
    
    async def patch_question_by_id(self, id: int, patched_question):
        query = update(QuestionsModel).where(QuestionsModel.id == id).values(**patched_question)
        await self.session.execute(query)
        await self.session.commit()
        return {"ok": True}