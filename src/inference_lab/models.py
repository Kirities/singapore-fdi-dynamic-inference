"""Transparent estimators and diagnostics; no automatic specification selection."""
import warnings
import inspect
import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.diagnostic import (
    acorr_breusch_godfrey, acorr_ljungbox, het_breuschpagan,
    het_white, linear_reset, breaks_cusumolsresid,
)
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson
from statsmodels.tsa.stattools import adfuller, kpss
from statsmodels.tsa.statespace.sarimax import SARIMAX

MACRO_X = ["gdp_growth", "trade", "inflation", "private_credit"]
LOG_X = ["gdp_growth", "trade", "inflation", "log_credit"]

def tuple_result(function, *args, **kwargs):
    # Explicitly retain tuple outputs on statsmodels 0.15+, while supporting 0.14.
    if "result_object" in inspect.signature(function).parameters:
        kwargs["result_object"] = False
    return function(*args, **kwargs)

def load_macro(path):
    d = pd.read_csv(path)
    expected = ["year", "inflation", "gdp_growth", "trade", "private_credit", "fdi_usd_million", "fdi_gdp"]
    if list(d.columns) != expected or len(d) != 46:
        raise ValueError("Expected the seven-column, 46-year source table")
    if d.isna().any().any() or not np.array_equal(d.year.to_numpy(), np.arange(1975, 2021)):
        raise ValueError("Incomplete, unsorted, duplicated or nonconsecutive annual sample")
    for c in ["private_credit", "fdi_usd_million", "fdi_gdp"]:
        if (d[c] <= 0).any():
            raise ValueError(f"Nonpositive observations prohibit log({c})")
    d["log_credit"] = np.log(d.private_credit)
    d["log_amount"] = np.log(d.fdi_usd_million)
    d["log_ratio"] = np.log(d.fdi_gdp)
    d["trend"] = d.year - 1975
    return d

def fit_ols(d, outcome, predictors):
    frame = d[[outcome] + predictors].dropna()
    x = sm.add_constant(frame[predictors], has_constant="add")
    if np.linalg.matrix_rank(x) < x.shape[1]:
        raise ValueError("Rank deficient model")
    return sm.OLS(frame[outcome], x).fit()

def coefficient_rows(result, case, model, covariances=("OLS", "HC3", "HAC2")):
    rows = []
    for cov in covariances:
        if cov == "OLS":
            r = result
        elif cov == "HC3":
            r = result.get_robustcov_results(cov_type="HC3", use_t=True)
        elif cov.startswith("HAC"):
            r = result.get_robustcov_results(cov_type="HAC", maxlags=int(cov[3:]),
                                           use_correction=True, use_t=True)
        else:
            raise ValueError(cov)
        ci = np.asarray(r.conf_int())
        for j, term in enumerate(result.model.exog_names):
            rows.append(dict(case=case, model=model, covariance=cov, term=term,
                             coefficient=float(np.asarray(r.params)[j]),
                             std_error=float(np.asarray(r.bse)[j]), pvalue=float(np.asarray(r.pvalues)[j]),
                             ci_low=float(ci[j, 0]), ci_high=float(ci[j, 1]), n=int(r.nobs),
                             df_resid=int(r.df_resid)))
    return rows

def diagnostics(result, model):
    e, x = result.resid, result.model.exog
    rows = []
    for name, values in [
        ("Breusch-Pagan", het_breuschpagan(e, x, robust=False)),
        ("Koenker-BP", het_breuschpagan(e, x, robust=True)),
        ("White", het_white(e, x)),
        ("Breusch-Godfrey(2)", tuple_result(acorr_breusch_godfrey, result, nlags=2)),
    ]:
        rows.append(dict(model=model, test=name, statistic=values[0], pvalue=values[1],
                         f_statistic=values[2], f_pvalue=values[3]))
    reset = linear_reset(result, power=3, use_f=True)
    rows.append(dict(model=model, test="RESET(2,3)", statistic=float(np.asarray(reset.fvalue).item()),
                     pvalue=float(reset.pvalue)))
    c = breaks_cusumolsresid(e, ddof=x.shape[1])
    rows.append(dict(model=model, test="CUSUM", statistic=c[0], pvalue=c[1]))
    rows.append(dict(model=model, test="Durbin-Watson", statistic=durbin_watson(e), pvalue=np.nan))
    vifs = [dict(model=model, term=term, vif=variance_inflation_factor(x, j))
            for j, term in enumerate(result.model.exog_names) if term != "const"]
    return rows, vifs

def stationarity(d):
    rows = []
    for variable in ["fdi_gdp", "log_ratio", "log_amount", "gdp_growth", "trade", "inflation", "log_credit"]:
        for transform in ["level", "difference"]:
            x = d[variable] if transform == "level" else d[variable].diff().dropna()
            for deterministic in ["c", "ct"]:
                a = tuple_result(adfuller, x, maxlag=4, regression=deterministic, autolag="AIC")
                with warnings.catch_warnings(record=True) as caught:
                    warnings.simplefilter("always")
                    k = tuple_result(kpss, x, regression=deterministic, nlags="auto")
                rows.append(dict(variable=variable, transform=transform, deterministic=deterministic,
                                 adf_statistic=a[0], adf_pvalue=a[1], adf_lags=a[2], adf_n=a[3],
                                 kpss_statistic=k[0], kpss_pvalue=k[1], kpss_lags=k[2],
                                 kpss_warning=" | ".join(str(w.message) for w in caught)))
    return pd.DataFrame(rows)

