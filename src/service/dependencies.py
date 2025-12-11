from src.api.dependencies import SessionDep
from src.service.questions_service import QuestionsService
from src.service.database_service import DatabaseService

def get_database_service():
    return DatabaseService()

def get_questions_service(session: SessionDep):
    return QuestionsService(session)