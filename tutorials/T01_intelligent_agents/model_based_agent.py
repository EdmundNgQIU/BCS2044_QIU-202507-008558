"""T01 Question 3: a model-based reflex agent for the two-square vacuum world.

Unlike the simple reflex agent in T00, this agent keeps an internal state:
what it believes about each square. It uses that memory to stop when the
whole world is clean.
"""


class ModelBasedVacuumAgent:
    def __init__(self) -> None:
        # Internal state: what the agent believes about each square.
        # None means "not seen yet".
        self.state = {"A": None, "B": None}

    def act(self, location: str, status: str) -> str:
        """Update the internal state from the percept, then choose an action.

        Args:
            location: "A" or "B", the square the agent is in.
            status: "Clean" or "Dirty", the state of that square.

        Returns:
            One of "Suck", "Left", "Right" or "NoOp".
        """
        # Step 1: update the internal state from the percept.
        self.state[location] = status

        # Step 2: choose an action using the state.
        # TODO: if the current square is dirty, remember it will be clean
        #       after sucking, and return "Suck".
        # TODO: if both squares are known to be "Clean", return "NoOp".
        # TODO: otherwise move to the other square.
        raise NotImplementedError("Complete ModelBasedVacuumAgent.act")


if __name__ == "__main__":
    agent = ModelBasedVacuumAgent()
    for percept in [("A", "Dirty"), ("A", "Clean"), ("B", "Dirty"), ("B", "Clean")]:
        action = agent.act(*percept)
        print(f"percept={percept}  action={action}  state={agent.state}")
