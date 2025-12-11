from src.database import engine, Base

class DatabaseService:
    async def setup_database(self):
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)
        return True
