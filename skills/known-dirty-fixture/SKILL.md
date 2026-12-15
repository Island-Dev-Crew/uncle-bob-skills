---
name: known-dirty-fixture
description: Prove a new or inherited checker, validator, lint rule or CI gate fails on known-bad input and passes on good input. Use before trusting a green result.
---

# Known-Dirty Fixture: no gate is trusted until it has failed

The repo law demands evidence from a check that could have failed ([`CONTEXT.md`](../../CONTEXT.md)). This island turns that law on the checkers themselves. A gate is a loop the agent cannot exit until the tool consents: *"you must change the code until this tool says that it's okay"* (C4). The loop is only real if the tool can say no. A gate that has never gone red is an unfalsified claim wearing a uniform. It may be a checker. It may equally be `exit 0` with a logo.

The pressure is sharpest on *generated* gates. The pack's whole method is *"point your agents at them… and then build one for you"* (C23). But the moment an agent builds you a checker, that checker is unverified code like everything else the agent writes. It earns guard duty the same way any claim earns authority: by surviving a check that could have failed.

## The ritual

1. **Build the dirty fixture alongside the gate.** Write a minimal artifact that embodies exactly the violation class the gate exists to catch: the wrong name, the missing field, the smell, the forbidden dependency. Write it from the *rule*, before or while the gate is written. Then the fixture encodes what a violation is, independently of how the gate happens to detect one.
2. **RED.** Run the gate on the dirty fixture. Require its documented violation code and check the diagnostic for the intended rule. An input error, crash or interruption leaves the gate unverified. If the gate passes the dirty input, fix the gate and keep the fixture.
3. **GREEN.** Run the gate on the known-good fixture. Require a pass (exit 0). A gate that rejects known-good is a false-positive machine, and it trains everyone to ignore it.
4. **Keep both fixtures in the repo, beside the gate.** They are the gate's evidence and its regression bed; deleting them returns the gate to unverified.
5. **Re-run the pair on every gate change.** A modified gate is a new gate. When a new violation class appears, extend the dirty fixture first (watch it go red), then teach the gate.

Verify-fix-reverify loop: red check fails → fix the gate → re-run; green check fails → fix the gate (or a genuinely broken fixture) → re-run; repeat until the pair passes in one run.

## The pair is necessary, not sufficient

A red/green pair proves the gate *can* say no. It does not prove the gate cannot be *fooled*, because the fixture only ever tries the input its author already imagined. This pack learned that the expensive way. Gates that separated their own fixtures cleanly were still walked past by inputs those fixtures never tried: a binding check satisfied by a string sitting inside an `echo`; a regression that vanished because its path was spelled with a capital letter; a crash that exited with the code reserved for a real verdict.

So after the pair passes, spend a few minutes trying to break your own gate. These six classes account for every bypass found while building this pack, and they recur across languages and gate kinds.

1. **An error path wearing a verdict's exit code.** A crash, unreadable file, decode error, closed stdin, or overflow exits `1`. That is the code reserved for "real violation", so the caller records a verdict the gate never computed. Give every error path its own code (`2` for usage/IO/malformed) and prove it with a fixture.
2. **Key normalization.** The same entity under a different spelling misses its join and falls to whichever branch is lenient: letter case, Unicode NFC vs NFD (routine on macOS), `./` and `../` and `//`, absolute vs relative. Normalize through one documented key function, or refuse the variant outright. Never silently reroute it.
3. **Silent row drops.** A comment rule (`startswith("#")`) applied to a field whose legitimate value can begin with that character deletes data without a word. A dropped row is a false green.
4. **Unanchored matching.** A required marker satisfied by a superstring, by text inside a comment or a string literal, or by a one-token idiom swap. Anchor patterns end to end, match whole tokens, and escape anything interpolated into a regex.
5. **Prose broader than the check.** The body says "every", "always", "refuses", while the code handles a narrower case. Widen the code or narrow the sentence; a claim the implementation cannot back is laundering under the first law.
6. **Numeric edges.** A printed percentage rounded away from the integer basis the verdict used; an unbounded integer conversion that raises; `NaN` slipping past a `<= 0` guard and quietly disabling the rule.

