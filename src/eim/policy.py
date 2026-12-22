from typing import Protocol
from .models import AgentDecision, AgentState, WorldState


class AgentPolicy(Protocol):
    def decide(self, agent: AgentState, world: WorldState, round_number: int) -> AgentDecision:
        # Policies return proposals; they do not access storage or host tools.
        ...


class DeterministicStubPolicy:
    # Reproducible baseline policy; deliberately not an LLM.
    def decide(self, agent: AgentState, world: WorldState, round_number: int) -> AgentDecision:
        if agent.energy <= 2:
            action = {"type": "rest", "cost": 0}
            goal = "Conserve energy"
        else:
            action = {"type": "explore", "target": "shared_environment", "cost": 1}
            goal = agent.current_goal
        return AgentDecision(
            agent_id=agent.agent_id,
            round_number=round_number,
            current_goal=goal,
            action=action,
        )
