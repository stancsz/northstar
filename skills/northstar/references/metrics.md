# Choose a metric another agent can reproduce

Use one value primary, one economic primary, and two or three supporting metrics in total. Count counter-metrics within that limit. Each primary must name a supporting counter and the decision it protects. A supporting metric may protect both if it detects both failure modes. Put all additional diagnostics off the main scorecard. Report counts alongside rates and unknown inputs alongside estimates.

## The two durable layers

Choose the unit of customer progress and its natural observation window. Specify the actor, qualifying event, identity/deduplication rule, exclusions, data source, and denominator when applicable. Candidate value measures include distinct completed jobs, paying accounts completing a qualifying job in-period, and the share of an eligible starting cohort that returns to complete the job. A paid but inactive seat does not qualify as a paying active account. Measure retention only when the cohort has had an opportunity to return.

Choose one economic constraint that affects the project's next decision:

- Contribution per active user or completed job = (attributable revenue minus direct variable costs) / qualifying users or jobs in the same window. Include fees, refunds on a consistent basis, inference, delivery and attributable support. Allocate retries and failures to the workload. For publicly funded, internal, or pre-revenue work, cost per successful job against its funding limit is often observable sooner.
- Burn multiple = net cash burned from operations / net new ARR for the same period. Use only for a recurring-revenue business with positive net new ARR. If ARR is flat or shrinking, report the components and mark the ratio unavailable for this decision. Negative operating burn indicates cash generation in that period. Inferring profitability or default-alive status requires separate evidence.
- Net revenue retention = ending recurring revenue of the opening cohort / its opening recurring revenue. Exclude newly acquired accounts; account for expansion, downgrades and churn. Zero opening revenue gives an undefined ratio. NRR measures retained revenue, so check cost to serve separately when using it as the economic primary.

## Choose supporting metrics by the question they answer

| Candidate | Reproducible definition and what can mislead |
| --- | --- |
| Time to first value | From first eligible start (signup, install, or task request) to first verified core outcome. Report median and completion coverage so abandoning slow users cannot improve the result unnoticed. Protect later retention at the job's natural cadence. |
| Sean Ellis PMF survey | Very-disappointed responses / valid responses from a defined cohort that experienced core value. Record invited, responded, segment and collection date. About 40% is a practitioner benchmark. Check behavioral retention and response bias before interpreting pull. |
| Natural frequency alignment | Among accounts due for another occurrence of the job, fraction completing it within the expected window. Choose cadence from the customer situation. For annual filing, daily inactivity says little. |
| CAC payback | First period when cumulative attributable gross profit for an acquisition cohort covers its acquisition spend. Where monthly contribution is stable, CAC per acquired account / monthly gross profit per acquired account estimates months. Record sales/marketing labor and churn assumptions. Upfront collection changes cash timing; a three-month target is a proposed constraint where justified. |
| Organic/referral share | Pick either attributed new paying accounts / all new paying accounts or attributed new revenue / all new revenue. Name channel rules, attribution window and unknown bucket. A rising share can follow a fall in paid acquisition; inspect absolute amounts. |
| Revenue per builder | Same-period ARR / builder FTEs, or period revenue / average employee FTEs. Declare the basis and treatment of contractors. Compare with quality and support load before crediting automation. |
| Idea-to-signal cycle time | Time from recorded hypothesis to a prespecified decision-quality result. Count open and inconclusive experiments alongside completed ones. More small experiments alone can hide weak learning. |
| Support load per 100 active accounts | 100 × eligible tickets, intervention hours, or incidents / distinct active accounts in the same period. Choose one numerator, deduplicate and define severity. A closed support channel can hide problems. |

Common pairs: completed jobs → independent output acceptance; paying active accounts → refunds and early churn; faster activation → next-eligible-cycle retention (week two when that is the natural cadence); contribution margin → core task success at unchanged quality. If refunds and churn are both on the main dashboard they consume two slots. Keep extra diagnostics in a secondary view.

## Three durability checks

1. **Pivot.** Restate the qualifying event for manual delivery, a web UI, and an API/CLI agent. Give a fixture that yields the same count through all three. When the actual customer job changes, amend the definition explicitly, preserve the old series, and record the effective boundary or a validated crosswalk.
2. **Economic link.** Specify how more qualified value could affect collection, renewal, expansion, or continued funding, the lag and cohort, and what observation would falsify that link. Under flat-rate pricing, doubled usage need not double current cash. For internal research use demonstrated avoided work or funded capacity; keep an untested link labeled as a hypothesis.
3. **Gaming.** Try retries, duplicate delivery, refunds, degraded output, discarded slow users, or a cheaper weak model. Name which counter catches it and the action when the primary rises while the counter deteriorates.

## Token accounting

Attribute runtime input/output/cached tokens from measured provider usage to distinct successful customer outcomes. Include unsuccessful attempts in the numerator. Track development tokens separately against verified delivered changes or attributable customer outcomes, with the attribution window stated. Do not add the ratios across different denominators. Use model-specific rates for money; missing usage or a zero denominator means unknown. A token saving fails if output acceptance or job success regresses.
