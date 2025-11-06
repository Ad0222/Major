# app/agents/flight_agent.py

def book_flight(details: dict):
    """
    Dummy flight booking simulation (for testing).
    """
    from_location = details.get("from", "Unknown")
    to_location = details.get("to", "Unknown")
    date = details.get("date", "Unknown")

    print(f"Simulating flight booking: {from_location} ✈️ {to_location} on {date}")

    return {
        "status": "success",
        "ticket_id": "AI" + str(hash(f"{from_location}{to_location}{date}"))[-6:],
        "details": details
    }
