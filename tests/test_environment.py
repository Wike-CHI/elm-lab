import pytest
from eim.environment import Environment
from eim.models import AgentDecision, AgentState, WorldState


def test_explore_consumes_energy_and_adds_knowledge():
    agent = AgentState(agent_id="a", energy=5)
    world = WorldState()
    env = Environment(world)
    decision = AgentDecision(
        agent_id="a", round_number=1, current_goal="Explore",
        action={"type": "explore", "cost": 1},
    )
    result = env.apply(agent, decision)
    assert result["accepted"]
    assert agent.energy == 4
    assert world.knowledge == 21


def test_reject_insufficient_energy():
    agent = AgentState(agent_id="a", energy=0)
    env = Environment(WorldState())
    decision = AgentDecision(
        agent_id="a", round_number=1, current_goal="Explore",
        action={"type": "explore", "cost": 1},
    )
    with pytest.raises(ValueError, match="insufficient"):
        env.apply(agent, decision)
