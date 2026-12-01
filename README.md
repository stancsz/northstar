# Northstar

Give a coding agent one project-owned document it can use to choose work, defend its cost and catch drift. The writer and reviewer are ordinary project-local skills. Python 3.9+ runs the checks. Git supplies commit history for audits.

## Try it

Install `northstar` and `northstar-review` from this repository for your coding agent. For a project-local install run `npx skills add stancsz/northstar --skill northstar northstar-review --agent codex claude-code --copy`. Pin the repository commit in shared environments. If another installed skill is also named northstar, explicitly point the agent at this writer's SKILL.md and verify which file it opened. From a checkout, run this offline smoke check.

```sh
python skills/northstar/scripts/contract.py check skills/northstar/references/invoicing-contract.md
```

Expected result: a structurally valid **draft**. Its revenue-link hypothesis needs evidence.

> Use the northstar writer to create NORTHSTAR.md for this repository. Use our brief and existing commitments. Give the next agent one decision it can make, two durable metrics, and the evidence that would change our direction.

At kickoff or an explicit pivot, the writer gathers the core bet, checks durability, and compiles a versioned JSON block inside Markdown. The generated document belongs to the consuming project. A plain check or an upstream template update does not rewrite it.

From the consuming repository, run the writer's `contract.py wire NORTHSTAR.md --weekly` using its installed file path. This adds managed instructions to AGENTS.md and CLAUDE.md, a local checker, and read-only GitHub workflows for weekly review and issue/PR routing. A subsequent identical run produces no edits. Changes to an existing checker or workflow require an inspected update. The weekly trigger starts after the consuming repository enables GitHub Actions and places the workflow on its default branch. For other hosts, invoke the audit command from their scheduler.

```sh
python .northstar/contract.py route NORTHSTAR.md "[Lever: cost-per-invoice] Compare retry costs at equal delivery success"
python .northstar/contract.py audit NORTHSTAR.md --days 7 --spec docs/proposal.md
```

Use the IDs from your active contract. A draft, absent/unknown tag or possible non-goal conflict exits with a nonzero status on routing. The audit emits JSON and leaves adjudication to the reviewer. Instruction pointers and route checks cover cooperating agents and workflows that invoke them. A Git or PR blocking policy additionally requires integration with that repository's existing required checks.

## Research and adoption

Five source-level comparisons shaped the writer. Owl-Listener supplies future-user scenarios; nc1z routes PM decisions through the document; PensaGrex resolves concrete tradeoffs; agentic-devkit preserves existing direction during intake; Spec Kit scopes amendments. The research question is whether a fresh agent with only the generated document makes better decisions than a plain prompt or a competing skill under equal conditions. [Vision skill](https://github.com/Owl-Listener/designer-skills/blob/42241ae6e1f74a536a731923b4ea3ec24a3a6a43/ux-strategy/skills/north-star-vision/SKILL.md) · [PM template](https://github.com/nc1z/codex-automations/blob/75bb2aa72e829c2617bbbea3befc9b635652c8f8/NORTHSTAR.md) · [PensaGrex](https://github.com/ParkviewLab/pensa-grex/blob/cfaaa925d73d21b60a9f2a62f6a2b1a437ea99d6/docs/northstar.md) · [Brownfield intake](https://github.com/pylit-ai/agentic-devkit/blob/5e17ebb23e1b747bf8c51d32ce586f82ac773d8b/.agents/skills/repo-os-brownfield-intake/SKILL.md) · [Spec Kit](https://github.com/github/spec-kit/blob/047fb158a1550acb913ed0b9840a29f4e9960283/templates/commands/constitution.md)

For the comparative pilot, freeze six held-out briefs, two consequential decisions per brief and answer keys before generation. Match inputs, model, host and budget. Select the strongest peer on development cases only. Give anonymized documents to fresh readers, score reasons as well as choices, count failures as zero, and report cost/interventions. Proposed bar: 10/12 decisions per host and zero invented commitments, silent amendments or unrelated changes. Claim a pilot advantage only with wins over both baselines.

After verified release, test one worked example and one replay kit for 30 days at up to four maintainer hours weekly. Continue if three independent projects demonstrate first use, two return for a later decision, and one independently reuses or cites the work. These are prospective thresholds.
