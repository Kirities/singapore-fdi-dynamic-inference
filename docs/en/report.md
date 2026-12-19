# Autoregressive Error Modeling and HAC-Robust Inference for Singapore FDI

*Financial depth, trend sensitivity and out-of-sample prediction, 1975–2020*

[简体中文](../zh-CN/report.md) · [Repository overview](../../README.md)

**Keywords**  Foreign direct investment · Serial correlation · HAC inference

## Abstract

Across 46 annual observations for Singapore (1975–2020), a 10 percentage point difference in private credit relative to GDP corresponds to **3.04 percentage points** more net FDI inflows relative to GDP, holding growth, trade openness and inflation constant. Adding a linear time trend reduces the estimated difference to **0.79 percentage points**.

Trade openness is sensitive to how uncertainty is estimated. The coefficient stays at 0.0483, while the p-value ranges from 0.0371 with conventional standard errors to 0.1698 with HC3 and 0.0772 with HAC(2). GDP growth shows a positive association with FDI intensity under all three approaches.

A partial regression decomposition attributes 77.08% of residual credit variation to linear time after adjustment for growth, trade and inflation. Does credit still improve predictions beyond these controls, time and lagged FDI? In 2001–2020, using prior-year inputs, adding credit raises RMSE from 6.336 to 6.495 percentage points. The additional loss in 2008 alone exceeds the net deterioration over all 20 years.

## 1. Common trends and annual variation

Credit and FDI can both rise as an economy develops. Including a linear time trend shifts the comparison toward years in which credit and FDI deviate from their respective long-run paths.

FDI is a balance-of-payments measure encompassing investment relationships rather than a direct measure of newly installed productive capital. The World Bank indicator includes equity investment, reinvested earnings and other capital components. A ratio to GDP describes investment intensity; a current-dollar amount describes nominal scale. These are distinct outcomes, and neither alone measures the welfare consequences of capital inflows. [World Bank FDI metadata](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/BX.KLT.DINV.WD.GD.ZS)

