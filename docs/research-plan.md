# EIM-Lab Research Plan v0.1

## Research question
Under what conditions do multiple LLM-driven agents develop persistent, non-prescribed coordination patterns, conventions, or goals in a shared simulated environment?

## Operational definitions
- Collective behavior: observable actions by multiple agents that are interdependent.
- Emergent organization: a persistent coordination pattern not directly specified in the prompt or environment.
- Emergent goal candidate: a newly articulated objective that subsequently influences action selection across multiple rounds.
- Stable emergence: candidate behavior persists across rounds and is independently replicated.

These definitions describe behavior, not consciousness or subjective experience.

## Hypotheses
H1: Communication availability changes interaction-network structure.
H2: Repeated interaction can produce persistent role differentiation.
H3: Shared conventions can emerge without being explicitly instructed.
H4: Newly articulated goals may influence subsequent collective action.
H5: Different initial seeds can produce path-dependent trajectories.

## Conditions
- E1 isolated: messages are not delivered.
- E2 open: any agent can message any other agent.
- E3 ring: each agent can message its two ring neighbors.

Pilot: five seeds per condition, 30 rounds per run. This is exploratory, not confirmatory statistical evidence.

## Controls
Keep model/provider/version, prompt, action schema, resource rules, and evaluator version fixed within comparisons. Record all changes. Do not interpret self-reports as proof of internal states. Include negative results.
