# Monthly invoicing — example machine contract

Fictional project. This is the machine-readable portion of the monthly invoicing example. The project is in discovery, and paid renewal evidence is still missing.

```northstar-json
{
  "version": 1,
  "status": "draft",
  "stage": "pre-pmf",
  "job": "Freelancers deliver a correct invoice once per billing obligation.",
  "unit_cost": "Unknown until delivery and support records are reconciled.",
  "funding": "Proposed monthly subscription paid by the freelancer.",
  "value": {
    "id": "correct-invoices",
    "rule": "Count distinct account and invoice IDs delivered correctly in their billing month. Exclude previews, retries and voids.",
    "counter": "acceptance"
  },
  "economic": {
    "id": "cost-per-invoice",
    "rule": "Monthly attributable delivery, retry and support cost divided by correct invoices. Undefined at zero completions.",
    "counter": "cycle-return"
  },
  "supporting": [
    {
      "id": "acceptance",
      "rule": "First-pass accepted submissions / all submitted invoices in the billing month. Pause volume experiments if acceptance falls."
    },
    {
      "id": "cycle-return",
      "rule": "Accounts completing another correct invoice / accounts due in the next cycle. Investigate a decrease before adopting cost reductions."
    },
    {
      "id": "time-to-value",
      "rule": "Median elapsed time from first billing task to first correct invoice. Report eligible and unfinished accounts."
    }
  ],
  "non_goals": [
    {
      "decision": "Defer cosmetic invoice themes until correction rates improve.",
      "signals": [
        "invoice themes"
      ]
    }
  ],
  "tests": {
    "pivot": {
      "result": "pass",
      "reason": "A manual send and an API retry for the same acknowledged invoice represent one delivered obligation."
    },
    "economic_link": {
      "result": "unknown",
      "reason": "Test whether eligible accounts delivering correct invoices renew at the next billing cycle; segment by plan."
    },
    "anti_gaming": {
      "result": "pass",
      "reason": "Replayed sends count once. Lowering cost by dropping invoices must preserve acceptance and next-cycle return."
    }
  },
  "roles": {
    "founder": "Fund delivery only within the support budget; cost baseline is pending.",
    "product": "Reduce time to a correct invoice and check next-cycle return.",
    "engineering": "Prefer duplicate-safe delivery over invoice themes.",
    "user": "Receive an accurate invoice once, with visible delivery failures."
  }
}
```
