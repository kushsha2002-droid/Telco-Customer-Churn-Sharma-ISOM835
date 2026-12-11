"""Regression checks for the public experiment dashboard."""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


def assert_cards(app, expected):
    assert not app.exception, str(app.exception)
    cards = [m.value for m in app.markdown if 'class="metric-card"' in m.value]
    for label, value in expected.items():
        matches = [c for c in cards if f'>{label}</div>' in c]
        assert len(matches) == 1, label
        assert f'>{value}</div>' in matches[0], (label, matches[0])


def test_campaign_scenarios_and_reset():
    app = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=60).run()
    fixed = {"Assigned customers": "6,410", "Control churn": "10.23%",
             "Treatment churn": "7.68%", "Absolute reduction": "2.559 pp",
             "Relative reduction": "25.0%", "Two-sided p-value": "0.000335"}
    baseline = {"Campaign cost": "$16,025", "Gross incremental margin": "$24,600",
                "Net incremental margin": "$8,575", "Illustrative ROI": "53.51%",
                "Break-even reduction": "1.667 pp"}
    assert_cards(app, fixed | baseline)
    app.slider(key="cost").set_value(10.0).run()
    assert_cards(app, fixed | {"Campaign cost": "$32,050",
                "Gross incremental margin": "$24,600", "Net incremental margin": "-$7,450",
                "Illustrative ROI": "-23.24%", "Break-even reduction": "3.333 pp"})
    assert any("profitability remains uncertain" in w.value for w in app.warning)
    app.slider(key="margin").set_value(400.0).run()
    assert_cards(app, fixed | {"Gross incremental margin": "$32,800",
                               "Net incremental margin": "$750"})
    app.button[0].click().run()
    assert app.slider(key="cost").value == pytest.approx(5.0)
    assert app.slider(key="margin").value == pytest.approx(300.0)
    assert_cards(app, fixed | baseline)
    app.slider(key="cost").set_value(0.0).run()
    assert_cards(app, fixed | {"Campaign cost": "$0", "Net incremental margin": "$24,600",
                               "Illustrative ROI": "N/A", "Break-even reduction": "0.000 pp"})
