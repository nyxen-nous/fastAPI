from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import Task

def create_task(body: TaskSchema, db: Session):
    data = body.model_dump()
    # Here you would typically add the task to the database
    # For example: db.add(Task(**data))
    # db.commit()
    new_task = Task(title = data["title"],
                     description = data["description"], 
                     is_completed = data["is_completed"])
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {
        "status": "Task Created Successfully...",
        "data": new_task
            }
