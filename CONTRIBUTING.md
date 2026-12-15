# Contributing to Uncle Bob Skills

[Try a checker](docs/getting-started.md) · [Catalog](docs/catalog.md) · [Report a sensitive issue](SECURITY.md)

The most useful contribution starts with a behavior someone can reproduce. Name the affected skill and revision, show what you expected and what happened, then keep the smallest example that exposed the difference.

## Before editing

Read the affected `SKILL.md`, the [pack principles](CONTEXT.md) and the [companion boundaries](COMPANION.md). Keep enforced behavior separate from judgment. Preserve skill names and historical numbers. Discuss changes to the roster, exit codes or supported environments with maintainers before relying on them.

## Catalog

Edit the skill’s `agents/openai.yaml` to change its display name, short description or starter prompt. The prompt starts with `Use $skill-name. ` and describes a concrete task. The generator takes numbers from the historical roster, groups from its own table and tool status from top-level Python or shell scripts. Keep the prompts usable with the skill’s actual inputs.

Keep the `SKILL.md` discovery description to 60–200 printable characters. Name the task, when it applies and any important limits on action. Leave procedures in the body. The catalog checker applies this narrower budget to the published pack. The general island validator still accepts descriptions up to 1,024 characters.

After installing the [pinned dependencies](requirements.txt), run these commands from the root.

```bash
python3 scripts/check-catalog.py --write
python3 scripts/check-catalog.py
python3 scripts/self-test-catalog.py
python3 scripts/self-test-find-skill.py
git diff --check
```

Review the rendered catalog and its links. The checker detects stale output, missing skills and misdirected prompts. The finder tests cover number and name lookups, ambiguous queries, malformed entries and broken output streams. A person still needs to judge the wording. [Try a routing exercise](docs/working-with-agents.md#check-a-model-before-giving-it-more-access) before claiming model compatibility.

Use a POSIX environment for catalog regeneration. The writer sets file modes through `os.fchmod` before publishing the catalog.

## Changing a checker

Show the original defect, the failing test, the corrected result and a nearby case that should stay unchanged. Keep usage and input errors separate from real verdicts. Test missing, malformed and unreadable inputs where they matter. Read the diagnostics as well as the exit codes.

The unqualified `prove-gate.sh` interface exists for 2.2 compatibility only. Its old statuses and stdout conflate failures and violations. It warns on stderr. Keep compatibility tests separate from proof of checker behavior. All new and existing pack acceptance examples must use `--strict` or an explicit `--violation-code N` with a checker whose violation status is unambiguous. The legacy interface grants no authority to ship.

Run the [pack checks](README.md#verify-the-pack) in a trusted disposable clone. Inspect proof commands before running them. Never give an unreviewed contribution your credentials or production workspace. The link checker reads committed files. A content change will initially differ from the release digest. Keep the previous release intact and let the maintainer generate the next manifest after reviewing committed content.

## Checker regression suites

```bash
PYTHONIOENCODING=utf-8 python3 scripts/self-test-validate-island.py
PYTHONIOENCODING=utf-8 python3 scripts/fixtures/lane-breaches/check-regressions.py
PYTHONIOENCODING=utf-8 python3 scripts/fixtures/proof-grammar-island/check-parser-regressions.py
PYTHONIOENCODING=utf-8 python3 scripts/fixtures/proof-grammar-island/check-host-independent.py
PYTHONIOENCODING=utf-8 python3 scripts/fixtures/verdict-flip-island/check-nested-substitution.py
PYTHONIOENCODING=utf-8 python3 scripts/self-test-link-check.py
PYTHONIOENCODING=utf-8 python3 scripts/self-test-verify-release.py
PYTHONIOENCODING=utf-8 python3 skills/mutant-hunt/scripts/fixtures/check-readonly.py
PYTHONIOENCODING=utf-8 python3 skills/steering-audit/scripts/self-test-readonly-probe.py
```

## Pull request

Include the base revision, affected skills, observed failures, checks run and remaining gaps. Name the operating system, interpreter and harness you actually tried. Use synthetic examples and remove private paths or tokens. Preserve licensing and attribution under [NOTICE](NOTICE.md). Release approval is a separate maintainer decision.