Financial depth may influence location choices through access to finance, while incoming investment can itself increase demand for domestic credit. The location component of the eclectic framework motivates the first channel. Sectoral differences in financing needs make the aggregate coefficient sensitive to investment composition. [Dunning, 1988](https://doi.org/10.1057/palgrave.jibs.8490372) [Walsh and Yu, 2010](https://doi.org/10.5089/9781455202218.001)

The analysis first holds the regression equation fixed to compare confidence intervals across covariance estimators. It then examines how trends, first differences and autoregressive errors change the estimated credit association.

## 2. Data reconstruction and measurement

The macro sample contains every year from 1975 through 2020, inclusive. The underlying source attributes its observations to World Development Indicators (WDI), but no original download file or vintage identifier accompanies the PDF. The frozen CSV is consequently a transcription of its page-58 table. Six variables are preserved without interpolation, trimming or replacement: FDI/GDP, FDI in USD million, GDP growth, trade/GDP, CPI inflation and domestic private credit/GDP. Data definitions and indicator mappings appear in [the data note](data.md). The [WDI comparison](data.md) found 21 of 276 values outside rounding tolerance. Using the later release moved the HAC(2) p-value for trade from 0.0772 to 0.0809.

The mean FDI/GDP ratio is 14.3211%, mean trade/GDP is 347.9213%, mean GDP growth is 6.2172%, mean inflation is 1.9872%, and mean credit/GDP is 92.5322%. The last two variables should not be interpreted as comprehensive measures of price uncertainty and financial-system quality. Domestic private credit is a depth proxy, and its association can also reflect credit cycles or common economic expansion. [World Bank credit metadata](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/FS.AST.PRVT.GD.ZS)

![Six observed annual macroeconomic series for Singapore, with separate units and axes](../../results/figures/01_macro_series.png)

The nominal amount ranges from USD 230.69 million to USD 106,174.19 million. Its logarithm is taken after measuring the amount in millions. Converting to dollars adds a constant to the logged dependent variable and changes the intercept; it leaves slope estimates and residuals unchanged. Changing from nominal amounts to GDP-normalised intensity is substantively different and can change every slope.

FDI, trade and credit all enter as ratios to GDP. A fall in GDP can raise all three ratios even with unchanged numerators. Distinguishing this mechanical covariance from financing effects requires independent variation in credit supply.

## 3. Empirical design

Let \(y_t\) denote FDI/GDP, \(g_t\) real GDP growth, \(o_t\) trade/GDP, \(\pi_t\) inflation, \(c_t\) private credit/GDP and \(a_t\) nominal FDI in USD million. The reproduced specifications are

$$
y_t=\beta_0+\beta_g g_t+\beta_o o_t+\beta_\pi\pi_t+\beta_c c_t+u_t,
$$

$$
\log a_t=\alpha_0+\alpha_g g_t+\alpha_o o_t+\alpha_\pi\pi_t+\alpha_c\log c_t+v_t.
$$

The first model has an outcome and regressors expressed in percentage points. Its slopes measure changes in FDI/GDP percentage points. In the second, growth, openness and inflation have semi-elasticity interpretations, while the credit coefficient is a log-log elasticity of the fitted conditional scale. An elasticity interpretation is not a causal interpretation. Exact finite changes use exponentiation, as detailed in [the methods appendix](methods.md).

The uncertainty comparison holds the sample, regressors and OLS coefficients fixed. Conventional covariance is compared with HC3 and Bartlett HAC at lags 1, 2 and 4. HAC(2) is the central display convention; the other bandwidths remain visible to avoid treating one arbitrary lag as definitive. Robust OLS intervals use residual-degree-of-freedom t critical values and a finite-sample correction for HAC. Their finite-sample validity is approximate, particularly with 46 observations. [Newey and West](https://www.nber.org/papers/t0055)

Mean-function extensions add a linear time trend to both baseline models, fit log FDI/GDP on the original level regressors, and difference FDI/GDP together with growth, openness, inflation and log credit. Differencing changes the question to co-movement in annual changes; it is not a mechanical cure for every time-series issue. AR(1), AR(2) and AR(3) errors are fitted by stationary state-space maximum likelihood to the nominal log specification, with comparable observations and parameter-count conventions.

ADF and KPSS screens use both intercept-only and intercept-plus-trend deterministic terms. ADF selects among zero to four augmentation lags by AIC; KPSS uses its automatic truncation rule. The tests have different null hypotheses and limited sample information. No cointegration or long-run structural relationship is declared. The diagnostic suite also includes BP, Koenker-BP, White, BG(2), RESET and residual CUSUM. Complete results, including unfavourable diagnostics, are retained.

The specification comparisons are exploratory and use a common historical sample.

## 4. Replication and baseline inference

The [replication audit](../../results/tables/replication_audit.csv) matches ten macro and nine education coefficients and their standard errors to within 0.00001, against a tolerance of 0.0001.

| Baseline ratio-model regressor | Estimate | Conventional p | HAC(2) 95% interval | HAC(2) p |
|---|---:|---:|---:|---:|
| GDP growth | 0.689946 | 0.0024 | [0.2451, 1.1348] | 0.0032 |
| Trade/GDP | 0.048337 | 0.0371 | [−0.0055, 0.1022] | 0.0772 |
| Inflation | −0.630768 | 0.1096 | [−1.5364, 0.2748] | 0.1671 |
| Private credit/GDP | 0.303613 | <0.0001 | [0.2131, 0.3941] | <0.0001 |

The GDP growth coefficient implies that one additional percentage point of growth is associated with approximately 0.690 percentage points more FDI/GDP, conditional on the included regressors. Ten additional percentage points of trade/GDP correspond to approximately 0.483 percentage points more FDI/GDP. This scale translation matters because a 10-point change in an openness ratio is not a 10% proportional change in that ratio.

The trade result illustrates the difference between estimation and inference. The coefficient remains 0.048337 under every covariance estimator, but its p-value changes to 0.1698 under HC3 and 0.0772 under HAC(2). HAC lags 1 and 4 give p-values of 0.1094 and 0.0553. There is no stable 5% rejection across these reasonable conventions. The appropriate interpretation is a positive estimated association with specification-dependent precision, rather than an invariant determinant.

The nominal log and ratio models explain 85.60% and 64.50% of variation in their respective outcomes. Because the response scales differ, Section 7 evaluates competing predictions on a common FDI/GDP scale.

## 5. Time trends and financial-depth interpretation

The financial-depth result is strongly sensitive to the source of variation. In the nominal model, adding a linear trend reduces the log-credit coefficient from 7.6898 to 1.9699. The latter retains a HAC(2) 95% interval of [0.5975, 3.3422], but its magnitude is much smaller. In the ratio model, the credit coefficient declines from 0.3036 to 0.0790 and its interval becomes [−0.0923, 0.2502], with p = 0.3570.

![The log-credit association falls after inclusion of a linear time trend; intervals use HAC(2)](../../results/figures/04_trend_sensitivity.png)

The price of removing common expansion is a loss of independent credit variation. The maximum variance inflation factor among regressors rises from 1.66 to 7.24. Section 7.1 quantifies how much of the original association lies along this time direction.

Stationarity screens reinforce the need for a qualified interpretation. For FDI/GDP, intercept-only ADF has p = 0.5242 and KPSS rejects level stationarity at its lower tabulation boundary. With a trend, ADF has p < 0.0001 while KPSS does not reject trend stationarity at the upper boundary. Log credit shows a similar dependence on the deterministic specification. For nominal log FDI, the trend ADF rejects a unit root but trend KPSS also rejects stationarity (p = 0.0237). These mixed results are inconsistent with assigning one integration order mechanically to every series. [ADF documentation](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html); [KPSS documentation](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.kpss.html)

The differenced ratio specification preserves a positive growth-change coefficient of 0.7444 (HAC(2) p = 0.0005), but its own diagnostics reveal problems: BG(2) p = 0.0008, White LM p = 0.0266 and Durbin–Watson approximately 3.0043. Differencing may introduce substantial negative dependence or otherwise expose an inadequate short-run mean function. This extension is therefore reported as a sensitivity result, not promoted as a fully validated replacement.

## 6. Residual dependence and autoregressive errors

Serial dependence differs sharply across outcomes. The ratio model has Durbin–Watson = 1.7491 and BG(2) LM p = 0.7511. For nominal log inflows, Durbin–Watson falls to 0.7361 and BG(2) LM p = 0.000114. RESET (p = 0.0377) and CUSUM (p = 0.0285) also point to possible misspecification and parameter instability.

![Residual paths and autocorrelations show substantial persistence in the nominal log specification](../../results/figures/03_residual_dependence.png)

| Nominal log model | Total AIC | Minimum AR-root modulus | Innovation Ljung–Box p, lag 6 | Lag 10 |
|---|---:|---:|---:|---:|
| AR(1) errors | 74.8074 | 1.0441 | 0.0177 | 0.0281 |
| AR(2) errors | 69.9369 | 1.0116 | 0.0617 | 0.0194 |
| AR(3) errors | 71.7095 | 1.0102 | 0.0549 | 0.0145 |

All three optimisations converge. AR(2) achieves the smallest AIC within this candidate set. Its total AIC divided by 46 is approximately 1.52037, aligning with the source's per-observation convention. The 24-parameter AR audit reproduces the source within the declared 0.002 tolerance for numerical MLE differences.

Under AR(2) errors the log-credit coefficient falls to 2.1767 with a standard error of 1.5035. Modelling persistence changes both the estimated elasticity and its precision.

The smallest AR root is very close to the unit circle, and the estimated AR coefficients sum to about 0.9837. The process is constrained stationary but highly persistent. Moreover, the lag-10 innovation test still rejects at 5% after the AR-order degrees-of-freedom adjustment. An AR(2) model can be preferable within a restricted likelihood comparison and still remain inadequate at longer horizons. Failure to reject at one lag is not proof that all serial correlation has been eliminated. [State-space regression with ARMA errors](https://www.statsmodels.org/stable/generated/statsmodels.tsa.statespace.sarimax.SARIMAX.html)

## 7. Sample sensitivity and conditional temporal evaluation

Leave-one-year-out paths and five explicit sample definitions assess dependence on individual observations and historical coverage. In the ratio model, GDP growth remains positive in the full sample, the sample through 2019, the sample through 2007, the sample beginning in 1985, and a sample excluding 1998, 2008, 2009 and 2020. Estimates range from 0.4212 to 0.9161. The private-credit association remains positive in those level regressions but varies from 0.1796 to 0.3579; the trend result shows that this stability across subsets does not imply stability across mean functions.

![Leave-one-year-out coefficient paths; each point is a different omitted year, not a time-varying coefficient](../../results/figures/05_influence_sensitivity.png)

Temporal evaluation begins with 26 training years, 1975–2000, then predicts each held-out year through 2020 from an expanding training sample. Regressions use observed current-year covariates. These are conditional predictions, not forecasts available before those covariates were realised. The log-ratio model is retransformed using the training-sample smearing factor, with no held-out residuals entering the correction. [Duan, 1983](https://doi.org/10.1080/01621459.1983.10478017)

| Conditional prediction rule | RMSE | MAE |
|---|---:|---:|
| Historical training mean | 9.7735 | 8.8767 |
| Previous-year observed ratio | 7.7477 | 6.1055 |
| Ratio OLS | 6.2193 | 5.0864 |
| Ratio OLS with trend | 5.9833 | 4.5736 |
| Log ratio with smearing | 6.3201 | 5.0296 |

The trend model yields the lowest RMSE and MAE among the five rules, measured in FDI/GDP percentage points. With only 20 dependent errors, the ranking may be sensitive to individual years.

![RMSE and MAE for the five temporally ordered conditional prediction rules](../../results/figures/06_temporal_validation.png)

### 7.1 Trend and residual components of private credit

The [partial regression decomposition](../../results/tables/credit_partition.csv) first removes growth, openness, inflation and an intercept from credit, FDI intensity and calendar time. Projecting residual credit on residual time partitions the available variation into two orthogonal components. The time projection carries 77.08% of the variation and a slope of 0.3704. The remainder carries 22.92% with a slope of 0.0790. Weighting each slope by its share of variation yields 2.855 and 0.181 FDI/GDP points per ten credit points, respectively.

This distinction resolves an apparent discrepancy. The time projection contributes 94.04% of the baseline slope, yet adding a trend reduces the slope by only 74%. The adjusted regression gives the residual component full weight. Its independent variation is limited, consistent with the wider interval in Section 5. Both components describe covariance within this sample. A trend can also absorb gradual economic mechanisms that would be relevant to a structural question.

### 7.2 Incremental predictive content of credit

The five preceding rules compare complete specifications. To isolate credit, a second comparison always includes an intercept, linear time, previous FDI intensity, growth, trade and inflation. Within each pair only credit is added. The lagged comparison uses prior-year macro inputs. The conditional comparison uses current inputs, retaining lagged FDI. Both start with 25 complete training rows after constructing lags.

| Input timing | Credit | RMSE | MAE |
|---|---|---:|---:|
| Previous year | Excluded | 6.336 | 5.040 |
| Previous year | Included | 6.495 | 5.125 |
| Current year | Excluded | 6.268 | 5.032 |
| Current year | Included | 6.258 | 4.900 |

![Time projection dominates the baseline association. Cumulative prediction gains depend on timing and individual years.](../../results/figures/08_credit_information.png)

Credit reduces absolute error in 11 of 20 years under each timing convention. Yet in 2008 the lagged model predicts 19.18 without credit and 20.87 with credit, against 7.02 observed. That single year's incremental squared loss of 44.02 exceeds the full-period deterioration of 40.72. The remaining 19 errors together favour credit by 3.30 squared points. This arithmetic holds fitted paths fixed and retains 2008 in subsequent training samples. The [annual record](../../results/tables/credit_predictions.csv) shows why counting wins alone obscures the severity of misses.

The near tie in current-input RMSE and the concentration of lagged losses weaken the case for a stable incremental signal. Even lagged inputs come from the final transcription, so publication delays and historical revisions remain outside this experiment.

### 7.3 Prediction losses across evaluation periods

Splitting the 20 prediction years into two equal windows reveals why the full-period average is difficult to generalise. With prior-year inputs, adding credit increases the sum of squared errors by 41.35 squared percentage points in 2001–2010 and reduces it by 0.63 in 2011–2020. With current-year inputs the direction reverses, with a reduction of 13.53 followed by an increase of 11.22. These sums use the original expanding-window predictions. The split changes only how the errors are grouped. [Underlying estimates](../../results/tables/credit_predictions.csv)

## 8. Companion evidence and limits of interpretation

The [education companion](education.md) uses the 3,796 non-West observations matching the source sample. The baseline distance coefficient is −0.054621 years of education per additional ten miles. Adding family, demographic and tuition controls attenuates it to −0.032586; its HC3 95% interval remains negative. A centred quadratic score term changes the distance estimate little and is itself imprecise. The companion demonstrates specification sensitivity without implying that the FDI and education datasets measure one shared structural mechanism.

The strongest remaining limitations concern identification and measurement. Contemporaneous growth, financial development and investment can be jointly determined. Omitted institutional, sectoral, exchange-rate and global-cycle variables may affect the estimates. The nominal outcome mixes economic scale with price and valuation changes. Common denominators may create co-movement in ratio regressions. Small annual samples constrain time-series testing and flexible dynamic modelling. Education observations may share unobserved school or geographic shocks that HC3 alone cannot address.

A prospective test would freeze each annual data vintage, specify the forecast origin before release and record which covariates were available. Sector-level inflows would help distinguish composition shifts from changes within industries.

## 9. Conclusion

The large credit coefficient primarily reflects the shared trajectory of financial depth and FDI intensity. The time projection contributes 94.04% of the baseline slope. Once time enters directly, a ten-point difference in credit corresponds to 0.79 points of FDI intensity, with a HAC(2) interval spanning zero.

A trend improves conditional RMSE from 6.22 to 5.98 points. Credit itself offers little additional accuracy once the trend and lagged FDI are present. With prior-year inputs it improves 11 individual predictions, yet the miss in 2008 outweighs the combined gains in the other 19 years. The distinction between explaining long-run expansion and anticipating annual fluctuations is central to interpreting financial depth.
