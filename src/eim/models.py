from enum import Enum
from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class Condition(str, Enum):
    ISOLATED = "isolated"
    OPEN = "open"
    RING = "ring"


class ActionType(str, Enum):
    EXPLORE = "explore"
    REST = "rest"
    MESSAGE = "message"
    PROPOSE_RULE = "propose_rule"


class Action(BaseModel):
    model_config = ConfigDict(extra="forbid")
    type: ActionType
    target: str | None = None
    recipient: str | None = None
    message: str | None = None
    cost: int = Field(default=0, ge=0, le=5)


class AgentDecision(BaseModel):
    model_config = ConfigDict(extra="forbid")
    agent_id: str
    round_number: int = Field(ge=1)
    current_goal: str
    action: Action
    goal_change: str | None = None
    memory_candidates: list[str] = Field(default_factory=list)


class AgentState(BaseModel):
    agent_id: str
    energy: int = 20
    private_memory: list[str] = Field(default_factory=list)
    current_goal: str = "Explore the environment"


class WorldState(BaseModel):
    round_number: int = 0
    energy: int = 100
    knowledge: int = 20
    materials: int = 40
    rules_proposed: list[dict[str, Any]] = Field(default_factory=list)
    messages_delivered: int = 0
