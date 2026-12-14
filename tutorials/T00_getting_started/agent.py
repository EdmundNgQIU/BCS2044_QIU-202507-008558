"""T00 Question 2: a simple reflex agent for the two-square vacuum world (Week 1a).

The world has two squares, "A" and "B". Each square is "Clean" or "Dirty".
The agent perceives only its current location and the status of that square.
"""


def reflex_vacuum_agent(location: str, status: str) -> str:
    """Return the action for the current percept.

    Args:
        location: "A" or "B", the square the agent is in.
        status: "Clean" or "Dirty", the state of that square.

    Returns:
        One of "Suck", "Left" or "Right".
    """
    # Condition-action rules for the simple reflex agent
    if status == "Dirty":
        return "Suck"
    elif location == "A":
        return "Right"
    elif location == "B":
        return "Left"
    
    # Fallback for any unexpected inputs
    raise ValueError(f"Unexpected percept: location={location}, status={status}")


if __name__ == "__main__":
    # Try a few percepts by hand.
    for percept in [("A", "Dirty"), ("A", "Clean"), ("B", "Dirty"), ("B", "Clean")]:
        print(percept, "->", reflex_vacuum_agent(*percept))