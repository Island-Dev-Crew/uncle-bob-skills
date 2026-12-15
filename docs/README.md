# Documentation and evidence map

[← Back to the README](../README.md) · [Browse all 50 skills](catalog.md)

The public front door stays task-oriented. This page routes readers who want the contracts, provenance, research, and construction history behind it.

> **Release history:** `v2.0.0` was later rejected by an independent exact-head review. The [changelog](../CHANGELOG.md) records that correction and the `v2.1.0` corrective line; an exact-head receipt plus signed-tag or authenticated-release evidence—not a mutable status sentence here—establishes acceptance and publication for any successor.

## Use the pack

| Need | Start here |
|---|---|
| Watch a checker pass, fail or return no verdict | [Try one skill](getting-started.md) |
| Understand the complexity and mutation defaults | [Metric review](metric-review.md) |
| Propose a change or report a concern | [Contributing](../CONTRIBUTING.md) · [Security](../SECURITY.md) |
| Choose a skill | [The 50-skill catalog](catalog.md) |
| Search offline and try a model with limited access | [Working with agents](working-with-agents.md) |
| Understand how the skills compose | [Pack context and two laws](../CONTEXT.md) |
| See what the pack deliberately does not own | [Companion boundaries](../COMPANION.md) |
| Reproduce the repository's claims | [Verification commands](../README.md#verify-the-pack) |
| Follow releases | [Changelog](../CHANGELOG.md) |
| Understand licensing boundaries | [MIT license](../LICENSE) and [third-party notice](../NOTICE.md) |

## Grounding and provenance

| Document | What it contains |
|---|---|
| [Concept ledger](01-CONCEPT-LEDGER.md) | Twenty-eight transcript-grounded concepts referenced throughout the islands. |
| [Source extraction](00-EXTRACTION.md) | The two-channel analysis of what was said, what was shown, and what checked out. |
| [Research briefs](../research/README.md) | Primary-sourced background with an explicit `UNVERIFIED` convention. |
| [Source notes](../source/README.md) | Eleven cited still excerpts plus commands that regenerate the absent transcript and captions. |

## Construction history

These records are kept public for inspection. They explain how the pack was planned, criticized, corrected, and hardened; they are not required reading for using a skill.

| Record | Lifecycle |
|---|---|
| [Original 50-skill roster](02-ROSTER-50.md) | Historical plan; numbering reference only. |
| [Boundary and overlap audit](03-FORGE50-AUDIT.md) | Historical design record. |
| [Wave 1 gauntlet](04-WAVE1-GAUNTLET.md) | Closed construction record. |
| [Wave 2 gauntlet](05-WAVE2-GAUNTLET.md) | Closed construction record. |
| [Wave 3 gauntlet](06-WAVE3-GAUNTLET.md) | Closed construction record. |
| [2.0 hardening plan](07-HARDENING-PLAN-2.0.md) | Threat model, review history, limits known on the 2.0 line, and release-integrity work. |

## What belongs where

| Surface | Audience | Contents |
|---|---|---|
| `README.md` | New users and evaluators | Promise, outcome routes, first skills, installation, verification, and ownership. |
| `skills/` | Operators and agent harnesses | The actual fifty skill contracts, sidecars, scripts, and fixtures. |
| `scripts/` | Maintainers and reviewers | Pack-wide validators and adversarial verification tooling. |
| `docs/` | Readers who want depth | Catalog, evidence navigation, grounding records, and preserved construction history. |
| `research/` and `source/` | Auditors and maintainers | Grounding material and reproducible source notes. |

This repository keeps build history visible because hidden correction is not evidence. Visibility does not require making that history the landing page.