Each hole you close this way earns a fixture of its own, so the next reader inherits a captured run instead of a warning.

## One command

[`scripts/prove-gate.sh`](scripts/prove-gate.sh) in `--strict` mode requires **1 for a violation** and **0 for a pass**. Use strict mode for new integrations. If your checker reserves a different code for violations, pass `--violation-code N` in place of `--strict`. Use an integer from 1 through 125 without leading zeros. Never map a code shared by errors and violations. For checkers with several violation codes use an adapter that distinguishes each one from errors.

```bash
<this-skill-dir>/scripts/prove-gate.sh <bad-fixture> <good-fixture> --strict -- <gate-command...>
# From this skill's directory, with the pack verification dependencies installed
./scripts/prove-gate.sh ../../scripts/fixtures/bad-island ../../scripts/fixtures/good-island --strict -- python3 ../../scripts/validate-island.py   # exit 0
```

**Compatibility with 2.2.** Omitting both options keeps the old exit codes. Missing fixtures return 1. Any nonzero status on the bad input followed by zero on the good input still returns 0, even when the first check crashed. The compatibility warning goes to stderr. The historical “ACCEPTED” text on stdout is retained for legacy parsers and cannot distinguish errors from true violations. Never use this result as release evidence. Upgrade existing invocations to an explicit mode after checking the checker’s documented statuses.

The wrapper executes a trusted checker with each fixture path as its final argument. Run the checker directly first to see the diagnostics. The wrapper suppresses them and compares statuses only.

| Strict wrapper exit | Meaning |
|---|---|
| 0 | The checker returned the configured violation code on bad input and 0 on good input. |
| 1 | The checker passed the bad input or rejected the good input. |
| 2 | No verdict. Check the command, fixtures, output stream and checker status. The wrapper stops on any checker exit outside 0 and the configured violation code, including 130 for interruption. |
| SIGINT | Interrupting the wrapper itself can terminate it by signal (usually reported as 130 by the shell). Discard the incomplete run. |

## Enforced vs advisory

- `enforced` — in explicit strict or mapped mode, only the documented violation on bad input followed by 0 on good input passes. Legacy mode preserves the weaker 2.2 exit contract.
- `enforced` — this island's own structure: the pack validator `../../scripts/validate-island.py` checks F1–F11 mechanically, exit-code gated.
- `advisory` — fixture *quality*: whether the dirty fixture truly embodies the violation class, whether it was written from the rule rather than from the gate's behavior, and whether the pair is re-run on every gate change. No hook wires the pair into CI today, so steps 1 and 5 rest on discipline until a later wave installs one.

### This gate's own red/green proof

The [fixtures](scripts/fixtures/) include a rubber stamp, a working checker and a checker that reports a fault. Run from this skill's directory.

