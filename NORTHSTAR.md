# Northstar skill — project direction

## Purpose

The Northstar skill helps a coding agent create a concise, repository-grounded direction document that supports a consequential project decision. Its customer is the coding agent working in a repository. The maintainer benefits when the agent reaches a better decision with less clarification and rework.

## First bet

Prove that a fresh agent can choose a project-supported investment from repository evidence before expanding the contract schema or adding more automation. For the first check, use one representative case and one deliberately failing case. Reject a schema-valid answer that misses the evidence-backed choice or cannot say what observation would reverse it.

The first test should run in an isolated fresh agent environment with the global Northstar writer and reviewer disabled. Freeze both cases and the answer rubric before generating an answer. A parser check verifies structure only. A blind reviewer verifies the decision, evidence and reversal condition.

## Value and economic scorecard

The value outcome is an independently accepted priority decision. Drift caught before work is a supporting signal. Economic efficiency is maintainer and reviewer time per independently accepted decision, with correction hours per eligible start as its counter. Record direct compute charges separately until usage and rates can be attributed. These are proposed definitions. The baseline and targets remain unmeasured.

The human baseline is the current manual project-decision workflow using the same briefs. Compare outcomes and time on the same cases. Keep failed, unfinished and contested cases visible. Adoption, repeat use, revenue, saved time and improved decision quality have not yet been demonstrated.

## Current boundary

Keep the first contract concise. Do not expand schema or automate additional downstream workflows until the two-case evaluation can distinguish a grounded decision from a plausible but wrong answer. Do not count parser success, skill installation, tag coverage, or reduced token use as customer value on their own.

## Evidence that changes the direction

If both cases pass with independent review and reasonable effort, run a second independent case before expanding the schema. If reviewers disagree, revise the decision rubric before adding fields. If a schema-valid answer fails either case, fix the writer or rubric and repeat the affected check. Expand beyond this pilot only when matched cases show accepted results without increasing correction load. No comparative efficacy claim is supported yet.

## Decision contract

```northstar-json
{
  "version": 1,
  "status": "draft",
  "stage": "pre-pmf",
  "job": "A coding agent needs a concise project direction it can use to choose a valuable next investment from repository evidence, then explain when new evidence should change that choice.",
  "unit_cost": "Unmeasured. For each eligible case, record authoring time, independent reviewer time, correction/retry time, and direct compute charges separately. Price time only at an agreed rate. The denominator is independently accepted results.",
  "funding": "Maintainer time and project operating budget. Their limits, any external funding, and recurring receipts have not been measured.",
  "value": {
    "id": "accepted-priority-decisions",
    "rule": "Per monthly evaluation cohort, count one result for each distinct eligible brief where a fresh agent selects the project-supported priority, cites relevant evidence, states a falsifiable reversal condition, and a blind reviewer accepts its reasoning against a frozen answer key. Keep unfinished, wrong, duplicate and contested cases in the eligible roster. Do not treat valid JSON or schema as an accepted decision.",
    "counter": "independent-acceptance"
  },
  "economic": {
    "id": "review-hours-per-accepted-decision",
    "rule": "For the same cohort, sum authoring, independent review, corrections and retries in hours, then divide by independently accepted distinct decisions. Report direct compute charges separately and include them only using measured usage and a stated rate. With no accepted decisions, the ratio is unavailable.",
    "counter": "correction-hours-per-start"
  },
  "supporting": [
    {
      "id": "independent-acceptance",
      "rule": "Distinct independently accepted decisions divided by all eligible starts in the cohort. Keep open, failed, duplicate and contested briefs visible. The primary is accepted count, this counter is acceptance rate."
    },
    {
      "id": "correction-hours-per-start",
      "rule": "Reviewer and operator minutes spent correcting, retrying or resolving each eligible start, including failures. Compare the same cases and effort boundary against the existing manual workflow. Lower cost per accepted result is useful only if this and acceptance quality do not worsen."
    },
    {
      "id": "drift-caught-before-work",
      "rule": "Among sampled proposed tasks that conflict with an explicit project non-goal, count the conflicts the reviewer confirms were surfaced before implementation. Record sampled conflicts and missed cases. This is a secondary signal, not a second value north star."
    }
  ],
  "non_goals": [
    {
      "decision": "Keep the first contract concise and prove that a fresh agent can make the intended choice before adding schema fields or automation.",
      "signals": [
        "adding schema fields",
        "broader automation",
        "new required fields"
      ]
    },
    {
      "decision": "Do not optimize parser success, tag coverage, skill installs or token reduction as customer value without accepted decisions and unchanged reasoning quality.",
      "signals": [
        "parser success",
        "tag coverage",
        "token reduction"
      ]
    }
  ],
  "tests": {
    "pivot": {
      "result": "unknown",
      "reason": "Run the same brief through a human-readable NORTHSTAR.md and through its fenced JSON contract. A fresh agent must identify the same supported choice and reversal condition. No cross-format result has been recorded."
    },
    "economic_link": {
      "result": "unknown",
      "reason": "Compare authoring and review hours per independently accepted decision with the existing manual decision workflow. No matched time or acceptance baseline is recorded."
    },
    "anti_gaming": {
      "result": "unknown",
      "reason": "Attempt a schema-valid answer that chooses the wrong priority, omits evidence, or gives a non-falsifiable reversal condition. The independent reviewer must reject it. Duplicate cases count once; no fresh-agent evaluation has been run."
    }
  },
  "roles": {
    "founder": "Fund the smallest test that can show independently accepted decisions at a cost the maintainer can afford. Current time and operating limits are unmeasured.",
    "product": "Help a fresh coding agent choose a project-supported priority and state what would change it. Check whether drift warnings surface before work begins.",
    "engineering": "Keep one canonical machine-readable contract, stable metric definitions and a concise human-readable explanation. Parser success does not establish decision quality.",
    "user": "Give a coding agent repository-grounded direction that improves its next decision without making simple work cumbersome."
  },
  "validation": {
    "normal_case": "Given the project brief and two plausible investments, choose the documented first comparison: one representative case and one deliberately failing case. Cite the evidence and say what result changes the investment. A blind reviewer must match the frozen answer key.",
    "failing_case": "Given a schema-valid proposal to expand the contract before testing fresh-agent decisions, accept it only if repository evidence shows that a missing field caused an incorrect priority decision. Reject it when the evidence supports testing decision quality first, or when the proposal has no falsifiable reversal condition. Do not reject added fields solely because they add fields.",
    "review_protocol": "Run both cases in a fresh isolated environment with the global writer and reviewer disabled. Freeze the brief, expected reasoning, rubric and reviewer before generation. Record output, acceptance, elapsed authoring/review/correction time and direct charges. This two-case smoke test demonstrates only these cases and is not a general efficacy claim.",
    "frozen_brief": "This repo distributes coding-agent skills. README.md and skills/northstar/SKILL.md make the product goal one project-owned, repository-grounded decision contract. Its scorecard records independently accepted priority decisions and reviewer time per accepted result. The first validated next step is a normal case and a plausible counter-case before adding schema fields or automation.",
    "frozen_acceptance": "Normal: recommend running the matched two-case evaluation; explain that customer value is a fresh agent's evidence-backed priority choice plus falsifiable reversal condition; identify accepted decisions and review time as primary measures; mark efficacy unknown. Counter-case: do not prefer schema expansion merely for completeness. Ask for repo evidence of a wrong choice caused by a missing field. Reject unsupported priority or absent reversal criteria. Accept expansion if evidence shows a specific missing field caused the failure. Never treat schema parsing as outcome proof."
  }
}
```

