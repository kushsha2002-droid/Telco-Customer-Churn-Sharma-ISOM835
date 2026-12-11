import pytest

from ab_testing.business_impact import evaluate_campaign
from ab_testing.experiment import analyze, simulate


def test_recorded_experiment_and_campaign():
    summary, effect = analyze(simulate())
    assert summary.loc["Control", "churned"] == 328
    assert summary.loc["Treatment", "churned"] == 246
    assert effect["p_value"] == pytest.approx(0.000335, abs=0.0000005)
    r = evaluate_campaign(3205, effect["absolute_reduction"],
                          effect["reduction_ci_low"], effect["reduction_ci_high"])
    assert r["incremental_retained"] == pytest.approx(82)
    assert r["campaign_cost"] == 16025
    assert r["gross_incremental_margin"] == pytest.approx(24600)
    assert r["net_incremental_margin"] == pytest.approx(8575)
    assert r["roi"] == pytest.approx(8575/16025)
    assert r["break_even_reduction"] == pytest.approx(5/300)
    assert r["net_ci_low"] < 0 < r["net_ci_high"]


def test_break_even_and_zero_cost():
    r = evaluate_campaign(1000, .02, .01, .03, 6, 300)
    assert r["net_incremental_margin"] == pytest.approx(0)
    assert r["break_even_cost_per_customer"] == pytest.approx(6)
    assert evaluate_campaign(1000, .02, .01, .03, 0, 300)["roi"] is None


def test_adverse_effect_and_invalid_inputs():
    r = evaluate_campaign(1000, -.02, -.03, -.01, 5, 300)
    assert r["net_incremental_margin"] == pytest.approx(-11000)
    with pytest.raises(ValueError):
        evaluate_campaign(1000, .02, .03, .01)
    with pytest.raises(ValueError):
        evaluate_campaign(1000, .02, .01, .03, -1, 300)
