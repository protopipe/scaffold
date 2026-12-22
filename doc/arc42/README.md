# Architecture Documentation

This folder follows the arc42 idea of keeping architecture documentation explicit and structured.

The scaffold starts with a minimal placeholder because concrete architecture belongs to the project that adopts the scaffold.

Suggested first sections:

- Introduction and goals
- Constraints
- Context and scope
- Solution strategy
- Building block view
- Runtime view
- Deployment view
- Architecture decisions
- Quality requirements
- Risks and technical debt


## Walking skeleton

The generated project and reference project share a Rust HTTP service, WireMock,
Cucumber acceptance tests and a k6 performance test. The greeting endpoint
combines local logic with an upstream response. Readiness returns 503 when
the required dependency fails. The HTTP client has a two-second timeout.
The /health endpoint reports process health independently.

The initial load budget is p95 below 100 ms at five concurrent clients for
30 seconds on the Compose network, with zero unexpected failures and all
content assertions passing. These are starter targets. Product teams revise
them through Grill Sessions. Record runner conditions with measurements.

CI verifies the reference and a freshly generated project. Generation tests
also check a repeat update preserves a product-owned file.
