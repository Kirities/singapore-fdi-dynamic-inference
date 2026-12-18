from pathlib import Path
import numpy as np
import pandas as pd
import pytest
from inference_lab.models import load_macro, fit_ols, coefficient_rows, temporal_validation, MACRO_X

ROOT = Path(__file__).resolve().parents[1]

def test_source_observations_reproduce_reported_summary_and_coefficients():
    d = load_macro(ROOT / "data/source/singapore_1975_2020.csv")
    np.testing.assert_allclose(d[["fdi_gdp", "gdp_growth", "trade", "inflation", "private_credit"]].mean(),
        [14.32109, 6.217174, 347.9213, 1.987174, 92.53217], atol=5e-6, rtol=0)
    r = fit_ols(d, "fdi_gdp", MACRO_X)
    np.testing.assert_allclose(r.params, [-33.62627, .689946, .048337, -.630768, .303613], atol=5e-6, rtol=0)
    assert r.rsquared == pytest.approx(.644984, abs=5e-7)

def test_hac_matches_independent_bartlett_sandwich():
    d = load_macro(ROOT / "data/source/singapore_1975_2020.csv")
    r = fit_ols(d, "fdi_gdp", MACRO_X)
    x, residual = r.model.exog, np.asarray(r.resid)
    score = x * residual[:, None]
    meat = score.T @ score
    for lag in [1, 2]:
        cross = score[lag:].T @ score[:-lag]
        meat += (1 - lag / 3) * (cross + cross.T)
    bread = np.linalg.inv(x.T @ x)
    covariance = bread @ meat @ bread * len(x) / (len(x) - x.shape[1])
    expected_se = np.sqrt(np.diag(covariance))
    actual = pd.DataFrame(coefficient_rows(r, "singapore", "ratio", ("HAC2",)))
    np.testing.assert_allclose(actual.std_error, expected_se, atol=1e-9, rtol=1e-8)

@pytest.mark.parametrize("problem", ["year", "missing", "nonpositive"])
def test_invalid_source_data_fail_closed(tmp_path, problem):
    d = pd.read_csv(ROOT / "data/source/singapore_1975_2020.csv")
    if problem == "year":
        d.loc[1, "year"] = 1975
    elif problem == "missing":
        d.loc[0, "trade"] = np.nan
    else:
        d.loc[0, "fdi_gdp"] = 0
    p = tmp_path / "bad.csv"
    d.to_csv(p, index=False)
    with pytest.raises(ValueError):
        load_macro(p)

def test_conditional_predictions_do_not_use_future_outcomes():
    d = load_macro(ROOT / "data/source/singapore_1975_2020.csv")
    first, _ = temporal_validation(d)
    altered = d.copy()
    altered.loc[altered.year.ge(2010), "fdi_gdp"] += 100
    altered.loc[altered.year.ge(2010), "log_ratio"] = np.log(altered.loc[altered.year.ge(2010), "fdi_gdp"])
    second, _ = temporal_validation(altered)
    np.testing.assert_allclose(first.loc[first.year.le(2010), "prediction"],
                               second.loc[second.year.le(2010), "prediction"])
    assert (first.train_end < first.year).all()
    assert (first.groupby("model").size() == 20).all()

def test_stored_replication_and_ar_convergence():
    audit = pd.read_csv(ROOT / "results/tables/replication_audit.csv")
    assert len(audit) in (10, 19)
    assert audit.within_rounding_tolerance.all()
    ar = pd.read_csv(ROOT / "results/tables/ar_replication_audit.csv")
    assert len(ar) == 24 and ar.within_numerical_tolerance.all()
    fit = pd.read_csv(ROOT / "results/tables/ar_error_comparison.csv")
    assert fit.converged.all()
    assert (fit.min_ar_root > 1).all()
def test_credit_partition_recovers_both_slopes():
    from inference_lab.models import credit_partition
    d = load_macro(ROOT / "data/source/singapore_1975_2020.csv")
    parts = credit_partition(d)
    assert parts.weight.sum() == pytest.approx(1)
    assert parts.contribution.sum() == pytest.approx(fit_ols(d, "fdi_gdp", MACRO_X).params.private_credit)
    adjusted = fit_ols(d, "fdi_gdp", MACRO_X + ["trend"])
    assert parts.slope.iloc[1] == pytest.approx(adjusted.params.private_credit)


def test_lagged_information_excludes_target_row():
    from inference_lab.models import lagged_credit_validation
    d = load_macro(ROOT / "data/source/singapore_1975_2020.csv")
    base = lagged_credit_validation(d)
    assert len(base) == 40 and base.year.min() == 2001
    d.loc[d.year.eq(2020), MACRO_X + ["fdi_gdp"]] += 500
    changed = lagged_credit_validation(d)
    for col in ["extended", "restricted"]:
        np.testing.assert_allclose(base[col][:20], changed[col][:20])
