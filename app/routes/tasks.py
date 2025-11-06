from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from .. import models, database
from app.services.action_router import execute_task

router = APIRouter(prefix="/tasks", tags=["Tasks"])

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def list_tasks(db: Session = Depends(get_db)):
    return db.query(models.Task).all()

@router.post("/")
def create_task(description: str, due_at: datetime = None, db: Session = Depends(get_db)):
    from app.services.task_parser import parse_task
    ai_result = parse_task(description)
    print("🧠 AI Parsed:", ai_result)

    import json
    parsed = json.loads(ai_result)
    task_type = parsed.get("task_type", "general")
    structured = parsed.get("details", {})

    task = models.Task(description=description, due_at=due_at, type=task_type, structured=structured)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

