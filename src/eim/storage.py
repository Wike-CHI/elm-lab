import json
from pathlib import Path
from typing import Any


EVENT_SCHEMA_VERSION = 1


class EventStore:
    """Append-only JSONL event store with per-run monotonic sequence numbers."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        if self.path.exists() and self.path.stat().st_size:
            raise FileExistsError(f"Refusing to append to existing event log: {self.path}")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.sequence = 0

    def append(self, event: dict[str, Any]) -> dict[str, Any]:
        self.sequence += 1
        record = {
            "schema_version": EVENT_SCHEMA_VERSION,
            "sequence": self.sequence,
            **event,
        }
        with self.path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
        return record
