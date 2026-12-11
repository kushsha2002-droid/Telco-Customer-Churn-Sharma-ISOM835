# Customer Churn Prediction & Retention Experimentation

[![Portfolio CI](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/workflows/portfolio-ci.yml/badge.svg)](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/workflows/portfolio-ci.yml)

**Python · Scikit-learn · SciPy · Statsmodels · Streamlit · Plotly · GitHub Actions**

**[Launch Retention Experiment Intelligence](https://retention-experiment-intelligence.streamlit.app/)**

## Business objective

Identify customer churn patterns, evaluate predictive classification models and assess the statistical and financial requirements of a targeted retention campaign.

The analysis has two distinct components: predictive modeling on an observational telecommunications dataset and a separate synthetic randomized experiment. Historical churn records are not treated as randomized treatment outcomes.

## Experiment results

| Metric | Result |
| --- | ---: |
| Simulated customers | 6,410 (3,205 per arm) |
| Control / treatment churn | 10.23% / 7.68% |
| Absolute churn reduction | 2.559 percentage points |
| Relative churn reduction | 25.00% |
| Two-sided p-value | 0.000335 |
| 95% Newcombe interval | 1.162–3.960 pp |
| Illustrative net contribution / ROI | $8,575 / 53.51% |

The financial point estimate assumes $5 per assigned treatment customer and $300 in future contribution per incremental retained customer, with persistence over 12 months. Its conditional 95% interval ranges from a loss of $4,856.15 to a gain of $22,050.63. Statistical significance does not establish profitability. No actual customer impact or realized profit is claimed.

## Predictive analytics

The original academic analysis (ISOM 835) uses 7,043 customer records from the [Telco Customer Churn dataset](https://www.kaggle.com/datasets/blastchar/telco-customer-churn). It covers exploratory analysis, preprocessing, logistic regression, random forest classification, confusion matrices, ROC analysis, business recommendations and ethical considerations for responsible model use.

The original report, notebook and visualization files are retained as academic project evidence.

- [Academic project report](Sharma_Kushal_ISOM835_Customer_Churn_Project.pdf)
- [Analysis notebook (Google Colab)](https://colab.research.google.com/drive/1on2i3PINA6Ml6PEGLvaZ-jH1lMFV68Kc#scrollTo=_1Tszx8idYz5)

## Experiment design and decision support

A fixed-seed 30-day randomized simulation uses balanced assignment, a two-sided proportion Z-test and a Newcombe confidence interval. Sample size is calculated for an assumed change from 10% to 8% churn, at 80% power and a 5% significance level.

The Streamlit application keeps the experiment fixed and allows campaign cost and incremental contribution assumptions to vary. It includes effect intervals, break-even thresholds, a contribution waterfall, sensitivity analysis and synthetic data export.

- [Experiment design and statistical methodology](ab_testing/README.md)
- [Campaign economics and assumptions](ab_testing/business_case.md)
- [Dashboard source](streamlit_app.py)

## Validation

Seven local automated tests passed. Coverage includes reproducible assignment, statistical calculations, duplicate customer validation, financial reconciliation, invalid inputs and dashboard regression scenarios. The $10 cost scenario, reset and chart formatting were also visually verified.

GitHub Actions: [initial CI run](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/runs/48782769254) · [post-refinement CI run](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/runs/48784150479). Both passed. CI validates the code and does not deploy the public application.

## Reproducibility

Python 3.12, from the repository root:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest ab_testing -q
python -m streamlit run streamlit_app.py
```

No external credentials or paid infrastructure are required.

## Repository components

| Component | Purpose |
| --- | --- |
| Original dataset, report and visualizations | Observational churn analysis |
| `ab_testing/experiment.py` | Randomized simulation and statistical inference |
| `ab_testing/business_impact.py` | Conditional financial model |
| `ab_testing/` test files | Statistical, financial and dashboard regression checks |
| `streamlit_app.py` | Interactive decision-support dashboard |
| `requirements.txt`, `requirements-dev.txt` | Pinned direct dependencies |
| `.github/workflows/portfolio-ci.yml` | Automated validation |

## Limitations

The treatment probabilities, campaign costs and contribution margins are assumptions. The synthetic experiment illustrates the analysis workflow and cannot establish actual treatment effectiveness. A real rollout requires a randomized pilot, validated costs and margins, and longer-term retention measurement.