def fit_ar_errors(d, p):
    # Rescale exogenous variables for numerical conditioning. Constant is unscaled.
    raw = d[LOG_X]
    means, scales = raw.mean(), raw.std(ddof=0)
    x = sm.add_constant((raw - means) / scales, has_constant="add")
    r = SARIMAX(d.log_amount.to_numpy(), exog=x, order=(p, 0, 0), trend="n",
                enforce_stationarity=True, enforce_invertibility=True).fit(disp=False, maxiter=2000)
    innovations = np.asarray(r.filter_results.standardized_forecasts_error[0])[p:]
    lb = acorr_ljungbox(innovations, lags=[6, 10], model_df=p, return_df=True)
    # Convert MLE coefficients and covariance to original regressor units.
    names = list(r.param_names)
    transform = np.eye(len(names))
    for term in LOG_X:
        j = names.index(term)
        transform[j, j] = 1 / scales[term]
        transform[0, j] = -means[term] / scales[term]
    beta = transform @ np.asarray(r.params)
    covariance = transform @ np.asarray(r.cov_params()) @ transform.T
    rows = [dict(model=f"AR({p}) errors", term=term, coefficient=beta[j],
                 std_error=float(np.sqrt(covariance[j, j]))) for j, term in enumerate(names)]
    summary = dict(model=f"AR({p}) errors", n=int(r.nobs), loglik=r.llf, aic=r.aic, bic=r.bic,
                   converged=bool(r.mle_retvals["converged"]),
                   min_ar_root=float(np.min(np.abs(r.arroots))),
                   ljung_box_6_p=float(lb.loc[6, "lb_pvalue"]),
                   ljung_box_10_p=float(lb.loc[10, "lb_pvalue"]))
    return summary, rows

def temporal_validation(d, minimum_train=26):
    """Expanding-window conditional prediction; current-year X is assumed observed."""
    rows = []
    for i in range(minimum_train, len(d)):
        train, test = d.iloc[:i].copy(), d.iloc[[i]].copy()
        predictions = {"historical_mean": train.fdi_gdp.mean(), "last_observation": train.fdi_gdp.iloc[-1]}
        for name, outcome, predictors in [
            ("ratio_levels", "fdi_gdp", MACRO_X),
            ("ratio_trend", "fdi_gdp", MACRO_X + ["trend"]),
            ("ratio_log_smearing", "log_ratio", MACRO_X),
        ]:
            r = fit_ols(train, outcome, predictors)
            x = sm.add_constant(test[predictors], has_constant="add")
            prediction = float(np.asarray(r.predict(x))[0])
            if outcome == "log_ratio":
                prediction = np.exp(prediction) * np.exp(r.resid).mean()
            predictions[name] = prediction
        for name, pred in predictions.items():
            rows.append(dict(year=int(test.year.iloc[0]), train_end=int(train.year.iloc[-1]),
                             train_n=len(train), model=name, actual=float(test.fdi_gdp.iloc[0]),
                             prediction=float(pred), error=float(test.fdi_gdp.iloc[0] - pred)))
    predictions = pd.DataFrame(rows)
    scores = predictions.groupby("model").agg(n=("error", "size"),
        rmse=("error", lambda x: float(np.sqrt(np.mean(x ** 2)))),
        mae=("error", lambda x: float(np.mean(np.abs(x))))).reset_index()
    return predictions, scores


def credit_partition(d):
    """Orthogonally partition partial credit variation along residual time."""
    controls = MACRO_X[:-1]
    x, y, t = [fit_ols(d, key, controls).resid for key in
               ("private_credit", "fdi_gdp", "trend")]
    projection = t * ((t @ x) / (t @ t))
    rows = []
    for component, z in [("time", projection), ("remaining", x - projection)]:
        rows.append(dict(component=component, weight=(z @ z)/(x @ x),
                         slope=(z @ y)/(z @ z), contribution=(z @ y)/(x @ x)))
    return pd.DataFrame(rows)


def lagged_credit_validation(d, minimum_train=25):
    """Evaluate the incremental predictive content of credit at two information sets."""
    lag = d[["fdi_gdp", *MACRO_X]].shift().add_prefix("lag_")
    frame = d.join(lag).iloc[1:]
    rows = []
    for timing in ["lagged", "current"]:
        prefix = "lag_" if timing == "lagged" else ""
        controls = ["trend", "lag_fdi_gdp", *[prefix + x for x in MACRO_X[:-1]]]
        for i in range(minimum_train, len(frame)):
            target = frame.iloc[i]
            row = dict(timing=timing, year=int(target.year), actual=target.fdi_gdp)
            for label, columns in [("restricted", controls),
                                   ("extended", controls + [prefix + "private_credit"])]:
                fit = fit_ols(frame.iloc[:i], "fdi_gdp", columns)
                row[label] = fit.params.const + target[columns] @ fit.params[columns]
            a, b = (target.fdi_gdp - row[k] for k in ["restricted", "extended"])
            rows.append(dict(**row, squared_gain=a*a-b*b, absolute_gain=abs(a)-abs(b)))
    return pd.DataFrame(rows)
