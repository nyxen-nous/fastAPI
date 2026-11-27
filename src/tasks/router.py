from fastapi import APIRouter , Depends
from src.tasks import controller
from src.tasks.dtos import TaskSchema
from src.utils.db import get_db
from sqlalchemy.orm import Session


task_router = APIRouter(prefix="/tasks")


@task_router.post("/create")
def create_task(body: TaskSchema, db: Session = Depends(get_db)):
    return controller.create_task(body, db)
