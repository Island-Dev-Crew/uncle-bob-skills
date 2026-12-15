# Review of the complexity and mutation rules

On December 13, 2026, the [original register](../skills/measurement-humility/scripts/fixtures/pack-metrics.tsv) flagged two reviews due November 20. This review retains both defaults for the worked examples. Real projects still need local evidence to justify using either threshold. The [working register](../skills/measurement-humility/pack-metrics.tsv) sets their next review for March 13, 2027. The other three dates are unchanged.

## What a complexity score of six allows

Run these from the repository root.

```bash
python3 skills/crap-gate/scripts/crap-score.py --threshold 4 skills/crap-gate/scripts/fixtures/clean-under-ceiling.tsv
python3 skills/crap-gate/scripts/crap-score.py --threshold 6 skills/crap-gate/scripts/fixtures/clean-under-ceiling.tsv
python3 skills/crap-gate/scripts/crap-score.py --threshold 8 skills/crap-gate/scripts/fixtures/clean-under-ceiling.tsv
python3 skills/crap-gate/scripts/crap-score.py --threshold 6 skills/crap-gate/scripts/fixtures/dirty-over-ceiling.tsv
```

At 4, both functions fail. At 6 and 8 both pass. The dirty fixture catches `render_invoice` at 26.50. The useful surprise is `is_expired`, which scores exactly 6 with **zero coverage**. Keep 6 as the inclusive example boundary. A passing score alone cannot establish that the branches have tests. Pair it with [Coverage Gaming Audit](../skills/coverage-gaming-audit/SKILL.md) and inspect a changed behavior with [Mutant Hunt](../skills/mutant-hunt/SKILL.md).

## What a surviving mutant means

```bash
python3 skills/mutant-excusal-ledger/scripts/check-excusals.py skills/mutant-excusal-ledger/scripts/fixtures/survivors.txt skills/mutant-excusal-ledger/scripts/fixtures/dirty-excusals.md
python3 skills/mutant-excusal-ledger/scripts/check-excusals.py skills/mutant-excusal-ledger/scripts/fixtures/survivors.txt skills/mutant-excusal-ledger/scripts/fixtures/clean-excusals.md
```

The first run reports three problems. The second accepts three complete entries. An earlier green example called a new exception equivalent to a normal return. A caller can observe the difference. The revised example gives an invariant a reviewer can check against the source. The script checks record structure only.

Keep zero **unexplained** survivors on covered changed lines. Inspect the equivalence argument for each excusal. Flag any unfinished run as incomplete. No production defect rates or productivity measurements were available to justify changing these levels. Use [Threshold Port](../skills/threshold-port/SKILL.md) before retuning.

## Discovery description budget

The December 14, 2026 catalog review adds a sixth working metric. The general validator allows 60–1,024 characters. The published catalog uses 60–200 to reduce the text presented during discovery. The catalog self-test rejects an overlong description. A human still needs to check that a shortened description preserves the task and its limits. In particular, an earlier draft of Spec Mulch implied that an archive request would create an archive. The revised description promises advice on retention.

By February 19, 2027, compare the [routing exercises](working-with-agents.md#check-a-model-before-giving-it-more-access) with prior descriptions on the same harness. Reconsider the ceiling if it hides an important trigger or changes a report into an unauthorized repair. No model speed or routing gain has been measured.

## Repeat the review

```bash
python3 skills/measurement-humility/scripts/metric-register.py skills/measurement-humility/pack-metrics.tsv
```

Record what failed, what would change the decision and the date of the next review. The historical clock tests use frozen copies under `scripts/fixtures/`.
