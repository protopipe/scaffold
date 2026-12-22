# Version project generation with Copier

## Status

Accepted

## Decision

Use Copier 9.4.1 to generate the executable reference project. Keep a single
source tree for reference and generated services, tests, documentation and
portable skills. Generation customizes project identity. The first supported
profile is Rust HTTP with WireMock, Cucumber and k6.

Generated projects record answers and source revision. Publish template
releases as Git tags. Use Copier update within a clean committed product
repository. Review conflicts and product-specific architectural changes in
a migration PR. Agents help resolve semantic conflicts.

## Consequences

Clone-and-run remains supported. Existing projects need an explicit adoption
migration before Copier update can manage them. Additional language profiles,
automated update PRs and shared CI extraction are future increments.
The source checkout must be committed before generation.
