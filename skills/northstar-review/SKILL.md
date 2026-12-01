---
name: northstar-review
description: Audit recent commits, specs, issues, and pull requests against an existing Northstar contract. Use for a weekly drift review or to check whether a proposed task actually serves its declared lever.
---

# Review alignment

Read the project's canonical NORTHSTAR.md and its non-goals. From the project root run `python .northstar/contract.py audit NORTHSTAR.md --days 7`. Pass individual specs with repeated `--spec PATH` and issue/PR exports with `--items FILE` (JSON array of title, body and number or URL). The writer's bundled contract tool can also run directly. State the time window, branches and records available. The weekly GitHub workflow covers default-branch changes and recently updated issues/PRs. An empty report with partial inputs does not establish alignment.

Treat each tag as a claim. Inspect the material change, task rationale or acceptance test and identify the affected qualifying event, cost component or protected counter. Check the entire set when feasible, including tagged work without keyword hits. Matching words may describe removing a deferred feature. An untagged correctness fix may serve a quality counter. Distinguish missing tag, unknown lever, justified exception, material conflict, supported alignment and insufficient evidence. Cite the commit/file or item and the exact contract rule. Escalate a genuine conflict for amendment or deferral. Leave the backlog, commits and contract untouched.

Report flagged items first with evidence, a recommended action, and any coverage gap. Report runtime tokens and development tokens separately only where usage, period, attribution and verified outcome counts are available.
