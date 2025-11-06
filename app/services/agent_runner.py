from datetime import datetime
# from langgraph import StateGraph
from langgraph.graph import StateGraph


# --------------- Graph State ---------------
class TaskState(dict):
    """Graph me state store karne ke liye simple dict."""
    pass

# --------------- Master Agent Logic ---------------
def run_agentic_task(task):
    print(f"\n⚙️  Running task: {task.description}")
    state = TaskState(
        task_id=task.id,
        type=task.type,
        description=task.description,
        status="planning",
        created_at=datetime.utcnow()
    )

    # Graph define karna
    graph = StateGraph(TaskState)

    # ---------- Node definitions ----------
    @graph.node()
    def plan(state: TaskState):
        print("🧩 Planning steps for:", state["type"])
        if state["type"] == "flight_booking":
            state["steps"] = ["search_flights", "confirm", "book"]
        elif state["type"] == "email":
            state["steps"] = ["draft", "approve", "send"]
        else:
            state["steps"] = ["execute"]
        state["status"] = "planned"
        return state

    @graph.node()
    def execute(state: TaskState):
        print("🚀 Executing task:", state["description"])
        if state["type"] == "flight_booking":
            from app.tools.flights import book_flight
            book_flight(task)
        elif state["type"] == "email":
            from app.tools.emails import send_email
            send_email(task)
        else:
            print("Unknown type -> running default logic")
        state["status"] = "completed"
        return state

    # ---------- Edges ----------
    graph.edge("plan", "execute")

    # Run Graph
    result_state = graph.run(state)
    print("✅ Task flow finished:", result_state["status"])
