# Illustrative retention campaign economics

## Recorded synthetic experiment

Local execution on December 11, 2026 produced 328 churn events among 3,205 control customers and 246 among 3,205 treatment customers. Absolute churn reduction was 2.559 percentage points (95% Newcombe interval: 1.162 to 3.960 pp), relative reduction 25%, two-sided p-value 0.000335. The original three Python tests passed in 1.30 seconds.

## Financial assumptions

- One-time campaign cost: $5 per assigned treatment customer, regardless of uptake or churn.
- Incremental 12-month contribution margin per incrementally retained customer: $300, after ordinary service costs but before campaign costs.
- The 30-day incremental retention benefit is assumed to persist for the financial horizon. This is not established by the simulation.
- No fixed costs, discounting, subsequent churn, spillovers or uncertain margin are modeled.

## Formulas

Estimated incremental retained customers = treatment sample size × (control churn rate − treatment churn rate).

Campaign cost = treatment sample size × cost per assigned customer.

Net incremental contribution = incremental retained customers × contribution margin − campaign cost.

ROI = net incremental contribution / campaign cost (undefined when cost is zero).

Break-even absolute reduction = campaign cost per assigned customer / contribution margin per incremental retained customer.

The conditional net contribution interval applies the two endpoints of the churn reduction confidence interval to the same cost and contribution assumptions. It captures sampling uncertainty in the simulated effect only, not uncertainty in the financial inputs or future retention.

## Verified illustrative economics

| Metric | Value |
| --- | ---: |
| Incremental customers retained (estimate) | 82 |
| Campaign cost | $16,025 |
| Gross incremental contribution | $24,600 |
| Net incremental contribution | $8,575 |
| ROI | 53.51% |
| Break-even churn reduction | 1.667 pp |
| Minimum whole customers retained to break even | 54 |
| Break-even campaign cost per assigned customer | $7.68 |

The effect interval includes reductions below break-even. The positive point estimate does not guarantee a profitable campaign. A real decision would require an actual randomized pilot, validated cost and contribution assumptions, and longer-term retention follow-up.

Run from the repository root:

```powershell
.\.venv\Scripts\python.exe -m ab_testing.business_impact
.\.venv\Scripts\python.exe -m pytest ab_testing -q
```

Financial module status: locally validated on December 11, 2026. All six experiment and financial tests passed in 1.27 seconds. The conditional 95% net contribution interval was -$4,856.15 to $22,050.63. The interval includes break-even, despite the positive point estimate.
