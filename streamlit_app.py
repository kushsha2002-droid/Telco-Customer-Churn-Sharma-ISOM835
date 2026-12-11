"""Interactive portfolio demonstration of a fixed synthetic retention experiment."""
import math

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from ab_testing.experiment import (
    ALPHA, BASELINE, POWER, SEED, TARGET, analyze, required_sample_size, simulate,
)
from ab_testing.business_impact import DEFAULT_COST, DEFAULT_MARGIN, evaluate_campaign

st.set_page_config(page_title="Retention Experiment Intelligence", layout="wide")
BLUE, TEAL, GREEN, RED, AMBER, PURPLE = "#60A5FA", "#2DD4BF", "#34D399", "#FB7185", "#FBBF24", "#A78BFA"
PANEL, INK, MUTED, GRID = "#162235", "#E2E8F0", "#A6B8CF", "#2B3B50"
st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1500px;}
.metric-card {background:#162235; border:1px solid #2B3B50; border-radius:12px;
padding:16px 18px; min-height:125px; margin-bottom:8px;}
.metric-label {font-size:.76rem; font-weight:600; letter-spacing:.06em; color:#A6B8CF; text-transform:uppercase;}
.metric-value {font-size:1.9rem; font-weight:750; line-height:1.3; margin:8px 0;}
.metric-detail {font-size:.8rem; color:#A6B8CF;}
</style>
""", unsafe_allow_html=True)


def card(label, value, detail, color=BLUE):
    st.markdown(
        f'<div class="metric-card" style="border-top:3px solid {color}">'
        f'<div class="metric-label">{label}</div>'
        f'<div class="metric-value" style="color:{color}">{value}</div>'
        f'<div class="metric-detail">{detail}</div></div>',
        unsafe_allow_html=True,
    )


def theme(fig, height=330):
    fig.update_layout(
        paper_bgcolor=PANEL, plot_bgcolor=PANEL, font=dict(color=INK, size=13),
        margin=dict(l=35, r=30, t=30, b=45), height=height,
        legend=dict(orientation="h", y=-.2), hoverlabel=dict(bgcolor=PANEL),
    )
    fig.update_xaxes(gridcolor=GRID, zerolinecolor=GRID)
    fig.update_yaxes(gridcolor=GRID, zerolinecolor=GRID)
    return fig


def show(fig):
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def usd(n):
    return f"${n:,.0f}" if n >= 0 else f"-${abs(n):,.0f}"


@st.cache_data
def experiment_results():
    data = simulate()
    summary, effect = analyze(data)
    return data, summary, effect


data, summary, effect = experiment_results()
a, b = summary.loc["Control"], summary.loc["Treatment"]
n = int(b.customers)
diff = effect["absolute_reduction"]
low, high = effect["reduction_ci_low"], effect["reduction_ci_high"]
relative = effect["relative_reduction"]
relative_label = f"{relative:.1%}" if relative is not None else "N/A"

with st.sidebar:
    st.header("Campaign assumptions")
    st.caption("Adjust financial scenarios only. The randomized experiment and statistical results remain fixed.")
    if st.button("Reset assumptions"):
        st.session_state["cost"] = DEFAULT_COST
        st.session_state["margin"] = DEFAULT_MARGIN
    cost = st.slider("Cost per assigned customer (USD)", 0.0, 20.0, DEFAULT_COST, 0.5, key="cost")
    margin = st.slider("12-month contribution per retained customer (USD)", 50.0, 600.0, DEFAULT_MARGIN, 25.0, key="margin")
    st.divider()
    st.caption("Fixed experiment design")
    st.write(f"30 days · {required_sample_size():,} per arm · 50/50 assignment")
    st.write(f"Alpha: {ALPHA:.2f} · Power target: {POWER:.0%} · Seed: {SEED}")
    st.caption("No real customers, credentials or paid services are used.")

r = evaluate_campaign(n, diff, low, high, cost, margin)
st.title("Retention Experiment Intelligence")
st.caption("TELCO CUSTOMER CHURN / A/B TESTING · STATISTICAL INFERENCE · CAMPAIGN ECONOMICS")
st.markdown("Portfolio by **Kushal Sharma** · [Source repository](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835)")
st.info("Synthetic randomized experiment, separate from the original observational Telco churn dataset. Treatment effects and campaign economics are illustrative, not actual business results.")

st.subheader("Experiment overview")
for col, vals in zip(st.columns(3), [
    ("Assigned customers", f"{len(data):,}", f"{n:,} per group", BLUE),
    ("Control churn", f"{a.churn_rate:.2%}", f"{int(a.churned):,} churn events", BLUE),
    ("Treatment churn", f"{b.churn_rate:.2%}", f"{int(b.churned):,} churn events", TEAL),
]):
    with col:
        card(*vals)
for col, vals in zip(st.columns(3), [
    ("Absolute reduction", f"{diff*100:.3f} pp", "Control minus treatment", TEAL if diff >= 0 else RED),
    ("Relative reduction", relative_label, "Relative to control churn", GREEN if diff >= 0 else RED),
    ("Two-sided p-value", f"{effect['p_value']:.6f}", "Reject equal rates" if effect["significant"] else "Do not reject equal rates", PURPLE),
]):
    with col:
        card(*vals)

st.subheader("Statistical evidence")
left, right = st.columns(2)
with left:
    st.markdown("**30-day churn by experimental arm**")
    fig = go.Figure(go.Bar(x=["Control", "Treatment"], y=[a.churn_rate, b.churn_rate],
                           marker_color=[BLUE, TEAL], text=[f"{a.churn_rate:.2%}", f"{b.churn_rate:.2%}"],
                           textposition="outside", cliponaxis=False))
    fig.update_yaxes(tickformat=".0%", range=[0, max(a.churn_rate, b.churn_rate)*1.3])
    show(theme(fig))
with right:
    st.markdown("**Absolute churn reduction · 95% confidence interval**")
    fig = go.Figure(go.Scatter(x=[100*diff], y=["Effect"], mode="markers",
                              marker=dict(color=TEAL, size=14),
                              error_x=dict(type="data", symmetric=False, array=[100*(high-diff)],
                                           arrayminus=[100*(diff-low)], color=TEAL, thickness=3, width=8),
                              hovertemplate="%{x:.3f} pp<extra></extra>"))
    fig.add_vline(x=0, line_dash="dash", line_color=RED)
    fig.add_vline(x=100*r["break_even_reduction"], line_dash="dot", line_color=AMBER)
    fig.update_xaxes(title="Churn reduction (percentage points)")
    fig.update_yaxes(showticklabels=False)
    show(theme(fig))
    st.caption(f"95% CI: {100*low:.3f} to {100*high:.3f} pp. Red dashed: no effect. Amber dotted: financial break-even ({100*r['break_even_reduction']:.3f} pp).")

table = summary.copy()
table["retained"] = table["customers"] - table["churned"]
table["churn_rate"] = table["churn_rate"].map(lambda x: f"{x:.2%}")
table.columns = ["Assigned", "Churned", "Churn rate", "Retained"]
st.dataframe(table, use_container_width=True)
st.caption(f"Allocation chi-square p-value: {effect['srm_p_value']:.3f}. Exact balance is enforced by simulation design; this is an integrity check, not evidence of unbiased real-world allocation. Newcombe interval; two-proportion Z-test; all assigned customers included.")

st.subheader("Campaign economics")
st.caption("Conditional 12-month estimates at the selected assumptions. The 30-day retention effect is assumed to persist; no actual financial outcomes were measured.")
roi = r["roi"]
for col, vals in zip(st.columns(3), [
    ("Incremental retained", f"{r['incremental_retained']:.0f}", "Estimated from rate difference", TEAL),
    ("Campaign cost", usd(r["campaign_cost"]), f"${cost:.2f} per assigned customer", AMBER),
    ("Gross incremental margin", usd(r["gross_incremental_margin"]), f"${margin:.0f} per incremental retention", BLUE),
]):
    with col:
        card(*vals)
for col, vals in zip(st.columns(3), [
    ("Net incremental margin", usd(r["net_incremental_margin"]), "Gross margin less campaign cost", GREEN if r["net_incremental_margin"] >= 0 else RED),
    ("Illustrative ROI", f"{roi:.2%}" if roi is not None else "N/A", "Undefined when campaign cost is zero" if roi is None else "Net margin / campaign cost", GREEN if roi is not None and roi >= 0 else MUTED if roi is None else RED),
    ("Break-even reduction", f"{100*r['break_even_reduction']:.3f} pp", f"{math.ceil(r['break_even_retained'])} whole customers required", PURPLE),
]):
    with col:
        card(*vals)

left, right = st.columns(2)
with left:
    st.markdown("**Incremental contribution bridge**")
    fig = go.Figure(go.Waterfall(
        x=["Gross margin", "Campaign cost", "Net margin"],
        # The first contribution starts from zero and uses the increase color.
        measure=["relative", "relative", "total"],
        y=[r["gross_incremental_margin"], -r["campaign_cost"], 0],
        increasing=dict(marker=dict(color=TEAL)), decreasing=dict(marker=dict(color=RED)),
        totals=dict(marker=dict(color=GREEN if r["net_incremental_margin"] >= 0 else RED)),
        connector=dict(line=dict(color=MUTED)),
        text=[usd(r["gross_incremental_margin"]), usd(-r["campaign_cost"]), usd(r["net_incremental_margin"])],
        textposition="outside",
    ))
    # Reserve room above and below the bridge for outside value labels.
    bridge_min = min(0, r["gross_incremental_margin"], r["net_incremental_margin"])
    bridge_max = max(0, r["gross_incremental_margin"], r["net_incremental_margin"])
    bridge_pad = max(1, (bridge_max - bridge_min) * 0.16)
    fig.update_yaxes(tickprefix="$", range=[bridge_min - bridge_pad, bridge_max + bridge_pad])
    show(theme(fig))
with right:
    st.markdown("**Conditional net contribution interval**")
    net, lo, hi = r["net_incremental_margin"], r["net_ci_low"], r["net_ci_high"]
    fig = go.Figure(go.Scatter(x=[net], y=["Net"], mode="markers",
                              marker=dict(color=GREEN if net >= 0 else RED, size=14),
                              error_x=dict(type="data", symmetric=False, array=[hi-net], arrayminus=[net-lo],
                                           color=TEAL, thickness=3, width=8),
                              hovertemplate="$%{x:,.2f}<extra></extra>"))
    fig.add_vline(x=0, line_dash="dash", line_color=RED)
    fig.update_xaxes(tickprefix="$", title="Net contribution (USD)")
    fig.update_yaxes(showticklabels=False)
    show(theme(fig))
    st.caption(f"95% conditional interval (USD): {lo:,.0f} to {hi:,.0f}. Sampling uncertainty only; financial assumptions are held fixed.")

st.subheader("Sensitivity analysis")
cost_grid = np.linspace(0, 20, 41)
margin_grid = np.linspace(50, 600, 23)
z = n*(diff*margin_grid[:, None]-cost_grid[None, :])
fig = go.Figure(go.Heatmap(x=cost_grid, y=margin_grid, z=z,
    colorscale=[[0, "#BE405A"], [.5, "#26374B"], [1, "#15A68E"]],
    zmid=0, colorbar=dict(title="Net USD"),
    hovertemplate="Cost: $%{x:.2f}<br>Contribution: $%{y:.0f}<br>Net: $%{z:,.0f}<extra></extra>"))
fig.add_trace(go.Scatter(x=[cost], y=[margin], mode="markers",
                         marker=dict(color="white", size=13, symbol="x"), name="Selected assumptions"))
fig.update_xaxes(title="Campaign cost per assigned customer (USD)")
fig.update_yaxes(title="Contribution per incremental retained customer (USD)")
show(theme(fig, 410))
st.caption("Point-estimate net contribution across financial assumptions. The white marker identifies the selected scenario.")

st.subheader("Decision interpretation")
if r["net_ci_low"] > 0:
    st.success("The modeled net contribution is positive throughout the effect interval at these assumptions.")
elif r["net_ci_high"] < 0:
    st.warning("The modeled net contribution is negative throughout the effect interval at these assumptions.")
else:
    st.warning("The conditional interval includes break-even; profitability remains uncertain under these assumptions.")
st.write("For a real rollout, validate campaign costs and contribution margins, run a randomized pilot, and measure longer-term retention. The synthetic result alone does not establish actual effectiveness.")

st.divider()
st.subheader("Methodology and reproducibility")
st.write(f"Pre-specified design: {BASELINE:.0%} assumed control churn, {TARGET:.0%} assumed treatment churn, "
         f"{POWER:.0%} power target, {ALPHA:.0%} significance level, balanced assignment and fixed seed {SEED}. "
         "The simulated effect is not tuned by the financial sliders. The original predictive analytics project remains separate.")
st.markdown("[Experiment design and results](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/blob/main/ab_testing/README.md) · [Financial methodology](https://github.com/kushsha2002-droid/Telco-Customer-Churn-Sharma-ISOM835/blob/main/ab_testing/business_case.md)")
st.download_button("Download synthetic experiment CSV", data.to_csv(index=False).encode("utf-8"),
                   file_name="synthetic_retention_experiment.csv", mime="text/csv")
