"""Rebuild all empirical tables and figures from frozen inputs."""
import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".private" / "matplotlib"))
import numpy as np
import pandas as pd
import statsmodels.api as sm

sys.path.insert(0, str(ROOT / "src"))
from inference_lab.models import (MACRO_X, LOG_X, load_macro, fit_ols, coefficient_rows,
    diagnostics, stationarity, fit_ar_errors, temporal_validation)
from inference_lab.figures import make_figures, credit_figure
from inference_lab.models import credit_partition, lagged_credit_validation

def save(frame, name):
    pd.DataFrame(frame).to_csv(ROOT / "results" / "tables" / name, index=False, float_format="%.10g")

def education(path):
    d = pd.read_csv(path)
    d = d.loc[d.region.eq("other")].copy()
    if len(d) != 3796 or d.isna().any().any():
        raise ValueError("Education replication requires 3,796 complete non-West observations")
    for v in ["education", "score", "unemp", "wage"]:
        if (d[v] <= 0).any():
            raise ValueError(f"Cannot log {v}")
        d["log_" + v] = np.log(d[v])
    for v, category in [("gender", "female"), ("fcollege", "yes"), ("mcollege", "yes"),
                        ("home", "yes"), ("urban", "yes"), ("income", "high")]:
        d[v + "_indicator"] = d[v].eq(category).astype(float)
    for category in ["afam", "hispanic"]:
        d["ethnicity_" + category] = d.ethnicity.eq(category).astype(float)
    x = ["score", "unemp", "wage", "distance"]
    controls = ["gender_indicator", "fcollege_indicator", "mcollege_indicator", "home_indicator",
                "urban_indicator", "income_indicator", "ethnicity_afam", "ethnicity_hispanic", "tuition"]
    fits = {"levels": fit_ols(d, "education", x),
            "logs": fit_ols(d, "log_education", ["log_score", "log_unemp", "log_wage"]),
            "expanded": fit_ols(d, "education", x + controls)}
    d["score_centered_sq"] = (d.score - d.score.mean()) ** 2
    fits["expanded_quadratic"] = fit_ols(d, "education", x + controls + ["score_centered_sq"])
    rows, joint = [], []
    for name, r in fits.items():
        rows += coefficient_rows(r, "education", name, ("OLS", "HC3"))
    for cov in ["OLS", "HC3"]:
        r = fits["levels"]
        r = r if cov == "OLS" else r.get_robustcov_results(cov_type="HC3", use_t=True)
        f = r.f_test("unemp=0, wage=0")
        joint.append(dict(covariance=cov, f_statistic=float(np.asarray(f.fvalue).item()),
                          pvalue=float(f.pvalue), df_num=f.df_num, df_denom=f.df_denom))
    save(joint, "education_joint_test.csv")
    beta = fits["logs"].params["log_score"]
    summary = dict(n=len(d), mean_education=d.education.mean(), mean_score=d.score.mean(),
                   correlation_score=d.education.corr(d.score), correlation_unemp=d.education.corr(d.unemp),
                   score_elasticity=beta, plug_in_marginal_effect=beta*d.education.mean()/d.score.mean(),
                   caveat="Plug-in at arithmetic sample means; not an estimated average marginal effect")
    return rows, summary

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--education", type=Path, help="Local AER CollegeDistance CSV")
    args = parser.parse_args()
    for p in ["results/tables", "results/figures", "results/metadata"]:
        (ROOT / p).mkdir(parents=True, exist_ok=True)
    d = load_macro(ROOT / "data/source/singapore_1975_2020.csv")
    fits = {"ratio": fit_ols(d, "fdi_gdp", MACRO_X),
            "nominal_log": fit_ols(d, "log_amount", LOG_X),
            "ratio_trend": fit_ols(d, "fdi_gdp", MACRO_X + ["trend"]),
            "nominal_log_trend": fit_ols(d, "log_amount", LOG_X + ["trend"]),
            "ratio_log": fit_ols(d, "log_ratio", MACRO_X)}
    delta = d[["fdi_gdp", "gdp_growth", "trade", "inflation", "log_credit"]].diff().add_prefix("d_")
    fits["ratio_differences"] = fit_ols(delta, "d_fdi_gdp", ["d_gdp_growth", "d_trade", "d_inflation", "d_log_credit"])
    rows, diagnostic_rows, vif_rows, fit_rows = [], [], [], []
    for name, r in fits.items():
        rows += coefficient_rows(r, "singapore", name, ("OLS", "HC3", "HAC1", "HAC2", "HAC4"))
        diag, vif = diagnostics(r, name)
        diagnostic_rows += diag
        vif_rows += vif
        fit_rows.append(dict(model=name, n=int(r.nobs), k=len(r.params), r_squared=r.rsquared,
                             adjusted_r_squared=r.rsquared_adj, aic_total=r.aic, bic_total=r.bic,
                             aic_per_observation=r.aic/r.nobs, sse=float(sum(r.resid**2))))
    stability = []
    for model, outcome, predictors in [("ratio", "fdi_gdp", MACRO_X), ("nominal_log", "log_amount", LOG_X)]:
        for i in range(len(d)):
            r = fit_ols(d.drop(d.index[i]), outcome, predictors)
            for term, value in r.params.items():
                stability.append(dict(model=model, omitted_year=int(d.year.iloc[i]), term=term, coefficient=value))
    save(stability, "leave_one_year_out.csv")
    sensitivity = []
    masks = {"full": d.year.ge(1975), "through_2019": d.year.le(2019),
             "through_2007": d.year.le(2007), "from_1985": d.year.ge(1985),
             "exclude_1998_2008_2009_2020": ~d.year.isin([1998, 2008, 2009, 2020])}
    for sample, mask in masks.items():
        r = fit_ols(d.loc[mask], "fdi_gdp", MACRO_X)
        sensitivity += coefficient_rows(r, "singapore", sample, ("HAC2",))
    save(sensitivity, "sample_sensitivity.csv")
    ar_summaries, ar_rows = [], []
    for p in [1, 2, 3]:
        summary, coefficients = fit_ar_errors(d, p)
        ar_summaries.append(summary)
        ar_rows += coefficients
    save(ar_summaries, "ar_error_comparison.csv")
    save(ar_rows, "ar_error_coefficients.csv")
    reported_ar = pd.read_csv(ROOT / "data/source/reported_ar_coefficients.csv")
    ar_audit = reported_ar.merge(pd.DataFrame(ar_rows), on=["model", "term"],
                                 suffixes=("_reported", "_computed"), validate="one_to_one")
    ar_audit["coefficient_absolute_error"] = (ar_audit.coefficient_reported-ar_audit.coefficient_computed).abs()
    ar_audit["se_absolute_error"] = (ar_audit.std_error_reported-ar_audit.std_error_computed).abs()
    ar_audit["within_numerical_tolerance"] = (ar_audit.coefficient_absolute_error.lt(.002) & ar_audit.se_absolute_error.lt(.002))
    save(ar_audit, "ar_replication_audit.csv")
    if len(ar_audit) != 24 or not ar_audit.within_numerical_tolerance.all():
        raise RuntimeError("AR-error numerical replication did not meet declared tolerance")
    save(diagnostics_frame := pd.DataFrame(diagnostic_rows), "diagnostics.csv")
    save(vif_rows, "vif.csv")
    save(fit_rows, "model_fit.csv")
    save(stationarity(d), "stationarity.csv")
    save(d.drop(columns=["trend"]).describe().reset_index(names="statistic"), "descriptive_statistics.csv")
    predictions, scores = temporal_validation(d)
    save(predictions, "temporal_predictions.csv")
    save(scores, "temporal_scores.csv")
    parts = credit_partition(d)
    comparison = lagged_credit_validation(d)
    save(parts, "credit_partition.csv")
    save(comparison, "credit_predictions.csv")
    credit_figure(ROOT, parts, comparison)
    education_summary = None
    if args.education:
        edu_rows, education_summary = education(args.education)
        rows += edu_rows
        (ROOT / "results/metadata/education_summary.json").write_text(json.dumps(education_summary, indent=2) + "\n", encoding="utf-8")
    coefficients = pd.DataFrame(rows)
    save(coefficients, "coefficients.csv")
    reported = pd.read_csv(ROOT / "data/source/reported_coefficients.csv")
    computed = coefficients.loc[coefficients.covariance.eq("OLS"), ["case", "model", "term", "coefficient", "std_error"]]
    replication = reported.merge(computed, on=["case", "model", "term"], suffixes=("_reported", "_computed"), how="inner", validate="one_to_one")
    replication["coefficient_absolute_error"] = (replication.coefficient_reported-replication.coefficient_computed).abs()
    replication["se_absolute_error"] = (replication.std_error_reported-replication.std_error_computed).abs()
    replication["within_rounding_tolerance"] = ((replication.coefficient_absolute_error < 1e-4) & (replication.se_absolute_error < 1e-4))
    save(replication, "replication_audit.csv")
    if len(replication) != (19 if args.education else 10) or not replication.within_rounding_tolerance.all():
        raise RuntimeError("Source replication did not meet declared tolerance")
    fitted = pd.DataFrame({"year": d.year, "ratio_actual": d.fdi_gdp, "ratio_fitted": fits["ratio"].fittedvalues,
                           "ratio_residual": fits["ratio"].resid, "log_actual": d.log_amount,
                           "log_fitted": fits["nominal_log"].fittedvalues, "log_residual": fits["nominal_log"].resid})
    save(fitted, "fitted_values.csv")
    make_figures(ROOT, d, fits, coefficients, scores, pd.DataFrame(stability))
    tracked_inputs = [ROOT / "data/source" / name for name in
                      ["singapore_1975_2020.csv", "reported_coefficients.csv", "reported_ar_coefficients.csv"]]
    hashes = {str(p.relative_to(ROOT)).replace("\\", "/"): hashlib.sha256(p.read_bytes()).hexdigest() for p in tracked_inputs}
    metadata = dict(analysis_version="1.1.0", python=platform.python_version(),
                    dependencies={p: importlib.metadata.version(p) for p in ["numpy", "pandas", "scipy", "statsmodels", "matplotlib"]},
                    input_sha256=hashes, education_executed=bool(args.education),
                    replication_terms=len(replication), replication_tolerance=0.0001,
                    ar_replication_terms=len(ar_audit), ar_numerical_tolerance=0.002,
                    temporal_validation="Conditional predictions with current-year inputs and a separate lagged-input credit comparison, 2001-2020",
                    specifications="Exploratory extensions chosen after reviewing source findings; not preregistered")
    if args.education:
        metadata["education_input_sha256"] = hashlib.sha256(args.education.read_bytes()).hexdigest()
    (ROOT / "results/metadata/run.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(metadata, indent=2))
    print(scores.to_string(index=False))

if __name__ == "__main__":
    main()
