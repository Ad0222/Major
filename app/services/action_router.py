# app/services/action_router.py

# from app.agents.flight_agent import book_flight
from app.agents.flight_agent import book_flight


def execute_task(ai_result):
    """
    Decide which agent to call based on AI output.
    """

    # --- Step 1: Check payment confirmation needed ---
    if ai_result.get("requires_payment_confirmation"):
        return {
            "status": "pending_confirmation",
            "message": f"⚠️ Payment of {ai_result.get('estimated_cost', 'unknown')} required. Do you confirm?"
        }

    # --- Step 2: Route to correct agent ---
    task_type = ai_result.get("task_type")

    if task_type == "flight_booking":
        return book_flight(ai_result["details"])

    elif task_type == "send_email":
        return {"status": "todo", "message": "Email agent not implemented yet."}

    elif task_type == "calendar_event":
        return {"status": "todo", "message": "Calendar agent not implemented yet."}

    else:
        return {"status": "unknown", "message": "No matching agent found."}
