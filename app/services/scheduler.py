import time
from datetime import datetime
from app.database import SessionLocal
from app.models import Task
from app.services.agent_runner import run_agentic_task

def run_scheduler():
    print("⏳ Scheduler started...")
    while True:
        db = SessionLocal()
        now = datetime.utcnow()
        tasks = db.query(Task).filter(Task.due_at <= now, Task.status == "pending").all()
        for task in tasks:
            print("🚀 Triggering:", task.description)
            run_agentic_task(task)
            task.status = "completed"
            db.commit()
        db.close()
        time.sleep(30)
