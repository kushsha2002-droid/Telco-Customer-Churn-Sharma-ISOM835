# Customer retention A/B testing

This is a separate synthetic randomized experiment, not an experiment conducted on the original observational Telco dataset or real customers.

## Pre-specified design

- Population: simulated eligible retention customers; one record per customer.
- Unit: customer, with a fixed balanced randomized assignment.
- Control: standard service without a new retention offer.
- Treatment: targeted retention offer.
- Primary outcome: churn within 30 days, binary, complete follow-up assumed.
- Null hypothesis: equal churn probabilities; alternative: unequal probabilities.
- Assumed control probability: 10%; treatment probability: 8%. These are simulation inputs, not measured rates.
- Two-sided significance level 0.05; target power 0.80; minimum detectable difference 2 percentage points.
- Sample size: 3,205 per group, 6,410 total, from the normal approximation using Cohen's h.
- Fixed random seed: 835, selected before inspecting outcomes. No resampling to obtain significance.
- Primary analysis: two-proportion z-test; 95% Newcombe confidence interval for control minus treatment churn rates; relative reduction versus control.
- Analyze all assigned customers; no missing outcomes are simulated. No interim testing.
- Allocation chi-square check is a pipeline integrity diagnostic only. Exact balanced randomization ensures a p-value of 1 and does not establish that a real experiment is free of allocation bias.

## Run

From repository root with the statistical dependencies installed:

```powershell
.\.venv\Scripts\python.exe -m ab_testing.experiment
.\.venv\Scripts\python.exe -m pytest ab_testing -q
```

Requires Python, pandas, NumPy, SciPy, statsmodels and pytest. No network or warehouse connection is required after installation.

The simulation illustrates statistical methods under assumed treatment effects. It does not demonstrate actual retention effectiveness or realized financial benefits. Results must not be interpreted as causal evidence for a real company. No offer costs or real customer behavior are observed.

Status: implementation committed; local execution verification pending.
