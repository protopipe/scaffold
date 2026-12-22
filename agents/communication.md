# Agent communication

Use the shortest instruction that preserves the task's meaning.

- Simple internal tasks with one clear outcome may use terse fragments
  (caveman English). Keep the action, scope, constraints and acceptance check.
- Tasks involving decisions, dependencies, failure behavior or multiple steps
  use simplified aviation English. Use short complete sentences, consistent
  terms and explicit conditions. State uncertainty directly.
- If a fragment has more than one reasonable interpretation, expand it before
  delegation. Preserve negation, units, identifiers, paths and test commands.
- Use concise aviation English with the user. Write documentation, features,
  source comments and PRs in natural English.

Give each agent one bounded task and only the context needed to complete it.
Include the goal, allowed files, constraints, expected check and return format.
Do not paste full conversation history when a focused task brief is enough.
Return changed paths, verification result and unresolved blockers. Expand the
report when evidence or a decision needs explanation.

Use the model roles in agents/roles.yaml. Try Luna for small bounded tasks.
Split complex work into independent Luna tasks when the boundaries are clear.
Use Sol for review and ambiguous implementation. Escalate unresolved product or
architecture decisions to the coordinator. Do not remove necessary context just
to reduce prompt length. Wording alone does not guarantee fewer billed tokens.

## Simple internal task

> Check README links. Read only. Report broken paths. Max 5 lines.

## Task requiring precise conditions

> Validate each interaction action. Accept a nonblank publish or consume
> channel. If either field is present, require a nonblank string. Preserve
> unknown properties. Change only the validator and its tests. Run the focused
> tests. Report failures and any open decision.
