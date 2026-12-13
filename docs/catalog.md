# The 50-skill catalog

[Try one skill](getting-started.md) · [Install](../README.md#install-the-pack) · [Verify](../README.md#verify-the-pack) · [Evidence](README.md)

## Choose an outcome

[Start and ship](#start-and-ship) · [Quality gates](#quality-gates) · [Architecture and modularity](#architecture-and-modularity) · [Context and agent reliability](#context-and-agent-reliability) · [Economics and strategy](#economics-and-strategy) · [Learning and transfer](#learning-and-transfer)

Open a title for the full instructions. Choose the skill in your agent, give it the relevant files and adapt the quoted prompt. Set the scope before allowing changes.

**36 tool-backed skills** include a script. **14 playbooks** rely on judgment. Each skill explains which decisions still belong to you.

## Start and ship

### 01 · [Seat Relay](../skills/seat-relay/SKILL.md)

**Playbook** · Plan five specialist handoffs for one story, each with a fresh context.

> Plan the five handoffs for this story. Name what each person or agent needs to receive and what would send the story back.

### 02 · [Specifier Seat](../skills/specifier-seat/SKILL.md)

**Tool-backed** · Turn settled intent into a Gherkin acceptance spec and human-viewpoint QA procedure.

> Turn this settled requirement into a Gherkin feature and a QA walkthrough. Flag open decisions before drafting either.

### 03 · [QA Script Seat](../skills/qa-script-seat/SKILL.md)

**Tool-backed** · Turn a QA procedure into a deterministic, story-bound executable UI gate.

> Map each QA step to an observable UI assertion. Identify any step that lacks an expected result and list the runtime prerequisites.

### 16 · [Spec Mulch](../skills/spec-mulch/SKILL.md)

**Tool-backed** · Identify temporary plans after a merge and preserve the tests that define the behavior.

> List temporary plans that may have outlived their stories. Identify the standing tests and evidence to preserve. Leave files intact.

### 17 · [Story Cadence](../skills/story-cadence/SKILL.md)

**Playbook** · Use small batches and feedback instead of a large plan that decays during execution.

> Break this feature into the smallest useful first story and a follow-up. What feedback would change the second story?

### 35 · [Acceptance Surface Review](../skills/acceptance-surface-review/SKILL.md)

**Tool-backed** · Define what a human still reads when agents write the implementation.

> Given the risk tier I supplied, list the artifacts I should inspect before approving this change. Flag missing evidence.

### 42 · [Manageability Review](../skills/manageability-review/SKILL.md)

**Playbook** · Decide whether a reviewer can explain the change after one reading.

> Restate the control flow after one reading. Mark the first point where a reviewer has to reconstruct hidden state.

### 43 · [Egoless Fleet](../skills/egoless-fleet/SKILL.md)

**Tool-backed** · Replace bare approval with a review record of defects found or hypotheses falsified.

> Review this change and record each defect found or hypothesis ruled out. Cite the evidence behind every result.

### 44 · [Do It Twice](../skills/do-it-twice/SKILL.md)

**Tool-backed** · Prove one thin end-to-end pilot before parallel agent fan-out.

> Design a thin pilot through every stage of this workflow. What must we observe before expanding to parallel work?

[Back to outcomes](#choose-an-outcome)

## Quality gates

### 04 · [CRAP Gate](../skills/crap-gate/SKILL.md)

**Tool-backed** · Put a per-function ceiling on complexity weighted by test coverage.

> Score these functions using complexity and coverage. Show the breaches and call out what the coverage number cannot tell us.

### 05 · [Mutant Hunt](../skills/mutant-hunt/SKILL.md)

**Tool-backed** · Limit mutation testing to covered changes and report untested lines and survivors.

> Scope mutation testing to the covered lines in this diff. Report survivors, time limits and any lines left untested.

### 06 · [Mutant Excusal Ledger](../skills/mutant-excusal-ledger/SKILL.md)

**Tool-backed** · Require a written equivalence argument for every excused surviving mutant.

> Review these surviving mutants. Which have a defensible equivalence argument, and which need a test?

### 11 · [Threshold Port](../skills/threshold-port/SKILL.md)

**Playbook** · Keep the value of a human practice, drop its ritual, and retune the numeric gate by experiment.

> Design a one-variable experiment to retune this quality threshold for agent work. Name the baseline and rollback condition.

### 15 · [Known-Dirty Fixture](../skills/known-dirty-fixture/SKILL.md)

**Tool-backed** · Make a checker earn trust by failing on known-bad input and passing known-good input.

> Check whether this validator catches a known violation and accepts a valid case. Show both exit codes and flag execution errors.

### 23 · [Boy Scout Ratchet](../skills/boyscout-ratchet/SKILL.md)

**Tool-backed** · Ensure every touched file leaves measurably no worse than it arrived.

> Compare touched files with their baseline. Identify regressions separately from pre-existing debt.

### 24 · [Tests As Spec](../skills/tests-as-spec/SKILL.md)

**Tool-backed** · Write the suite as a teaching document for the next fresh-context agent.

> Read this test suite as a newcomer. Which behaviors are hard to infer? Suggest clearer test names and missing examples.

### 25 · [Gherkin Gate](../skills/gherkin-gate/SKILL.md)

**Tool-backed** · Bind red-before-green evidence to the acceptance feature's hash.

> Check the acceptance ledger against this feature file. Which scenarios lack a failing run followed by a passing run on the same spec?

### 32 · [Values Not Disciplines](../skills/values-not-disciplines/SKILL.md)

**Tool-backed** · Require each quality rule to name its measuring tool or admit it is advisory.

> List our quality rules. Which have a working check, which require judgment and which claim enforcement without evidence?

### 33 · [Gate Toolchain](../skills/gate-toolchain/SKILL.md)

**Tool-backed** · Select incremental CRAP and mutation tooling by implementation language.

> Choose incremental complexity and mutation tools for this language. Specify the inputs each tool needs from our build.

### 34 · [Coverage Gaming Audit](../skills/coverage-gaming-audit/SKILL.md)

**Tool-backed** · Find tests that execute code without asserting on it, then route them to mutation.

> Audit this Python suite for tests that run code without checking the outcome. Name the first mutation that could expose each gap.

### 45 · [Measurement Humility](../skills/measurement-humility/SKILL.md)

**Tool-backed** · Give every enforced metric a named failure mode and review date.

> Review our metrics register. How could each target distort behavior, and which reviews are due?

[Back to outcomes](#choose-an-outcome)

## Architecture and modularity

### 07 · [Dependency Fence](../skills/dependency-fence/SKILL.md)

**Tool-backed** · Check imports against allowed layer directions and identify the edges that cross a boundary.

> Check these imports against our layer rules. Show each illegal edge and suggest the smallest way to reverse or remove it.

### 12 · [Arch Lens](../skills/arch-lens/SKILL.md)

**Tool-backed** · Build a drill-down architecture viewer with dependencies and links to code.

> Show this repository as a map of modules and dependencies with links to code. Keep the view outside the repository.

### 13 · [Structure Interrogation](../skills/structure-interrogation/SKILL.md)

**Playbook** · Extract the agent's model of what it built so a human can correct the partition.

> Explain how this change partitions the system. Identify assumptions about ownership that a human needs to confirm.

### 21 · [Stability Order](../skills/stability-order/SKILL.md)

**Tool-backed** · Compute instability, abstractness, and distance from the main sequence.

> Calculate instability, abstractness and distance for these components. Explain which dependency directions need review.

### 22 · [Component Cohesion](../skills/component-cohesion/SKILL.md)

**Tool-backed** · Group code by reuse, release and reasons to change within a single context window.

> Assess this component against reuse, change and release boundaries. Explain the tradeoff and whether it fits one agent context.

### 26 · [Interface Budget](../skills/interface-budget/SKILL.md)

**Tool-backed** · Measure the context cost of reading implementation details beyond an interface.

> Review the task log for implementation files read beyond the public API. Show the context cost and missing justifications.

### 27 · [Comment as Spec](../skills/comment-as-spec/SKILL.md)

**Tool-backed** · Treat interface comments as the machine-readable specification an agent acts from.

> Review these API comments for missing obligations and implementation details callers should never need to know.

### 28 · [Leak Scan](../skills/leak-scan/SKILL.md)

**Tool-backed** · Detect one design decision expressed in multiple modules.

> Find decisions encoded in multiple modules. Distinguish shared knowledge from coincidentally equal constants.

### 29 · [Define Errors Out](../skills/define-errors-out/SKILL.md)

**Tool-backed** · Remove error cases by redesigning the API instead of adding another handler.

> Identify error cases this API could make impossible. Propose a boundary change and explain what callers would lose.

### 30 · [Tornado Detector](../skills/tornado-detector/SKILL.md)

**Tool-backed** · Catch change amplification through the files-touched-per-change trend.

> Chart how many files each change touches over time. Which changes suggest rising coordination costs?

### 37 · [Parnas Partition](../skills/parnas-partition/SKILL.md)

**Tool-backed** · Reject a module boundary that cannot name the design decision it hides.

> Name the design decision each module hides. Which boundaries would force unrelated modules to change together?

### 38 · [Coupling Budget](../skills/coupling-budget/SKILL.md)

**Tool-backed** · Charge every new cross-module edge against a declared budget and reason.

> Compare dependencies before and after this change. List the new edges, missing reasons and any budget overrun separately.

[Back to outcomes](#choose-an-outcome)

## Context and agent reliability

### 08 · [Steering Audit](../skills/steering-audit/SKILL.md)

**Tool-backed** · Separate generative prompt guidance from checkable rules that belong in gates.

> Review our AGENTS.md. Which rules need human judgment and which could a tool check? Return a migration plan without editing files.

### 09 · [Priority Zone](../skills/priority-zone/SKILL.md)

**Tool-backed** · Protect the head of context with a size budget and placement lint.

> Check the size and placement of instructions in this prompt. Show which essential rules a reader encounters too late.

### 10 · [Trajectory Hygiene](../skills/trajectory-hygiene/SKILL.md)

**Playbook** · Make the mid-session kill-or-continue call before contamination compounds.

> Review this session for stale assumptions. Should we continue or restart? Identify the evidence worth carrying forward.

### 18 · [Thrash Watch](../skills/thrash-watch/SKILL.md)

**Playbook** · Recognize circling, breakage chains, and give-up signatures, then choose an intervention.

> Trace where this session started repeating fixes or breaking earlier work. Recommend the next intervention with evidence.

### 36 · [Instruction Density Cap](../skills/instruction-density-cap/SKILL.md)

**Tool-backed** · Put a countable ceiling on simultaneous directives in one prompt.

> Count simultaneous directives in this prompt and compare them to the selected model budget. Suggest where to split the task.

### 46 · [Plan Decay Detector](../skills/plan-decay-detector/SKILL.md)

**Tool-backed** · Report when the plan's stated assumptions stop matching the repository.

> Check this plan against the current tree. List the first assumptions that no longer hold and where we should pause.

[Back to outcomes](#choose-an-outcome)

## Economics and strategy

### 19 · [Margin Ledger](../skills/margin-ledger/SKILL.md)

**Tool-backed** · Track whether a gate stack preserves the agent's speed advantage over a human baseline.

> Compare time per story against our human baseline. Which checks consume the largest share of the time saved?

### 31 · [Strategic Ledger](../skills/strategic-ledger/SKILL.md)

**Tool-backed** · Track time spent shipping behavior and improving the structure of the code.

> Audit our split between feature delivery and structural improvements. Show which refactoring claims lack before-and-after measures.

### 39 · [Conceptual Integrity Owner](../skills/conceptual-integrity-owner/SKILL.md)

**Playbook** · Keep one named human accountable for the system's design.

> Draft a decision record for this design change. Identify the human owner, alternatives and sign-off still needed.

### 40 · [Mythical Agent Month](../skills/mythical-agent-month/SKILL.md)

**Tool-backed** · Size a fleet before communication paths consume the value of parallel work.

> Estimate when adding another agent costs more coordination than it saves. Separate serial work from parallel work.

### 41 · [No Silver Bullet Triage](../skills/no-silver-bullet-triage/SKILL.md)

**Playbook** · Route accidental complexity to agents and essential meaning to a human decision.

> Separate implementation friction from decisions about what this product should mean. Name the decisions that need a human.

### 47 · [Change Cost Probe](../skills/change-cost-probe/SKILL.md)

**Tool-backed** · Measure minutes or tokens per story and gate a rising cost-of-change trend.

> Compare minutes or tokens per finished story over time. Show whether similar changes are getting more expensive.

[Back to outcomes](#choose-an-outcome)

## Learning and transfer

### 14 · [Essence Pointer](../skills/essence-pointer/SKILL.md)

**Playbook** · Define an implementation by a working example and test it for behavioral parity.

> Use this working example to define observable behavior and a parity test plan for our own implementation.

### 20 · [Boredom Dividend](../skills/boredom-dividend/SKILL.md)

**Playbook** · Revive valuable practices humans abandoned only because they were tedious.

> Find a valuable check we stopped doing because it was tedious. Sketch one small automation and a fixture that could disprove it.

### 48 · [Human Subagent](../skills/human-subagent/SKILL.md)

**Playbook** · Give a junior developer the same brief and checks used to evaluate an agent.

> Design a practice assignment for a junior developer using the same brief and quality checks as the agent. Separate coaching from scoring.

### 49 · [Strategy Shelf](../skills/strategy-shelf/SKILL.md)

**Playbook** · Read the old engineering canon through the lens of agent-directed work.

> Choose one classic engineering reading for this design problem. Give me a question to take back to the code.

### 50 · [Abstraction Ladder](../skills/abstraction-ladder/SKILL.md)

**Playbook** · Test which fundamentals survive when the next abstraction rung reprices labor.

> Identify the layer beneath this tool that I need to understand. Design a small exercise to test that understanding.

[Back to outcomes](#choose-an-outcome)

Numbers follow the [original roster](02-ROSTER-50.md). [How to update this catalog](../CONTRIBUTING.md#catalog).

<!-- Generated by scripts/check-catalog.py from the roster and agents/openai.yaml files. -->