```bash
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt --strict -- ./scripts/fixtures/dirty-gate.sh   # exit 1
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt --strict -- ./scripts/fixtures/clean-gate.sh   # exit 0
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt --strict -- bash scripts/fixtures/faulty-gate.sh   # exit 2
./scripts/prove-gate.sh scripts/fixtures/sample-good.txt scripts/fixtures/sample-bad.txt --strict -- bash scripts/fixtures/faulty-gate.sh   # exit 2
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-bad.txt --strict -- ./scripts/fixtures/clean-gate.sh   # exit 1
./scripts/prove-gate.sh scripts/fixtures/missing.txt scripts/fixtures/sample-good.txt --strict -- ./scripts/fixtures/clean-gate.sh   # exit 2
bash scripts/fixtures/clean-gate.sh scripts/fixtures/missing.txt   # exit 2
bash scripts/fixtures/clean-gate.sh   # exit 2
bash scripts/fixtures/clean-gate.sh scripts/fixtures/   # exit 2
bash scripts/fixtures/clean-gate.sh scripts/fixtures/sample-bad.txt   # exit 1
bash scripts/fixtures/clean-gate.sh scripts/fixtures/sample-good.txt   # exit 0
bash scripts/fixtures/code-seven.sh scripts/fixtures/missing.txt   # exit 2
bash scripts/fixtures/code-seven.sh   # exit 2
bash scripts/fixtures/code-seven.sh scripts/fixtures/   # exit 2
bash scripts/fixtures/code-seven.sh scripts/fixtures/sample-bad.txt   # exit 7
bash scripts/fixtures/code-seven.sh scripts/fixtures/sample-good.txt   # exit 0
bash scripts/fixtures/faulty-gate.sh scripts/fixtures/missing.txt   # exit 2
bash scripts/fixtures/faulty-gate.sh   # exit 2
bash scripts/fixtures/faulty-gate.sh scripts/fixtures/   # exit 2
bash scripts/fixtures/faulty-gate.sh scripts/fixtures/sample-bad.txt   # exit 2
bash scripts/fixtures/faulty-gate.sh scripts/fixtures/sample-good.txt   # exit 0
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt --strict -- bash scripts/fixtures/code-seven.sh   # exit 2
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt --violation-code 7 -- bash scripts/fixtures/code-seven.sh   # exit 0
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-bad.txt --violation-code 7 -- bash scripts/fixtures/code-seven.sh   # exit 1
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt --violation-code 7 -- bash scripts/fixtures/faulty-gate.sh   # exit 2
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt --violation-code 130 -- bash scripts/fixtures/code-seven.sh   # exit 2
```

`dirty-gate.sh` always passes. `clean-gate.sh` rejects the TODO marker. `faulty-gate.sh` returns 2 on that marker. The alternate checker returns 7 for a TODO. Strict checks require the matching code and correct fixture pair.

The following two tests pin the old interface for existing scripts. The first accepts a code without verifying its meaning. Never use that outcome to authorize a release.

```bash
./scripts/prove-gate.sh scripts/fixtures/sample-bad.txt scripts/fixtures/sample-good.txt -- bash scripts/fixtures/code-seven.sh   # exit 0
./scripts/prove-gate.sh scripts/fixtures/missing.txt scripts/fixtures/sample-good.txt -- ./scripts/fixtures/clean-gate.sh   # exit 1
```

## Construction proof

This island demonstrates its own discipline twice, both runs captured in its build session:

- The pack's `validate-island.py` was accepted only after failing 6 checks red (F4–F9, exit 1) on [`../../scripts/fixtures/bad-island`](../../scripts/fixtures/bad-island/SKILL.md) and passing green (12/12, exit 0) on [`../../scripts/fixtures/good-island`](../../scripts/fixtures/good-island/SKILL.md). Recompute it with the command block above.
- `prove-gate.sh` is itself a gate, so it took the ritual too: run against a gate that cannot fail (`true`), it went red (exit 1, "guards nothing"); run against `validate-island.py` on the pack fixture pair, it went green (exit 0, ACCEPTED).

## Boundaries

- This island owns gate *acceptance* only: the red/green ritual by which any checker earns the right to guard. *What* a gate checks (a CRAP threshold, a dependency fence, mutation kills) is each gate island's own concern; this island never opines on thresholds or rules.
- Ongoing empirical improvement of a skill is [`skill-tune`](../../COMPANION.md#skill-tune)'s seat. Acceptance happens once per gate version; tuning is a measured loop that starts after acceptance.

## Done when

- [ ] The dirty fixture and the good fixture both live in the repo, beside the gate.
- [ ] `prove-gate.sh <bad> <good> --strict -- <gate>` exits 0 in a single run.
- [ ] The exact pair command is written down where the gate lives, so anyone can recompute the acceptance instead of trusting it.

**No gate guards until it has failed — red on the dirty fixture, green on the clean one, both kept in the repo.**
