from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from src.database.connect import get_db
from src.routes import contacts




app = FastAPI()

app.include_router(contacts.router, prefix="/api")

@app.get("/")
async def index():
    return {"message": "Nazar's HW11"}


@app.get('/api/healthchecker')
async def healthchecker(db: AsyncSession = Depends(get_db)):
    try:
        result = await db.execute(text('SELECT 1'))
        result = result.fetchone()
        if result is None:
            raise HTTPException(status_code=500, detail="Healthcheck failed")
        return {"message": "Healthcheck successful"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))