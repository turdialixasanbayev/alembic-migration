from fastapi import FastAPI

from routes import router as todo_router

from base import Base
from sessions import engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(todo_router)

@app.get("/")
async def root():
    return {"message": "Welcome to Todo API"}
