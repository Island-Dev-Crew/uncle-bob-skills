<h1 aria-label="Uncle Bob Skills">
  <picture>
    <source media="(max-width: 640px)" srcset="assets/readme/uncle-bob-skills-hero-mobile.webp">
    <img src="assets/readme/uncle-bob-skills-hero.webp" alt="Uncle Bob Skills — human intent, agent work, evidence, and human decision">
  </picture>
</h1>

**Fifty skills for people who direct coding agents.** Pick a task, give the agent a boundary, and ask for evidence you can check. Each skill tells you what a tool can verify and what still needs your judgment.

[**Try one skill with Bash**](docs/getting-started.md) · [All 50 prompts](docs/catalog.md) · [Install](#install-the-pack) · [Verify](#verify-the-pack) · [Contribute](CONTRIBUTING.md)

**No terminal?** Open [the interactive gallery](https://skill-bazaar.islanddevcrew.app/#pack=uncle-bob) and choose **Plan only**. Or read [#01 Seat Relay](skills/seat-relay/SKILL.md) and sketch who should receive one small story, what evidence they need and when they should send it back.

## Start by outcome

**Would your tests notice a broken change?** Start with [#15 Known-Dirty Fixture](docs/getting-started.md). Give two checkers the same bad file. One passes everything. The other catches the TODO left in a payment function. See which one earns your trust before you let it guard a build.

| What you see | First move |
|---|---|
| The agent keeps fixing one thing and breaking another. | [#18 Thrash Watch](skills/thrash-watch/SKILL.md) · Trace the loop and choose when to intervene. |
| Everyone agreed on the feature, but “done” is still vague. | [#2 Specifier Seat](skills/specifier-seat/SKILL.md) · Turn a settled requirement into scenarios and a QA walkthrough. |
| Coverage is high, but regressions slip through. | [#34 Coverage Gaming Audit](skills/coverage-gaming-audit/SKILL.md) · Find Python tests that execute code without checking the result. |
| One small change touches six modules. | [#30 Tornado Detector](skills/tornado-detector/SKILL.md) · Check whether that pattern is getting worse. |
| The team wants to run more agents. | [#40 Mythical Agent Month](skills/mythical-agent-month/SKILL.md) · Estimate when coordination costs outweigh parallel work. |

These are editorial starting points based on the symptom you can observe. The pack collects no per-skill usage data.

**[Browse the six outcomes](docs/catalog.md#choose-an-outcome)** · [Combine skills](#power-user-loops)

### Find one skill locally

From a trusted checkout with Python 3.10+, search the catalog or print a planning prompt for one skill. The finder needs no packages, model or network connection.

```bash
python3 scripts/find-skill.py mutation
python3 scripts/find-skill.py --brief 15
```

The first command lists three ways to approach mutation testing. The second prints a prompt for **Known-Dirty Fixture**. [See how to keep the agent’s scope small](docs/working-with-agents.md) and move from planning to a check you can reproduce.

> [!NOTE]
> Check the [release page](https://github.com/Island-Dev-Crew/uncle-bob-skills/releases) for the commit and its review evidence. Passing local checks cannot grant release acceptance. The [changelog](CHANGELOG.md) explains earlier corrections and the v2.3.0 compatibility change to Known-Dirty Fixture.

## Power-user loops

Each loop is a practical reading and operating order. Open the first skill when that is the problem in front of you.

| You need to… | Start here | Then compose |
|---|---|---|
| **Ship a feature with an acceptance trail** | [#17 Story Cadence](skills/story-cadence/SKILL.md) | [#2 Specifier Seat](skills/specifier-seat/SKILL.md) → [#3 QA Script Seat](skills/qa-script-seat/SKILL.md) → [#25 Gherkin Gate](skills/gherkin-gate/SKILL.md) → [#35 Acceptance Surface Review](skills/acceptance-surface-review/SKILL.md) |
| **Harden a quality gate** | [#15 Known-Dirty Fixture](skills/known-dirty-fixture/SKILL.md) | [#4 CRAP Gate](skills/crap-gate/SKILL.md) → [#5 Mutant Hunt](skills/mutant-hunt/SKILL.md) → [#34 Coverage Gaming Audit](skills/coverage-gaming-audit/SKILL.md) → [#45 Measurement Humility](skills/measurement-humility/SKILL.md) |
| **Repair architecture before it calcifies** | [#13 Structure Interrogation](skills/structure-interrogation/SKILL.md) | [#12 Arch Lens](skills/arch-lens/SKILL.md) → [#37 Parnas Partition](skills/parnas-partition/SKILL.md) → [#7 Dependency Fence](skills/dependency-fence/SKILL.md) → [#38 Coupling Budget](skills/coupling-budget/SKILL.md) |
| **Recover a drifting agent session** | [#8 Steering Audit](skills/steering-audit/SKILL.md) | [#9 Priority Zone](skills/priority-zone/SKILL.md) → [#36 Instruction Density Cap](skills/instruction-density-cap/SKILL.md) → [#10 Trajectory Hygiene](skills/trajectory-hygiene/SKILL.md) → [#18 Thrash Watch](skills/thrash-watch/SKILL.md) |
| **Scale a fleet without losing the margin** | [#44 Do It Twice](skills/do-it-twice/SKILL.md) | [#40 Mythical Agent Month](skills/mythical-agent-month/SKILL.md) → [#19 Margin Ledger](skills/margin-ledger/SKILL.md) → [#47 Change Cost Probe](skills/change-cost-probe/SKILL.md) → [#46 Plan Decay Detector](skills/plan-decay-detector/SKILL.md) |

## Catalog preview

**[Explore all 50 skills and their starter prompts →](docs/catalog.md)**

- [Start and ship](docs/catalog.md#start-and-ship) · [Quality gates](docs/catalog.md#quality-gates)
- [Architecture and modularity](docs/catalog.md#architecture-and-modularity) · [Context and agent reliability](docs/catalog.md#context-and-agent-reliability)
- [Economics and strategy](docs/catalog.md#economics-and-strategy) · [Learning and transfer](docs/catalog.md#learning-and-transfer)

## Legend

**Tool-backed** skills ship a script you can run. **Playbooks** guide a decision. Every skill separates **enforced** checks from **advisory** steps that rely on judgment or additional wiring. You decide which checks to connect to CI.

## The operating loop

Each loop returns the decision to a person.

1. A human defines intent and boundaries.
2. An agent performs bounded work.
3. A deterministic gate returns a checkable verdict where one is possible.
4. Evidence is preserved instead of summarized away.
5. A human accepts, rejects, redirects, or changes the system.

That loop is governed by two laws:

> **No authority without evidence.** Nothing claims done without a captured result from a check that could have failed.

> **Values transfer; disciplines do not; thresholds move.** Keep the value, drop the human ritual, and retune the number by experiment.

## Install the pack

The supported topology is the **whole repository**. The skills share root-level evidence, validators, and sibling references; copying a single island produces a reading copy, not the connected evidence graph.

```bash
git clone https://github.com/Island-Dev-Crew/uncle-bob-skills.git
cd uncle-bob-skills
```

Reading and loading the Markdown skill contracts requires no package install. Each tool-backed skill documents its own narrower runtime; many use only Bash or standard-library Python. Running the complete pack-wide verification matrix requires Python 3.10+ with the pinned dependencies in [`requirements.txt`](requirements.txt) for YAML validation and CommonMark parsing, plus Bash, Git, and standard POSIX utilities in a UTF-8-capable shell environment. Native Windows execution is not certified.

For Claude Code, load the intact clone as a local plugin:

```bash
claude --plugin-dir "$PWD"
```

Claude Code discovers all fifty islands from the plugin's `skills/` directory under the `uncle-bob-skills` namespace—for example, `/uncle-bob-skills:seat-relay`. The flag loads this checkout for that session and keeps every root-level evidence link intact. Pull updates in the clone, then start the next session from the same command. See [Claude Code's local-plugin documentation](https://code.claude.com/docs/en/plugins#test-your-plugins-locally).

Do not copy only `skills/*` into a personal skills directory: several islands intentionally link to the repository's root-level research, docs, companion map, and validators, and an island-only copy severs that graph.

The islands use portable `SKILL.md` files with `agents/openai.yaml` sidecars. For Codex, Pi, Hermes, or another compatible harness, connect the intact clone using that harness's own installation documentation and preserve the repository root as readable context; this repository does not invent one universal command for loaders it does not control.

The local gates are standalone, but not every end-to-end protocol is: three workflow steps hand off to non-vendored IDC Skills Forge islands. [The companion map](COMPANION.md) names those boundaries and what you must supply if the Forge is unavailable.

The repository's [`.gitattributes`](.gitattributes) pins tracked bytes with `* -text`, preventing Git from silently rewriting shell gates to CRLF. Re-clone or renormalize a checkout created before that policy landed.

## Verify the pack

Start from a trusted checkout. Both proof runners execute commands in the skill documents. The last two checks read the committed Git tree, so local edits need a separate review.

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt

PYTHONIOENCODING=utf-8 python3 scripts/validate-island.py skills/*/
PYTHONIOENCODING=utf-8 python3 scripts/lane-check.py
PYTHONIOENCODING=utf-8 python3 scripts/verify-proofs.py --strict
PYTHONIOENCODING=utf-8 python3 scripts/closed-stream-check.py
PYTHONIOENCODING=utf-8 python3 scripts/check-catalog.py
PYTHONIOENCODING=utf-8 python3 scripts/link-check.py
PYTHONIOENCODING=utf-8 python3 scripts/verify-release.py
```

Each command answers a different question.

| Check | Claim it tests |
|---|---|
| `validate-island.py` | Every island satisfies the pack's structural contract. |
| `lane-check.py` | Recognized static source forms in shipped scripts satisfy their declared lanes; the checker's documented literal-grammar and indirection limits still apply. |
| `verify-proofs.py --strict` | Compare replayable commands with their documented exit codes. Strict mode also fails on a pending command. Check the separate totals for templates, skips, refusals and incomplete setup. |
| `closed-stream-check.py` | Eligible proof commands retain their documented verdict, or fail closed with the pack-wide I/O seal, when output streams disappear; commands that close a stream themselves are counted but not re-probed. |
| `check-catalog.py` | The generated catalog matches the roster and skill metadata. Published discovery descriptions fit the 60–200 character budget. |
| `link-check.py` | Relative file and directory targets discovered in rendered Markdown and raw HTML resolve in the checked commit; URL fragments are not validated. |
| `verify-release.py` | The committed file manifest matches `RELEASE-DIGEST.txt`; authorship and commit identity still require an external signed tag or release witness. |

> [!IMPORTANT]
> Review the checkout before executing either proof runner. Both run commands extracted from the skill documents. Read the [security guidance](SECURITY.md) before testing changes from someone else.

The [contributor guide](CONTRIBUTING.md) covers the catalog check, the checkers’ own regression suites and the release digest. See the [metric review](docs/metric-review.md) for an example of a passing complexity score on a function with zero coverage.

## How this was forged

| Human-owned | Agent-executed | Gate-verified | Publicly preserved |
|---|---|---|---|
| Intent, boundaries, thresholds, exceptions, design ownership, risk acceptance, and release decisions. | Source extraction, island construction, fixture generation, adversarial review, and documentation production. | Structural checks, proof replay, lane boundaries, closed-stream behavior, and committed links. | Concepts, research, build records, gauntlet findings, known limits, changelog, and source-regeneration instructions. |

The ideas were drawn from Robert C. Martin's 2026 conversation with Matt Pocock and the engineering canon behind it. The public construction record stays available for scrutiny, but it is documentation—not the product's front door.

**[Open the documentation and evidence map →](docs/README.md)**

## Credit and license

The core engineering principles are drawn from Robert C. Martin's conversation with Matt Pocock ([video](https://www.youtube.com/live/zcLPGC-tvgk)); Island Development Crew authored this adaptation, skill design, tooling, and verification system. Martin's public tools—[swarm-forge](https://github.com/unclebob/swarm-forge), [crap4java](https://github.com/unclebob/crap4java), [crap4go](https://github.com/unclebob/crap4go), and [crap4clj](https://github.com/unclebob/crap4clj)—are worth studying as primary examples.

[MIT](LICENSE) © 2026 Island Development Crew. The MIT grant covers this repository's original work. The full recording, transcript, and captions are not redistributed; short quotations and cited still excerpts are third-party material outside that grant. See [NOTICE](NOTICE.md) and [source notes](source/README.md).

**No authority without evidence.**

Island Development Crew · Huntsville, Alabama
