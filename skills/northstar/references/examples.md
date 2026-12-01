# Two worked north stars

These fictional briefs show how the same writer serves different projects. Counts below illustrate definitions. Neither example reports a deployed result.

## Metered API scaffolder for internal teams

The first team needs to take an approved service request through its first correctly metered production transaction. Today an engineer assembles the deployment and reconciles usage by hand. Prioritize retry-safe metering ahead of a second language template. Reconsider when teams using the first language can finish independently and language support is the observed blocker.

| Primary | Counting rule | Counter on the same dashboard |
| --- | --- | --- |
| Teams reaching their first valid production transaction per month | Count a team once, after its service receives a real request and its usage ledger reconciles. Exclude sandbox traffic, replays and duplicate webhooks. | Reconciliation pass rate across all attempted first transactions, including failures. |
| Delivery cost per successful service | Divide the cohort's attributable infra, failed attempts and support labor by successfully delivered services. Show currency and period. An empty denominator is unavailable. | Share of eligible services still using the supported path at day 90. Audit exceptions and retirement reasons. |

Use the third supporting slot for median request-to-first-value time, with the eligible and unfinished counts alongside it. To test value, take the same approved request through the manual path and the scaffolder. Compare elapsed time at equal metering correctness. Invite two teams to contribute the hardest exception. A later team using their fix is a distribution signal. Financial savings require observed time and cost. First-dollar claims require a settled payment.

## Monthly invoicing tool for freelancers

A freelancer finishing a billing cycle needs the client to receive an accurate invoice once. A spreadsheet and an email already do the job. The bet is that eliminating corrections saves more effort than adding payment themes. Test that on the same billing workload. Reconsider if corrections stay flat or support time rises.

| Primary | Counting rule | Counter on the same dashboard |
| --- | --- | --- |
| Correct invoices delivered per billing month | Count one distinct invoice acknowledged by the delivery system, valid for its account and billing period. Reconcile corrections and exclude previews, retries and voids. | First-pass acceptance rate across all submitted invoices, including rejected ones. |
| Direct cost per correctly delivered invoice | Divide processing, delivery, retries and attributable support cost for that workload by qualifying invoices. Include a cost estimate for manual delivery on the same basis. | Share of eligible accounts completing the job in their next billing cycle. |

Third supporting metric: median time from first eligible billing task to first correct invoice. Report unfinished accounts alongside it. A manual send, web form and API can all produce the same qualifying invoice. Ten delivery retries still count once. Doubling invoices on a flat-fee plan may leave current revenue unchanged. Test the proposed link to paid renewal over the next eligible billing cycles.

For a paid edition, verify checkout, single entitlement after webhook replay, cancellation and refund in test mode. Measure cash collected separately. A zero idle compute bill alone leaves operating expenses, unit margin and runway unknown.
