import json
import random
from pathlib import Path
from uuid import uuid4

from .communication import MessageBus
from .config import ExperimentConfig
from .environment import Environment
from .models import AgentState, WorldState
from .policy import AgentPolicy, DeterministicStubPolicy
from .storage import EventStore


class ExperimentRunner:
    def __init__(self, config: ExperimentConfig, policy: AgentPolicy | None = None):
        self.config = config
        self.run_id = str(uuid4())
        self.rng = random.Random(config.seed)
        self.policy = policy or DeterministicStubPolicy()
        self.agents = {
            agent_id: AgentState(agent_id=agent_id, energy=config.per_agent_energy)
            for agent_id in config.agent_ids
        }
        self.world = WorldState(**config.initial_resources)
        self.environment = Environment(self.world)
        self.bus = MessageBus(config.condition, config.agent_ids)
        self.run_dir = Path("runs") / config.experiment_id / self.run_id
        self.store: EventStore | None = None

    def run(self) -> dict:
        self.run_dir.mkdir(parents=True, exist_ok=False)
        self.store = EventStore(self.run_dir / "events.jsonl")
        manifest = {
            "manifest_schema_version": 1,
            "run_id": self.run_id,
            "experiment_id": self.config.experiment_id,
            "config": self.config.model_dump(mode="json"),
            "policy": self.policy.__class__.__name__,
            "runtime_version": "0.1.0",
        }
        (self.run_dir / "manifest.json").write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True),
            encoding="utf-8",
        )
        for round_number in range(1, self.config.rounds + 1):
            self.world.round_number = round_number
            order = list(self.agents)
            self.rng.shuffle(order)
            for agent_id in order:
                agent = self.agents[agent_id]
                decision = self.policy.decide(agent, self.world, round_number)
                if decision.agent_id != agent_id or decision.round_number != round_number:
                    raise ValueError("decision identity or round mismatch")
                result = self.environment.apply(agent, decision)
                agent.current_goal = decision.current_goal
                agent.private_memory.extend(decision.memory_candidates)
                self.store.append({
                    "event_type": "action_executed",
                    "run_id": self.run_id,
                    "round": round_number,
                    "decision": decision.model_dump(mode="json"),
                    "result": result,
                    "world": self.world.model_dump(mode="json"),
                    "agent_energy": agent.energy,
                })
        final_state = {
            "run_id": self.run_id,
            "world": self.world.model_dump(mode="json"),
            "agents": {key: value.model_dump(mode="json") for key, value in self.agents.items()},
        }
        (self.run_dir / "final_state.json").write_text(
            json.dumps(final_state, ensure_ascii=False, indent=2, sort_keys=True),
            encoding="utf-8",
        )
        return final_state
