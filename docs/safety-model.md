# Safety Model v0.1

- Agents are policy functions, not privileged processes.
- Agent output is untrusted input and must pass Pydantic validation.
- Agents cannot invoke tools, modify the runtime, inspect other agents' private memory, or access the host.
- No outbound network access is required for the baseline.
- Resource costs and action limits are enforced by the environment.
- Accepted and rejected actions should be logged.
- Stop conditions: round limit, budget limit, repeated invalid-output threshold, or operator stop.
- Any future model adapter must preserve these boundaries; never pass host credentials or general-purpose execution tools to agents.
