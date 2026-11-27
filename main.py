from fastapi import FastAPI 
from src.utils.db import Base, engine
from src.tasks.models import Task
from src.tasks.router import task_router



Base.metadata.create_all(bind=engine)

app = FastAPI(title="This is my Task Managment API")
app.include_router(task_router)