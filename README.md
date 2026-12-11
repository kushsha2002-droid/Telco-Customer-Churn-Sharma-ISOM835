# Telco Customer Churn Prediction – ISOM 835

[![Portfolio CI](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/workflows/portfolio-ci.yml/badge.svg)](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/workflows/portfolio-ci.yml)

## Portfolio extension — Retention Experiment Intelligence

**[Launch the interactive dashboard](https://retention-experiment-intelligence.streamlit.app/)** · [Experiment methodology](ab_testing/README.md)

A separate synthetic randomized A/B test demonstrates experiment design, statistical inference and conditional campaign economics. It does not use the original observational dataset as randomized experiment data.

| Experiment result | Value |
| --- | ---: |
| Simulated customers | 6,410 (3,205 per arm) |
| Control / treatment churn | 10.23% / 7.68% |
| Absolute churn reduction | 2.559 percentage points |
| Relative churn reduction | 25.00% |
| Two-sided p-value | 0.000335 |
| 95% Newcombe interval | 1.162–3.960 pp |
| Illustrative net contribution / ROI | $8,575 / 53.51% |

The financial point estimate assumes $5 per assigned treatment customer and $300 in future contribution per incrementally retained customer, with persistence over 12 months. Its conditional interval includes a loss. No actual customer impact or realized profit is claimed.

- [Experiment methodology and results](ab_testing/README.md)
- [Campaign economics and assumptions](ab_testing/business_case.md)
- [Interactive Streamlit source](streamlit_app.py)
- [Automated validation — first successful CI run](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/runs/48782769254)

Seven local automated tests passed, including the interactive dashboard regression test. The first GitHub Actions run and the [post-refinement CI run](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/actions/runs/48784150479) both passed. Dashboard rendering, the $10 cost scenario, reset and final chart formatting were visually verified in the development and deployed app screenshots.

Run the extension from the repository root using Python 3.12:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest ab_testing -q
python -m streamlit run streamlit_app.py
```

The original academic predictive analytics project is preserved below.

## Project Overview
This project applies predictive analytics and machine learning techniques to predict customer churn in the telecommunications industry. The analysis follows the full workflow from EDA and preprocessing to model evaluation and business recommendations.

## Objectives
- Identify key drivers of customer churn
- Build and compare machine learning models
- Evaluate models using appropriate classification metrics
- Translate technical results into actionable business recommendations
- Reflect on ethics and responsible AI considerations

## Dataset
- **Source:** Kaggle – Telco Customer Churn
- **Observations:** 7,043 customers
- **Target:** Churn (Yes/No)

## Tools & Libraries
Python 3, Google Colab, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, GitHub

## Google Colab Notebook
🔗 **Notebook Link:**  
https://colab.research.google.com/drive/1on2i3PINA6Ml6PEGLvaZ-jH1lMFV68Kc#scrollTo=_1Tszx8idYz5

## Files in this Repository
- Sharma_Kushal_ISOM835_Customer_Churn_Project.pdf – Final written report

## Visualizations

Key exploratory and evaluation plots generated during the analysis:

- Distribution of Customer Churn 
- Relationship Between Customer Tenure and Churn
- Monthly Charges and Churn  
- Impact of Contract Type on Churn
- Internet Service Type and Churn
- Correlation Analysis of Numeric Features
- Confusion Matrices (Logistic Regression & Random Forest)  
- ROC Curve Comparison  

All plots are available in the `/visualizations` folder.

### Dataset
The dataset used in this project is publicly available on Kaggle:

https://www.kaggle.com/datasets/blastchar/telco-customer-churn

