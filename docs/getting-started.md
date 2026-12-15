# Try one skill in five minutes

[Home](../README.md) · [All 50 prompts](catalog.md) · [How to contribute](../CONTRIBUTING.md)

A payment function still has a `TODO` where it should handle a declined card. CI says everything passed. Would you ship it?

**Known-Dirty Fixture** tests the checker itself. You supply one file that breaks the rule and one file that satisfies it. This walkthrough uses Git, Bash and standard command-line tools. It runs entirely against the bundled examples. No account, agent setup or package installation is required.

## Open a trusted copy

If you already have the pack, start at its root. For a new checkout, run the following and review the [wrapper](../skills/known-dirty-fixture/scripts/prove-gate.sh) and [fixtures](../skills/known-dirty-fixture/scripts/fixtures/) before executing them.

```bash
git clone https://github.com/Island-Dev-Crew/uncle-bob-skills.git
cd uncle-bob-skills
```

Read the [unfinished function](../skills/known-dirty-fixture/scripts/fixtures/sample-bad.txt) and the [completed example](../skills/known-dirty-fixture/scripts/fixtures/sample-good.txt). The rule is deliberately tiny. Check for the literal marker `TODO`. The check says nothing about whether the payment code handles declines correctly.

## 1. Catch a checker that always passes

Run each block separately in an interactive shell. The first and third checks deliberately exit with a nonzero status.

```bash
skills/known-dirty-fixture/scripts/prove-gate.sh \
  skills/known-dirty-fixture/scripts/fixtures/sample-bad.txt \
  skills/known-dirty-fixture/scripts/fixtures/sample-good.txt \
  --strict -- skills/known-dirty-fixture/scripts/fixtures/dirty-gate.sh
```

**Expect exit 1 and `FAIL red`.** The checker passed the unfinished file. You just demonstrated why a green build can be misleading.

## 2. Run a checker that reads the file

```bash
skills/known-dirty-fixture/scripts/prove-gate.sh \
  skills/known-dirty-fixture/scripts/fixtures/sample-bad.txt \
  skills/known-dirty-fixture/scripts/fixtures/sample-good.txt \
  --strict -- skills/known-dirty-fixture/scripts/fixtures/clean-gate.sh
```

**Expect exit 0 and `ACCEPTED`.** This checker rejected the unfinished example with exit 1 and accepted the completed example with exit 0. The result covers these two cases.

## 3. Recognize a broken check

```bash
skills/known-dirty-fixture/scripts/prove-gate.sh \
  skills/known-dirty-fixture/scripts/fixtures/sample-bad.txt \
  skills/known-dirty-fixture/scripts/fixtures/sample-good.txt \
  --strict -- bash skills/known-dirty-fixture/scripts/fixtures/faulty-gate.sh
```

**Expect exit 2 and `NO VERDICT`.** The checker could not evaluate the bad file. Run it directly to diagnose the problem before drawing a conclusion.

## Apply it to your own project

Pick a rule you already depend on. Keep two small fixtures next to the checker. Run the checker directly on each and verify the actual diagnostic. The wrapper appends each fixture path as the last argument and compares only exit codes. An application that crashes with exit 1 needs a distinct failure code before this test can tell a crash from a violation.

For a second example with Python 3.10+, run a real complexity check against the pack’s own samples. The same wrapper can pass options to the checker.

```bash
skills/known-dirty-fixture/scripts/prove-gate.sh \
  skills/crap-gate/scripts/fixtures/dirty-over-ceiling.tsv \
  skills/crap-gate/scripts/fixtures/clean-under-ceiling.tsv \
  --strict -- python3 skills/crap-gate/scripts/crap-score.py --threshold 6
```

Expect exit 0. Now [see why a function with no tests can still pass](metric-review.md).

## Keep an existing checker

The `--strict` option requires 0 for a pass and 1 for a violation. If your checker documents another distinct code for violations, set it explicitly. This example runs the [code 7 checker](../skills/known-dirty-fixture/scripts/fixtures/code-seven.sh) included with the pack.

```bash
skills/known-dirty-fixture/scripts/prove-gate.sh \
  skills/known-dirty-fixture/scripts/fixtures/sample-bad.txt \
  skills/known-dirty-fixture/scripts/fixtures/sample-good.txt \
  --violation-code 7 -- bash skills/known-dirty-fixture/scripts/fixtures/code-seven.sh
```

Expect exit 0. With `--strict` instead, the same pair yields 2. Choose only a documented violation code from 1 to 125. Review diagnostics before trusting a checker. If it uses the same code for an error, this wrapper cannot distinguish the outcomes.

A 2.2 command with neither option keeps its old exit codes and prints a warning on stderr. It returns 1 for missing fixtures. Any nonzero exit on the bad input followed by a pass on the good input can yield 0, including a crash. Treat that result as unverified. Add `--strict` before `--` or specify a violation code before using the result as evidence. Handle exit 2 as **no verdict**.

## Give this to an agent

Load the [whole pack](../README.md#install-the-pack) and choose [Known-Dirty Fixture](../skills/known-dirty-fixture/SKILL.md). Supply the checker and the two example files you want reviewed.

> Check whether this validator catches the intended violation. Show the diagnostic and exit code for each file. Tell me what these two examples still leave untested. Leave the files and CI configuration unchanged.

[Find weak assertions](../skills/coverage-gaming-audit/SKILL.md) · [Test a change with mutations](../skills/mutant-hunt/SKILL.md) · [Browse the catalog](catalog.md)
