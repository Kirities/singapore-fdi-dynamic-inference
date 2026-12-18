"""Evidence-bearing figures with shared data tables and explicit uncertainty."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from statsmodels.graphics.tsaplots import plot_acf
import numpy as np

BLUE, ORANGE, GREEN, GREY = "#00679e", "#b95000", "#00735c", "#626872"
STYLE = {"svg.hashsalt": "singapore-fdi", "font.family": "DejaVu Sans", "font.size": 10, "axes.titlesize": 12,
         "axes.labelsize": 10, "axes.spines.top": False, "axes.spines.right": False,
         "axes.edgecolor": "#c6ccd2", "axes.labelcolor": "#273746", "text.color": "#172b3a",
         "xtick.color": "#425466", "ytick.color": "#425466", "svg.fonttype": "none",
         "savefig.facecolor": "white", "figure.facecolor": "white"}

def export(root, fig, name):
    fig.savefig(root / "results/figures" / (name + ".png"), dpi=180)
    path = root / "results/figures" / (name + ".svg")
    fig.savefig(path, metadata={"Date": None})
    lines = path.read_text(encoding="utf8").splitlines()
    path.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf8", newline="\n")
    plt.close(fig)

def make_figures(root, d, fits, coefficients, scores, stability):
    with plt.rc_context(STYLE):
        fig, axes = plt.subplots(3, 2, figsize=(12, 9), layout="constrained")
        variables = [("fdi_gdp", "FDI intensity", "% of GDP"),
                     ("fdi_usd_million", "Nominal FDI inflows", "USD million"),
                     ("gdp_growth", "Real GDP growth", "% per year"),
                     ("trade", "Trade openness", "% of GDP"),
                     ("inflation", "Consumer price inflation", "% per year"),
                     ("private_credit", "Domestic private credit", "% of GDP")]
        for ax, (column, title, unit) in zip(axes.flat, variables):
            ax.plot(d.year, d[column], color=BLUE, marker="o", markersize=2.5, linewidth=1.5)
            ax.set(title=title, ylabel=unit, xlabel="Year")
            ax.grid(axis="y", alpha=.18)
        fig.suptitle("Singapore, 1975–2020 | Reconstructed source observations", fontsize=16, fontweight="bold")
        export(root, fig, "01_macro_series")

        fig, ax = plt.subplots(figsize=(10.5, 4.8), layout="constrained")
        terms = ["gdp_growth", "trade", "inflation", "private_credit"]
        labels = ["GDP growth: +1 percentage point", "Trade/GDP: +10 percentage points",
                  "Inflation: +1 percentage point", "Credit/GDP: +10 percentage points"]
        for cov, offset, color, marker in [("OLS", -.18, GREY, "o"), ("HC3", 0, ORANGE, "s"), ("HAC2", .18, BLUE, "D")]:
            r = coefficients.loc[(coefficients.case == "singapore") & (coefficients.model == "ratio") & (coefficients.covariance == cov)].set_index("term").loc[terms]
            multiplier = np.array([1, 10, 1, 10])
            v, low, high = (r[c].to_numpy()*multiplier for c in ["coefficient", "ci_low", "ci_high"])
            ax.errorbar(v, np.arange(4)+offset, xerr=[v-low, high-v], fmt=marker, color=color,
                        capsize=3, markersize=5, label=cov)
        ax.axvline(0, color=GREY, linewidth=1, linestyle="--")
        ax.set_yticks(np.arange(4), labels)
        ax.invert_yaxis()
        ax.set(xlabel="Conditional association with FDI/GDP (percentage points)",
               title="Identical OLS coefficients; alternative 95% confidence intervals")
        fig.legend(loc="outside lower center", ncols=3, frameon=False)
        ax.grid(axis="x", alpha=.15)
        export(root, fig, "02_inference_comparison")

        fig, axes = plt.subplots(2, 2, figsize=(12, 6.8), layout="constrained")
        for j, (model, title, unit) in enumerate([("ratio", "FDI/GDP model", "Percentage points"),
                                                ("nominal_log", "Nominal log-FDI model", "Natural-log units")]):
            r = fits[model]
            axes[0, j].plot(d.year, r.resid, color=BLUE, marker="o", markersize=3)
            axes[0, j].axhline(0, color=GREY, linestyle="--", linewidth=1)
            axes[0, j].set(title=title, xlabel="Year", ylabel="Residual ("+unit.lower()+")")
            plot_acf(r.resid, lags=10, zero=False, ax=axes[1, j], color=BLUE,
                     title="Residual ACF | approximate 95% bands")
            axes[1, j].set(xlabel="Annual lag", ylabel="Autocorrelation")
        export(root, fig, "03_residual_dependence")

        fig, ax = plt.subplots(figsize=(9.5, 4), layout="constrained")
        names = ["nominal_log", "nominal_log_trend"]
        for i, name in enumerate(names):
            r = coefficients.loc[(coefficients.case == "singapore") & (coefficients.model == name)
                                 & (coefficients.covariance == "HAC2") & (coefficients.term == "log_credit")].iloc[0]
            ax.errorbar(r.coefficient, i, xerr=[[r.coefficient-r.ci_low], [r.ci_high-r.coefficient]],
                        color=[BLUE, ORANGE][i], fmt=["o", "s"][i], capsize=5, markersize=7)
        ax.axvline(0, color=GREY, linestyle="--", linewidth=1)
        ax.set_yticks([0, 1], ["Original nominal log model", "Same model + linear time trend"])
        ax.invert_yaxis()
        ax.set(xlabel="Log-credit coefficient | 95% HAC(2) confidence interval",
               title="Financial-depth association under a trend adjustment")
        ax.grid(axis="x", alpha=.15)
        export(root, fig, "04_trend_sensitivity")

        fig, axes = plt.subplots(2, 1, figsize=(11, 6), layout="constrained", sharex=True)
        for ax, term, label in zip(axes, ["gdp_growth", "private_credit"], ["GDP growth coefficient", "Private credit coefficient"]):
            r = stability.loc[(stability.model == "ratio") & (stability.term == term)]
            ax.plot(r.omitted_year, r.coefficient, color=BLUE, marker="o", markersize=3)
            ax.axhline(fits["ratio"].params[term], color=ORANGE, linestyle="--", label="Full-sample estimate")
            ax.set(ylabel=label)
            ax.grid(axis="y", alpha=.15)
        axes[0].set_title("Leave-one-year-out sensitivity | FDI/GDP specification")
        axes[0].legend(frameon=False)
        axes[1].set_xlabel("Omitted observation year (this is a sensitivity path, not a time-varying coefficient)")
        export(root, fig, "05_influence_sensitivity")

        fig, axes = plt.subplots(1, 2, figsize=(11, 4.7), layout="constrained")
        order = ["historical_mean", "last_observation", "ratio_levels", "ratio_trend", "ratio_log_smearing"]
        s = scores.set_index("model").loc[order]
        labels = ["Historical mean", "Previous year", "Ratio OLS", "Ratio OLS + trend", "Log ratio + smearing"]
        for ax, metric in zip(axes, ["rmse", "mae"]):
            ax.barh(np.arange(5), s[metric], color=[GREY, GREY, BLUE, GREEN, ORANGE], height=.6)
            ax.set_yticks(np.arange(5), labels)
            ax.invert_yaxis()
            ax.set(xlabel="FDI/GDP percentage points", title=metric.upper())
            ax.grid(axis="x", alpha=.15)
        fig.suptitle("2001–2020 expanding-window conditional predictions\nCurrent-year covariates are assumed observed; these are not ex-ante forecasts", fontsize=12)
        export(root, fig, "06_temporal_validation")

        edu = coefficients.loc[(coefficients.case == "education") & (coefficients.term == "distance")
                               & (coefficients.covariance == "HC3")].set_index("model")
        if not edu.empty:
            names = ["levels", "expanded", "expanded_quadratic"]
            fig, ax = plt.subplots(figsize=(9.5, 4.3), layout="constrained")
            for i, name in enumerate(names):
                r = edu.loc[name]
                ax.errorbar(r.coefficient, i, xerr=[[r.coefficient-r.ci_low], [r.ci_high-r.coefficient]],
                            color=BLUE, fmt="o", capsize=5)
            ax.axvline(0, color=GREY, linestyle="--", linewidth=1)
            ax.set_yticks(np.arange(3), ["Baseline controls", "+ Family and demographic controls", "+ Quadratic score term"])
            ax.invert_yaxis()
            ax.set(xlabel="Years of education per additional 10 miles | 95% HC3 CI",
                   title="College distance and educational attainment | n = 3,796")
            export(root, fig, "07_education_sensitivity")

    make_research_design(root)

def make_research_design(root):
    """Render the project overview independently of the empirical figures."""
    with plt.rc_context(STYLE):
        fig, ax = plt.subplots(figsize=(12, 3.1), layout="constrained")
        ax.set_xlim(0, 12)
        ax.set_ylim(0, 3)
        ax.axis("off")
        stages = [("MEASUREMENT", "Frozen observations\nUnits and provenance"),
                  ("REPLICATION", "Reported coefficients\nRounding audit"),
                  ("INFERENCE", "OLS · HC3 · HAC\nResidual diagnostics"),
                  ("STABILITY", "Trend · differences · AR\nInfluence and temporal tests")]
        for i, (title, body) in enumerate(stages):
            left = i*3 + .06
            box = FancyBboxPatch((left, .7), 2.7, 1.45, boxstyle="round,pad=0.05,rounding_size=.08", facecolor="#edf4f8", edgecolor="#c4d6e2")
            ax.add_patch(box)
            ax.text(left+1.35, 1.82, title, ha="center", fontsize=11, weight="bold", color=BLUE)
            ax.text(left+1.35, 1.23, body, ha="center", va="center", fontsize=10, linespacing=1.5)
            if i < 3:
                ax.annotate("", xy=(left+2.95, 1.42), xytext=(left+2.75, 1.42), arrowprops=dict(arrowstyle="->", color=GREY))
        ax.text(6, 2.65, "Autoregressive Error Modeling and HAC-Robust Inference for Singapore FDI", ha="center", fontsize=14.5, weight="bold")
        ax.text(6, .25, "Singapore annual study · Education cross-section companion · Reproducible evidence", ha="center", color=GREY, fontsize=10)
        export(root, fig, "00_research_design")
def credit_figure(root, partition, predictions):
    with plt.rc_context(STYLE):
        fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4.3), layout="constrained")
        left.set_title("A   Contributions to the baseline credit slope", loc="left")
        left.barh(["Time projection", "Remainder"], partition.contribution * 10,
                  color=[BLUE, GREEN], height=.5)
        for i, value in enumerate(partition.contribution * 10):
            left.text(value+.04, i, f"{value:.2f}", va="center")
        left.set(xlim=(0, 3.5), xlabel="FDI/GDP points per 10 credit/GDP points")
        left.invert_yaxis()
        right.set_title("B   Does credit reduce prediction error?", loc="left")
        right.axhline(0, color=GREY, lw=.8)
        for timing, series in predictions.groupby("timing"):
            current = timing == "current"
            right.plot(series.year, series.squared_gain.cumsum(),
                       "o-" if current else "s--", ms=3, color=BLUE if current else ORANGE,
                       label="Current inputs" if current else "Lagged inputs")
        right.legend(frameon=False)
        right.set(xticks=[2001, 2005, 2010, 2015, 2020], xlabel="Target year",
                  ylabel="Cumulative reduction in squared error (pp²)")
        right.grid(axis="y", alpha=.2)
        export(root, fig, "08_credit_information")
