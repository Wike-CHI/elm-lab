# EIM-Lab

Emergent Intelligence Laboratory — a reproducible four-agent sandbox for studying observable collective behavior.

## Sprint 1 scope
- Four isolated agent identities and private memory stores
- Deterministic simulated environment and resource accounting
- Explicit communication policy: isolated, open, or ring
- Append-only JSONL event log
- Fixed-seed experiment configuration
- No agent access to external network, shell, filesystem, or host tools

This is a research instrument, not evidence of consciousness or independent will.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
eim-lab run --config configs/baseline.yaml
pytest
```

The initial deterministic stub policy requires no API key. A model adapter can later implement the same AgentPolicy interface.

## Conditions
- isolated: no agent-to-agent messages
- open: all agents can message all other agents
- ring: each agent can message adjacent agents in a ring
