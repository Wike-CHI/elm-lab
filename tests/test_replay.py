import json

import pytest

from eim.config import ExperimentConfig
from eim.experiment import ExperimentRunner
from eim.models import Condition
from eim.replay import RunVerificationError, verify_run


def make_config():
    return ExperimentConfig(
        experiment_id="replay-test",
        seed=7,
        rounds=2,
        condition=Condition.OPEN,
        agent_ids=["a", "b", "c", "d"],
        initial_resources={"energy": 100, "knowledge": 20, "materials": 40},
        per_agent_energy=10,
    )


def test_each_execution_gets_an_isolated_run_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    first = ExperimentRunner(make_config())
    first.run()
    second = ExperimentRunner(make_config())
    second.run()

    assert first.run_id != second.run_id
    assert first.run_dir != second.run_dir
    assert (first.run_dir / "events.jsonl").exists()
    assert (second.run_dir / "events.jsonl").exists()


def test_verify_run_checks_sequence_and_terminal_snapshot(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    runner = ExperimentRunner(make_config())
    runner.run()

    result = verify_run(runner.run_dir)
    assert result["event_count"] == 8
    assert result["last_sequence"] == 8
    assert result["world_matches"] is True


def test_verify_run_rejects_corrupt_sequence(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    runner = ExperimentRunner(make_config())
    runner.run()

    events_path = runner.run_dir / "events.jsonl"
    records = [json.loads(line) for line in events_path.read_text().splitlines()]
    records[1]["sequence"] = 99
    events_path.write_text(
        "".join(json.dumps(record) + "\\n" for record in records),
        encoding="utf-8",
    )

    with pytest.raises(RunVerificationError, match="sequence mismatch"):
        verify_run(runner.run_dir)
