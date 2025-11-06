from fastapi import FastAPI
from .routes import tasks
from .database import Base, engine
import threading
from .services.scheduler import run_scheduler

app = FastAPI(title="Agentic To-Do AI")

Base.metadata.create_all(bind=engine)
app.include_router(tasks.router)

# Run scheduler in background thread
threading.Thread(target=run_scheduler, daemon=True).start()

@app.get("/")
def root():
    return {"message": "Agentic To-Do AI running!"}
