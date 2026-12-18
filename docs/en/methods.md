# Methods and estimator conventions

[简体中文](../zh-CN/methods.md) · [Main report](report.md)

## 1. Estimation and units

For full-rank design matrix \(X\), the OLS estimator is \(\widehat\beta=(X'X)^{-1}X'y\). The implementation delegates numerical fitting to statsmodels rather than explicitly inverting \(X'X\). Every model includes an intercept. Missing observations are rejected at source ingestion; the differenced model necessarily loses its first observation and has 45 rows.

The baseline ratio model estimates percentage-point changes in FDI/GDP. An increase from credit/GDP = 90 to 100 is a ten-percentage-point increase, with fitted outcome difference \(10\widehat\beta_c\). It is not a ten-percent proportional increase. In the nominal log model, a one-percentage-point regressor increase has fitted proportional change \(100[\exp(\widehat\alpha_j)-1]\%\). For the original growth coefficient 0.096918, the familiar 9.6918% approximation is smaller than the exact approximately 10.18% finite change.

For the log-credit slope, a 1% relative increase in credit/GDP has exact fitted proportional change

$$100\left[(1.01)^{\widehat\alpha_c}-1\right]\%.$$

The coefficient 7.689835 is a local elasticity, not the exact percentage response to an arbitrary finite change. These transformations describe the fitted log scale. Interpreting them as changes in the arithmetic conditional mean requires assumptions about the conditional distribution of the error and the retransformation factor.

## 2. Covariance estimators

Conventional covariance is \(\widehat\sigma^2(X'X)^{-1}\), with \(\widehat\sigma^2=\widehat u'\widehat u/(n-k)\), where \(k\) includes the intercept. HC3 uses leverage-adjusted squared residuals:

$$
\widehat V_{HC3}=(X'X)^{-1}\left[\sum_t x_tx_t'\frac{\widehat u_t^2}{(1-h_{tt})^2}\right](X'X)^{-1}.
$$

For HAC, define \(z_t=x_t\widehat u_t\). The unnormalised Bartlett meat at bandwidth \(L\) is

$$
S_L=\sum_tz_tz_t'+\sum_{\ell=1}^{L}\left(1-\frac{\ell}{L+1}\right)
\sum_{t=\ell+1}^{n}(z_tz_{t-\ell}'+z_{t-\ell}z_t').
$$

The reported covariance is \(\frac n{n-k}(X'X)^{-1}S_L(X'X)^{-1}\). The main display uses \(L=2\), alongside \(L=1,4\) sensitivity. Confidence intervals and p-values use a t reference with \(n-k\) degrees of freedom (`use_t=True`). These are approximation conventions, not exact small-sample guarantees under general serial dependence. A numerical test independently constructs the Bartlett sandwich and checks agreement with the implementation. [Newey–West paper record](https://www.nber.org/papers/t0055); [statsmodels covariance API](https://www.statsmodels.org/dev/generated/statsmodels.regression.linear_model.OLSResults.get_robustcov_results.html)

Robust covariance changes uncertainty, not OLS point estimates. It cannot repair omitted variables, reverse causality, an incorrect mean function, measurement error or a spurious trend relationship. HC3 also does not account for clustered errors.

## 3. Mean-function sensitivity

The trend variable is \(t=\mathrm{year}-1975\). Both baseline specifications are re-estimated with this additional regressor. The ratio-log extension instead fits \(\log y_t\) on the four original level regressors; this provides an alternative functional form for the same underlying outcome concept.

The differences model is

$$
\Delta y_t=\delta_0+\delta_g\Delta g_t+\delta_o\Delta o_t+
\delta_\pi\Delta\pi_t+\delta_c\Delta\log c_t+e_t.
$$

Thus \(\Delta g_t\) is a change in the GDP growth rate, not the GDP growth rate itself. Likewise, \(\delta_c\) measures FDI/GDP percentage-point changes per log-point credit change. A 1% credit change corresponds approximately to \(0.01\delta_c\) outcome percentage points. Because this is a different estimand and has adverse residual diagnostics, it is not treated as a preferred model automatically.

## 4. Diagnostics and null hypotheses

| Procedure | Null / purpose | Implementation and limits |
|---|---|---|
| BP | Constant error variance against variance linked to regressors | Classical normality-based LM, `robust=False` |
| Koenker-BP | Same variance restriction with studentised LM | `robust=True`; still asymptotic |
| White | Constant variance against fitted quadratic variance basis | Squares/interactions; many restrictions relative to n = 46 |
| BG(2) | No residual serial correlation through two lags | Both LM and auxiliary F statistics retained |
| Durbin–Watson | Descriptive first-order residual-dependence statistic | No automatic p-value or guessed critical bounds |
| RESET | No omitted fitted-value powers 2 and 3 | Conventional F form; not robust to every error violation |
| CUSUM | Residual-based parameter stability under maintained assumptions | Residual degrees-of-freedom correction |
| VIF | Auxiliary-regression dependence | \(1/(1-R_j^2)\); no universal threshold establishing validity |
| ADF | Unit root | Intercept and trend variants; AIC chooses 0–4 lags |
| KPSS | Level/trend stationarity | Automatic bandwidth; table-boundary warnings preserved |

ADF and KPSS p-values cannot be interpreted with the same null. KPSS values at 0.01 or 0.10 can be tabulation bounds, rather than exact probabilities. The `kpss_warning` column records the direction of the boundary. Failure to reject any diagnostic is evidence about its tested restriction and power, not certification of all regression assumptions. The diagnostic family is exploratory and no familywise multiplicity correction is claimed.

## 5. Autoregressive errors

The dynamic candidates retain the nominal log mean function and model

$$v_t=\sum_{j=1}^{p}\rho_jv_{t-j}+\eta_t,\qquad p\in\{1,2,3\}.$$

SARIMAX uses the regressors, including an explicit constant, as `exog`, with no separate trend term, no differencing and no moving-average component. `enforce_stationarity=True` is used. Regressors are standardised for numerical optimisation and the coefficients and covariance transformed back to original units. All candidates use 46 observations. Optimisation allows up to 2,000 iterations; convergence flags and minimum AR-root moduli are reported. The roots are roots of the AR polynomial; stationarity corresponds to modulus greater than one, whereas EViews displays their reciprocals.

The AIC is \(-2\ell+2K\), where \(K\) includes regression slopes, intercept, AR parameters and innovation variance. Total AIC divided by n reproduces the source's per-observation convention. Likelihoods and information criteria are compared only within aligned outcome/sample definitions. MLE parameter standard errors are the state-space implementation's default outer-product-of-gradients covariance, unlike the HAC OLS intervals. Near-boundary persistence and alternative initialisation/optimiser choices can affect finite-sample precision.

Ljung–Box tests use standardised one-step-ahead innovation errors, omit the first p values and evaluate lags 6 and 10 with `model_df=p`. The degrees-of-freedom adjustment is a conventional approximation; it does not account fully for exogenous-regressor estimation or near-unit persistence. It is a diagnostic stress test, not an exact post-selection test. [SARIMAX reference](https://www.statsmodels.org/stable/generated/statsmodels.tsa.statespace.sarimax.SARIMAX.html)

## 6. Temporal evaluation and retransformation

For each evaluation year \(T\), regression parameters and preprocessing are estimated on years strictly earlier than \(T\). The first training sample contains 1975–2000; evaluation ends in 2020. Current-year explanatory variables are observed inputs, so the exercise measures conditional prediction, not operational forecasting.

The log-ratio prediction uses the training-only smearing estimate

$$\widehat y_T=\exp(x_T'\widehat\beta_{<T})\frac1{n_{<T}}\sum_{t<T}\exp(\widehat u_t).$$

This global correction is appropriate as a practical retransformation rule, but it need not recover a heterogeneous conditional mean if the residual exponential moment depends on covariates. RMSE and MAE are computed on FDI/GDP percentage points for all rules. No shuffled split or future outcome enters fitting; a test perturbs future outcomes and verifies earlier predictions remain unchanged. Covariate release lags, vintage revisions and structural changes remain outside this evaluation. [Duan's smearing method](https://doi.org/10.1080/01621459.1983.10478017)

## 7. Numerical audit and scope of verification

The OLS audit uses an absolute 0.0001 tolerance on each coefficient and standard error. The AR audit uses 0.002 to allow different finite numerical optima on the rounded source data. These are declared engineering tolerances, not statistical significance thresholds. Both underlying discrepancies are saved, so passing a tolerance never hides the numerical differences.

The empirical tests additionally verify source means, fail-closed ingestion, finite-sample HAC algebra, temporal ordering and AR convergence/stationarity. They establish consistency of the implemented calculations with recorded inputs and conventions. They do not constitute independent upstream-data validation, human peer review or proof of causal assumptions.

## Partial credit variation and nested predictions

Let $M$ residualise against an intercept, growth, trade and inflation. Write $x=Mc$, $z=Mt$, $r=My$, $a=z(z'x)/(z'z)$ and $b=x-a$. Orthogonality gives

$$
\hat\beta_c=\frac{x'r}{x'x}
=\sum_{h\in\{a,b\}}\frac{h'h}{x'x}\frac{h'r}{h'h},
\qquad \hat\beta_{c,\mathrm{trend}}=\frac{b'r}{b'b}.
$$

The second equality for the adjusted model follows because $b$ is orthogonal to all controls including time. The projection slope is a ratio along a single time direction. Its weighted contribution is an accounting identity, with no separate inference on a time effect.

For target year $t$, fit both nested equations on 1976 through $t-1$. Predictors are $1,t,y_{t-1},g_{t-j},o_{t-j},\pi_{t-j}$ with $c_{t-j}$ added to the extended equation. The index $j$ equals one for prior inputs and zero for conditional inputs. Report cumulative gains $\sum_{s=2001}^{t}(e_{R,s}^2-e_{E,s}^2)$ with errors defined as actual minus predicted. Positive values favour the extended model. These are raw forecast losses including estimation cost. Dependence, nesting and only 20 targets limit formal comparisons.
