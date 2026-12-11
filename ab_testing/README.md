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

## Reproducibility

From repository root with the statistical dependencies installed:

```powershell
.\.venv\Scripts\python.exe -m ab_testing.experiment
.\.venv\Scripts\python.exe -m pytest ab_testing -q
```

Requires Python, pandas, NumPy, SciPy, statsmodels and pytest. No network or warehouse connection is required after installation.

The simulation illustrates statistical methods under assumed treatment effects. It does not demonstrate actual retention effectiveness or realized financial benefits. Results must not be interpreted as causal evidence for a real company. No offer costs or real customer behavior are observed.

## Experimental results

On December 11, 2026, the fixed-seed simulation returned:

| Metric | Control | Treatment |
| --- | ---: | ---: |
| Assigned customers | 3,205 | 3,205 |
| Churned | 328 | 246 |
| Churn rate | 10.23% | 7.68% |

Absolute reduction: 2.559 percentage points; relative reduction: 25%; 95% confidence interval: 1.162 to 3.960 percentage points; two-sided p-value: 0.000335. Allocation check p-value: 1 by design. The null of equal churn rates was rejected for the synthetic experiment. All three initial automated tests passed in 1.30 seconds.

See [illustrative campaign economics](business_case.md) for the separate financial model, assumptions and reproducible commands. All six experiment and financial tests passed in 1.27 seconds on December 11, 2026.

The synthetic effect is a demonstration of the statistical workflow, not real-world evidence.

## Interactive dashboard

[Launch the deployed Streamlit dashboard](https://retention-experiment-intelligence.streamlit.app/).

Run from the repository root with Streamlit, Plotly and the statistical libraries installed:

```powershell
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

The dashboard holds the experiment fixed while allowing campaign cost and future contribution assumptions to vary. It displays the effect interval, financial break-even threshold, contribution bridge, conditional financial interval and sensitivity heatmap. Local dashboard rendering, the $10 cost scenario and reset to the $5/$300 defaults were visually verified on December 11, 2026. The $10 scenario produced -$7,450 net contribution, -23.24% ROI and a 3.333 pp break-even threshold, while all statistical KPIs stayed fixed. The dashboard is deployed on Streamlit Community Cloud. Final chart formatting was visually verified in the $10 scenario: gross margin remains teal, campaign cost and negative net margin are red, labels are visible, and the interval caption identifies USD. Unauthenticated access has not been independently verified.

## Automated validation

Install the pinned direct dependencies with `python -m pip install -r requirements-dev.txt`, then run `python -m pytest ab_testing -q`. GitHub Actions runs the experiment, economics and dashboard regression tests on Python 3.12. The dashboard regression checks both financial sliders, fixed statistical KPIs, reset and the zero-cost ROI edge case. CI does not deploy the app. All seven local tests passed in 4.43 seconds on December 11, 2026 using the pinned direct dependencies. The [first GitHub Actions run](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/runs/48782769254) also passed, including dependency installation, statistical and financial model execution, and regression tests. The [post-refinement CI run](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/runs/48784150479) also passed. CI does not verify browser-rendered chart colors or public deployment.
