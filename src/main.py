from fastapi import FastAPI

from src.api import main_router

app = FastAPI()
app.include_router(main_router)

@app.get("/", tags=["Основные страницы"])
def endpoint():
    return "Main page"
