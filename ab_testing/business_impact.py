"""Conditional retention campaign economics for the simulated experiment."""
import math

from ab_testing.experiment import analyze, simulate

DEFAULT_COST = 5.0
DEFAULT_MARGIN = 300.0
HORIZON_MONTHS = 12


def evaluate_campaign(treatment_customers, reduction, ci_low, ci_high,
                      cost_per_customer=DEFAULT_COST,
                      margin_per_retained=DEFAULT_MARGIN):
    """Apply the measured effect and its interval to fixed cost assumptions.

    Margin is incremental future contribution after normal service costs,
    before campaign costs. Cost is incurred for every assigned treatment
    customer, whether or not that customer churns.
    """
    if (not isinstance(treatment_customers, int) or treatment_customers <= 0
            or not all(math.isfinite(x) for x in (
                reduction, ci_low, ci_high, cost_per_customer, margin_per_retained))
            or not -1 <= ci_low <= reduction <= ci_high <= 1
            or cost_per_customer < 0 or margin_per_retained <= 0):
        raise ValueError("Invalid campaign inputs")

    cost = treatment_customers * cost_per_customer
    retained = treatment_customers * reduction
    gross = retained * margin_per_retained
    net = gross - cost
    return {
        "incremental_retained": retained,
        "campaign_cost": cost,
        "gross_incremental_margin": gross,
        "net_incremental_margin": net,
        "roi": net / cost if cost else None,
        "break_even_reduction": cost_per_customer / margin_per_retained,
        "break_even_retained": cost / margin_per_retained,
        "break_even_cost_per_customer": reduction * margin_per_retained,
        "net_ci_low": treatment_customers * ci_low * margin_per_retained - cost,
        "net_ci_high": treatment_customers * ci_high * margin_per_retained - cost,
    }


def main():
    summary, effect = analyze(simulate())
    result = evaluate_campaign(
        int(summary.loc["Treatment", "customers"]),
        effect["absolute_reduction"], effect["reduction_ci_low"],
        effect["reduction_ci_high"],
    )
    print("ILLUSTRATIVE CAMPAIGN ECONOMICS - not realized financial results")
    print(f"Horizon: {HORIZON_MONTHS} months; cost per assigned customer: ${DEFAULT_COST:.2f}; "
          f"incremental contribution per retained customer: ${DEFAULT_MARGIN:.2f}")
    print(f"Estimated incremental retained customers: {result['incremental_retained']:.2f}")
    print(f"Campaign cost: ${result['campaign_cost']:,.2f}")
    print(f"Gross incremental contribution: ${result['gross_incremental_margin']:,.2f}")
    print(f"Net incremental contribution: ${result['net_incremental_margin']:,.2f}")
    print(f"Illustrative ROI: {result['roi']:.2%}")
    print(f"Break-even reduction: {100*result['break_even_reduction']:.3f} pp")
    print(f"Minimum whole customers retained to break even: {math.ceil(result['break_even_retained'])}")
    print(f"Break-even cost per assigned customer: ${result['break_even_cost_per_customer']:.2f}")
    print(f"Conditional 95% net contribution interval: "
          f"[${result['net_ci_low']:,.2f}, ${result['net_ci_high']:,.2f}]")
    print("Financial uncertainty: effect interval only; cost, margin and persistence are assumed.")


if __name__ == "__main__":
    main()
