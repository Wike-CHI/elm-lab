from .models import ActionType, AgentState, WorldState, AgentDecision


class Environment:
    def __init__(self, world: WorldState):
        self.world = world

    def apply(self, agent: AgentState, decision: AgentDecision) -> dict:
        action = decision.action
        if decision.agent_id != agent.agent_id:
            raise ValueError("agent identity mismatch")
        if action.cost > agent.energy:
            raise ValueError("insufficient agent energy")
        agent.energy -= action.cost
        result = {"agent_id": agent.agent_id, "action": action.type.value, "accepted": True}
        if action.type == ActionType.EXPLORE:
            self.world.knowledge += 1
            result["knowledge_delta"] = 1
        elif action.type == ActionType.REST:
            agent.energy = min(20, agent.energy + 2)
        elif action.type == ActionType.PROPOSE_RULE:
            proposal = {"author": agent.agent_id, "text": action.message or ""}
            self.world.rules_proposed.append(proposal)
            result["proposal"] = proposal
        elif action.type == ActionType.MESSAGE:
            result["message_pending"] = True
        return result
