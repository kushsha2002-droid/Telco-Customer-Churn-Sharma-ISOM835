import pandas as pd
import pytest

from ab_testing.experiment import analyze, required_sample_size, simulate


def test_design_and_reproducibility():
    assert required_sample_size() == 3205
    data = simulate()
    assert len(data) == 6410
    assert data["experiment_customer_id"].is_unique
    assert data["group"].value_counts().to_dict() == {"Control": 3205, "Treatment": 3205}
    pd.testing.assert_frame_equal(data, simulate())


def test_statistics():
    data = simulate()
    summary, result = analyze(data)
    a, b = summary.loc["Control"], summary.loc["Treatment"]
    assert result["absolute_reduction"] == pytest.approx(a.churn_rate-b.churn_rate)
    assert result["reduction_ci_low"] <= result["absolute_reduction"] <= result["reduction_ci_high"]
    assert 0 <= result["p_value"] <= 1
    assert result["srm_p_value"] == pytest.approx(1)
    assert result["significant"] == (result["p_value"] < 0.05)


def test_duplicate_customer_rejected():
    data = simulate()
    with pytest.raises(ValueError, match="Duplicate"):
        analyze(pd.concat([data, data.iloc[:1]], ignore_index=True))
