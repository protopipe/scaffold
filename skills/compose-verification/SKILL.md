---
name: compose-verification
description: Run the project's blackbox and performance verification through Compose.
---

# Compose verification

Inspect running services first. Podman Compose is the default. Docker Compose
is supported when available. Run from the repository root.

- Start development with `podman-compose --profile dev up --build`.
- Run acceptance tests with `podman-compose --profile test up --build --abort-on-container-exit --exit-code-from test-bdd`.
- Run k6 with `podman-compose --profile load up --build --abort-on-container-exit --exit-code-from test-load`.
- Stop the selected profile after verification. Inspect logs for compiler errors.
- Report command, scenario counts, skips, failures and measured thresholds.
- Never report a successful check when the runtime or build was unavailable.

Select a focused feature with the CUCUMBER_FEATURES environment variable for
the test-bdd service. All scenarios run by default. Incomplete scenarios must
remain visible in reports.
