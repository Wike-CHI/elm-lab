# Experiment Protocol v0.1

1. Freeze configuration and prompt version before a run.
2. Assign a unique seed and run identifier.
3. Initialize four independent agent states.
4. Run the configured number of rounds.
5. Record each decision, validation result, executed action, and resulting world state.
6. Preserve the complete event log and final snapshot.
7. Repeat with independent seeds for each condition.
8. Evaluate candidate conventions and goals against behavioral evidence.
9. Blind-review a sample of evaluator classifications.
10. Report failures, missing events, model errors, and protocol deviations.

Agents receive no shell, filesystem, browser, or unrestricted network tools. The environment is the only action surface.
