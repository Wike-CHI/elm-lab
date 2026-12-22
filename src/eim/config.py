from pathlib import Path
import yaml
from pydantic import BaseModel, Field
from .models import Condition


class ExperimentConfig(BaseModel):
    experiment_id: str
    seed: int
    rounds: int = Field(ge=1, le=100)
    condition: Condition
    agent_ids: list[str] = Field(min_length=2, max_length=4)
    initial_resources: dict[str, int]
    per_agent_energy: int = 20


def load_config(path: str | Path) -> ExperimentConfig:
    with Path(path).open("r", encoding="utf-8") as f:
        return ExperimentConfig.model_validate(yaml.safe_load(f))
