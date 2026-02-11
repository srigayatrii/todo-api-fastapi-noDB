from fastapi import FastAPI
from app.routes import todos

app = FastAPI(title="todo api")

app.include_router(todos.router,prefix="/api/v1")

@app.get("/")
def root():
    return {"status": "running"}