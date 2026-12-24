import json
from pathlib import Path


class RunVerificationError(ValueError):
    """Raised when a run artifact is incomplete or inconsistent."""


def verify_run(run_dir: str | Path) -> dict:
    """Verify event ordering and consistency with the terminal world snapshot.

    This is an integrity verifier, not a full state re-simulation.
    """
    directory = Path(run_dir)
    manifest_path = directory / "manifest.json"
    events_path = directory / "events.jsonl"
    final_path = directory / "final_state.json"
    for path in (manifest_path, events_path, final_path):
        if not path.is_file():
            raise RunVerificationError(f"Missing run artifact: {path.name}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    final_state = json.loads(final_path.read_text(encoding="utf-8"))
    expected_run_id = manifest.get("run_id")
    if not expected_run_id or final_state.get("run_id") != expected_run_id:
        raise RunVerificationError("Run ID mismatch between manifest and final state")

    records = []
    with events_path.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                raise RunVerificationError(f"Blank event at line {line_number}")
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise RunVerificationError(f"Invalid JSON at line {line_number}") from exc

    if not records:
        raise RunVerificationError("Event log is empty")

    for expected_sequence, record in enumerate(records, start=1):
        if record.get("schema_version") != 1:
            raise RunVerificationError(f"Unsupported event schema at sequence {expected_sequence}")
        if record.get("sequence") != expected_sequence:
            raise RunVerificationError(
                f"Event sequence mismatch: expected {expected_sequence}, "
                f"got {record.get('sequence')}"
            )
        if record.get("run_id") != expected_run_id:
            raise RunVerificationError(f"Run ID mismatch at sequence {expected_sequence}")

    last_world = records[-1].get("world")
    if last_world != final_state.get("world"):
        raise RunVerificationError("Final world snapshot does not match the last event")

    return {
        "run_id": expected_run_id,
        "event_count": len(records),
        "last_sequence": records[-1]["sequence"],
        "world_matches": True,
        "verification_type": "event_integrity_and_terminal_snapshot",
    }
