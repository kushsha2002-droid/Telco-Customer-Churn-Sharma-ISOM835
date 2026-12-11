"""Reproducible simulation of a 30-day customer retention experiment."""
import math

import numpy as np
import pandas as pd
from scipy.stats import chisquare
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import (
    confint_proportions_2indep,
    proportion_effectsize,
    proportions_ztest,
)

BASELINE = 0.10
TARGET = 0.08
ALPHA = 0.05
POWER = 0.80
SEED = 835


def required_sample_size():
    effect = abs(proportion_effectsize(BASELINE, TARGET))
    return math.ceil(NormalIndPower().solve_power(
        effect_size=effect, alpha=ALPHA, power=POWER,
        ratio=1, alternative="two-sided"
    ))


def simulate(seed=SEED):
    """Balanced randomized assignment with independent Bernoulli outcomes."""
    n = required_sample_size()
    rng = np.random.default_rng(seed)
    groups = rng.permutation(np.repeat(["Control", "Treatment"], n))
    probabilities = np.where(groups == "Control", BASELINE, TARGET)
    outcomes = rng.binomial(1, probabilities)
    return pd.DataFrame({
        "experiment_customer_id": [f"SIM{i:05d}" for i in range(1, 2*n+1)],
        "group": groups,
        "churned_30d": outcomes,
    })


def analyze(data):
    """Compare churn rates using all assigned customers (intention to treat)."""
    if data["experiment_customer_id"].duplicated().any():
        raise ValueError("Duplicate experiment customer IDs")
    if not data["group"].isin(["Control", "Treatment"]).all():
        raise ValueError("Unexpected group")
    if not data["churned_30d"].isin([0, 1]).all():
        raise ValueError("Missing or invalid outcome")
    summary = data.groupby("group")["churned_30d"].agg(
        customers="size", churned="sum"
    ).reindex(["Control", "Treatment"])
    if summary.isna().any().any():
        raise ValueError("Both groups are required")
    summary["churn_rate"] = summary["churned"] / summary["customers"]
    a, b = summary.loc["Control"], summary.loc["Treatment"]
    ca, cb = int(a.churned), int(b.churned)
    na, nb = int(a.customers), int(b.customers)
    z, p = proportions_ztest([cb, ca], [nb, na], alternative="two-sided")
    low, high = confint_proportions_2indep(
        cb, nb, ca, na, method="newcomb", compare="diff", alpha=ALPHA
    )
    srm = chisquare([na, nb], f_exp=[(na+nb)/2]*2)
    reduction = float(a.churn_rate - b.churn_rate)
    return summary, {
        "absolute_reduction": reduction,
        "relative_reduction": reduction / a.churn_rate if a.churn_rate else None,
        "reduction_ci_low": float(-high),
        "reduction_ci_high": float(-low),
        "z_statistic_treatment_minus_control": float(z),
        "p_value": float(p),
        "srm_p_value": float(srm.pvalue),
        "significant": bool(p < ALPHA),
    }


def main():
    data = simulate()
    summary, result = analyze(data)
    print("SIMULATED RETENTION EXPERIMENT — not real customer outcomes")
    print(f"Seed: {SEED}; planned sample per group: {required_sample_size():,}")
    print(summary.to_string(formatters={"churn_rate": "{:.2%}".format}))
    print(f"Absolute churn reduction: {100*result['absolute_reduction']:.3f} pp")
    relative = result["relative_reduction"]
    print("Relative churn reduction:", f"{relative:.2%}" if relative is not None else "N/A")
    print(f"95% CI for absolute reduction: [{100*result['reduction_ci_low']:.3f}, "
          f"{100*result['reduction_ci_high']:.3f}] pp")
    print(f"Two-sided p-value: {result['p_value']:.6f}")
    print(f"Allocation check p-value: {result['srm_p_value']:.6f} (balanced by design)")
    print("Reject equal churn rates:" if result["significant"] else "Do not reject equal churn rates:",
          f"alpha={ALPHA}")


if __name__ == "__main__":
    main()
