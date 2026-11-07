# Autoregressive Error Modeling and HAC-Robust Inference for Singapore FDI

[简体中文](../zh-CN/report.md) · [Repository overview](../../README.md)

## Abstract

This study examines how measurement and model specification shape inference about foreign direct investment in Singapore. It reconstructs 46 annual observations for 1975–2020 from a supplied empirical report and reproduces its linear FDI/GDP and nominal log-FDI regressions. The analysis then compares conventional, HC3 and heteroskedasticity-and-autocorrelation-consistent inference; introduces deterministic trends and first differences; estimates autoregressive error models; and evaluates sensitivity to individual years, sample definitions and temporally ordered prediction. Baseline GDP growth is positively associated with FDI/GDP, with a coefficient of 0.689946 and HAC(2) p = 0.0032. The corresponding trade coefficient has conventional p = 0.0371 but HC3 p = 0.1698 and HAC(2) p = 0.0772. The nominal log-FDI coefficient on log private credit falls from 7.6898 to 1.9699 after adding a trend, while the ratio-model credit association becomes imprecise. AR(2) errors obtain the lowest AIC among the three dynamic specifications but retain evidence of longer-lag innovation dependence. A companion educational-attainment analysis reproduces nine further OLS coefficients and shows attenuation of the distance association after adding family and demographic controls. The evidence supports a specification-aware account of conditional association, with a clear distinction between replication, statistical robustness and causal identification.

## 1. Research question and analytical position

The substantive question is whether GDP growth, trade openness, inflation and domestic financial depth provide stable information about Singapore's FDI inflows. A second, methodological question is whether agreement between two regression sign patterns is sufficient to establish robustness. The two questions are connected: economic interpretation depends on the outcome definition, the source of identifying variation and the treatment of dependence over time.

FDI is a balance-of-payments measure encompassing investment relationships rather than a direct measure of newly installed productive capital. The World Bank indicator includes equity investment, reinvested earnings and other capital components. A ratio to GDP describes investment intensity; a current-dollar amount describes nominal scale. These are distinct outcomes, and neither alone measures the welfare consequences of capital inflows. [World Bank FDI metadata](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/BX.KLT.DINV.WD.GD.ZS)

The eclectic framework motivates considering host-economy location characteristics, but an aggregate regression does not estimate the ownership, location and internalisation mechanisms separately. Dunning's framework therefore provides conceptual context rather than an identification strategy. Similarly, Walsh and Yu's sectoral analysis cautions against assuming that aggregate determinants operate identically across investment types; this study cannot recover those sectoral mechanisms from a single aggregate series. [Dunning, 1988](https://doi.org/10.1057/palgrave.jibs.8490372); [Walsh and Yu, 2010](https://doi.org/10.5089/9781455202218.001)

The analytical contribution is a connected empirical audit: reconstruct the evidence, reproduce the estimates, isolate changes in uncertainty, and then examine the effect of changing the mean function and dependence structure. The study does not claim a new causal estimator or a structural model of multinational investment.

## 2. Data reconstruction and measurement

The macro sample contains every year from 1975 through 2020, inclusive. The underlying source attributes its observations to World Development Indicators (WDI), but no original download file or vintage identifier accompanies the PDF. The frozen CSV is consequently a transcription of its page-58 table. Six variables are preserved without interpolation, trimming or replacement: FDI/GDP, FDI in USD million, GDP growth, trade/GDP, CPI inflation and domestic private credit/GDP. Data definitions and indicator mappings appear in [the data note](data.md).

The mean FDI/GDP ratio is 14.3211%, mean trade/GDP is 347.9213%, mean GDP growth is 6.2172%, mean inflation is 1.9872%, and mean credit/GDP is 92.5322%. The last two variables should not be interpreted as comprehensive measures of price uncertainty and financial-system quality. Domestic private credit is a depth proxy, and its association can also reflect credit cycles or common economic expansion. [World Bank credit metadata](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/FS.AST.PRVT.GD.ZS)

![Six observed annual macroeconomic series for Singapore, with separate units and axes](../../results/figures/01_macro_series.png)

The nominal amount ranges from USD 230.69 million to USD 106,174.19 million. Its logarithm is taken after measuring the amount in millions. Converting to dollars adds a constant to the logged dependent variable and changes the intercept; it leaves slope estimates and residuals unchanged. Changing from nominal amounts to GDP-normalised intensity is substantively different and can change every slope.

Both FDI/GDP and credit/GDP share a denominator, as does trade/GDP. Their associations can therefore combine numerator relationships with common-denominator movements. The dataset contains no independent instrument or natural experiment to separate these mechanisms. An implied GDP series constructed algebraically from the dependent variable would not resolve the identification problem and is not introduced as an allegedly independent control.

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

All extensions were developed after examining the source report and are exploratory. They are complementary stress tests, not independent replications that justify multiplying confidence in a result.

## 4. Replication and baseline inference

The reconstructed macro observations reproduce all ten baseline coefficients and their standard errors within an absolute tolerance of 0.0001. The education companion reproduces nine additional coefficients. Across the combined 19-term OLS audit, the largest coefficient and standard-error discrepancies are below 0.00001. This verifies numerical agreement with the reported tables at their published precision; it does not independently validate the source's upstream data collection.

| Baseline ratio-model regressor | Estimate | Conventional p | HAC(2) 95% interval | HAC(2) p |
|---|---:|---:|---:|---:|
| GDP growth | 0.689946 | 0.0024 | [0.2451, 1.1348] | 0.0032 |
| Trade/GDP | 0.048337 | 0.0371 | [−0.0055, 0.1022] | 0.0772 |
| Inflation | −0.630768 | 0.1096 | [−1.5364, 0.2748] | 0.1671 |
| Private credit/GDP | 0.303613 | <0.0001 | [0.2131, 0.3941] | <0.0001 |

The GDP growth coefficient implies that one additional percentage point of growth is associated with approximately 0.690 percentage points more FDI/GDP, conditional on the included regressors. Ten additional percentage points of trade/GDP correspond to approximately 0.483 percentage points more FDI/GDP. This scale translation matters because a 10-point change in an openness ratio is not a 10% proportional change in that ratio.

The trade result illustrates the difference between estimation and inference. The coefficient remains 0.048337 under every covariance estimator, but its p-value changes to 0.1698 under HC3 and 0.0772 under HAC(2). HAC lags 1 and 4 give p-values of 0.1094 and 0.0553. There is no stable 5% rejection across these reasonable conventions. The appropriate interpretation is a positive estimated association with specification-dependent precision, rather than an invariant determinant.

The baseline nominal log model has R² = 0.8560, compared with 0.6450 for the ratio model. These numbers do not rank the models: their residual sums of squares are computed for different outcomes and different total variation. Direct AIC comparison across these two unaligned response definitions would also be inappropriate. Comparable conditional predictions for a shared FDI/GDP outcome are used below instead.

## 5. Time trends and financial-depth interpretation

The financial-depth result is strongly sensitive to the source of variation. In the nominal model, adding a linear trend reduces the log-credit coefficient from 7.6898 to 1.9699. The latter retains a HAC(2) 95% interval of [0.5975, 3.3422], but its magnitude is much smaller. In the ratio model, the credit coefficient declines from 0.3036 to 0.0790 and its interval becomes [−0.0923, 0.2502], with p = 0.3570.

![The log-credit association falls after inclusion of a linear time trend; intervals use HAC(2)](../../results/figures/04_trend_sensitivity.png)

These changes are compatible with common long-horizon expansion explaining part of the baseline association. They do not establish that the remaining coefficient is a structural effect or that the trend is the uniquely correct adjustment. A deterministic trend can absorb omitted structural change and can be correlated with the variables of interest. The maximum nonconstant VIF rises from approximately 1.66 in the baseline ratio specification to 7.24 with a trend. This is a substantive loss of independent variation, not a reason to suppress the sensitivity analysis.

Stationarity screens reinforce the need for a qualified interpretation. For FDI/GDP, intercept-only ADF has p = 0.5242 and KPSS rejects level stationarity at its lower tabulation boundary. With a trend, ADF has p < 0.0001 while KPSS does not reject trend stationarity at the upper boundary. Log credit shows a similar dependence on the deterministic specification. For nominal log FDI, the trend ADF rejects a unit root but trend KPSS also rejects stationarity (p = 0.0237). These mixed results are inconsistent with assigning one integration order mechanically to every series. [ADF documentation](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html); [KPSS documentation](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.kpss.html)

The differenced ratio specification preserves a positive growth-change coefficient of 0.7444 (HAC(2) p = 0.0005), but its own diagnostics reveal problems: BG(2) p = 0.0008, White LM p = 0.0266 and Durbin–Watson approximately 3.0043. Differencing may introduce substantial negative dependence or otherwise expose an inadequate short-run mean function. This extension is therefore reported as a sensitivity result, not promoted as a fully validated replacement.

## 6. Residual dependence and autoregressive errors

The baseline ratio model has Durbin–Watson = 1.7491 and BG(2) LM p = 0.7511. The nominal log model has Durbin–Watson = 0.7361 and BG(2) LM p = 0.000114. Its RESET p = 0.0377 and CUSUM p = 0.0285 additionally suggest mean-function or parameter-stability concerns under their maintained assumptions. The value 1.932239 appearing in the source's nominal-model discussion is inconsistent with its own baseline output and is not carried forward.

![Residual paths and autocorrelations show substantial persistence in the nominal log specification](../../results/figures/03_residual_dependence.png)

| Nominal log model | Total AIC | Minimum AR-root modulus | Innovation Ljung–Box p, lag 6 | Lag 10 |
|---|---:|---:|---:|---:|
| AR(1) errors | 74.8074 | 1.0441 | 0.0177 | 0.0281 |
| AR(2) errors | 69.9369 | 1.0116 | 0.0617 | 0.0194 |
| AR(3) errors | 71.7095 | 1.0102 | 0.0549 | 0.0145 |

All three optimisations converge. AR(2) achieves the smallest AIC within this candidate set. Its total AIC divided by 46 is approximately 1.52037, aligning with the source's per-observation convention. The 24-parameter AR audit reproduces the source within the declared 0.002 tolerance for numerical MLE differences.

The AR(2) log-credit coefficient is approximately 2.1767 with standard error 1.5035. The source's remedial table itself reports a log-credit p-value of 0.1559; its final prose nevertheless repeats stronger baseline conclusions. Dynamic correction therefore changes substantive interpretation as well as residual dependence.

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

Errors are in FDI/GDP percentage points. The trend model performs best within these five rules on this evaluation period, but 20 dependent annual errors provide limited information about performance differences. The models and comparison set were selected after examining the study; the exercise is not an untouched external test. It does not resolve endogeneity, assess real-time data revisions or establish superiority for another period.

![RMSE and MAE for the five temporally ordered conditional prediction rules](../../results/figures/06_temporal_validation.png)

## 8. Companion evidence and limits of interpretation

The [education companion](education.md) uses the 3,796 non-West observations matching the source sample. The baseline distance coefficient is −0.054621 years of education per additional ten miles. Adding family, demographic and tuition controls attenuates it to −0.032586; its HC3 95% interval remains negative. A centred quadratic score term changes the distance estimate little and is itself imprecise. The companion demonstrates specification sensitivity without implying that the FDI and education datasets measure one shared structural mechanism.

The strongest remaining limitations concern identification and measurement. Contemporaneous growth, financial development and investment can be jointly determined. Omitted institutional, sectoral, exchange-rate and global-cycle variables may affect the estimates. The nominal outcome mixes economic scale with price and valuation changes. Common denominators may create co-movement in ratio regressions. Small annual samples constrain time-series testing and flexible dynamic modelling. Education observations may share unobserved school or geographic shocks that HC3 alone cannot address.

More informative future work would begin with an independently versioned macro dataset, sectoral investment detail and a pre-specified temporal evaluation design. Real-time forecasting would additionally require lagged or forecast covariates available at each forecast origin. A causal policy study would require a credible source of external variation, rather than additional diagnostics alone. Cointegration, ARDL or panel extensions remain possible research directions; they are not reported as completed in this project.

## 9. Conclusion

The supplied numerical evidence is reproducible at the reported precision. Its most defensible substantive conclusion is a positive growth–FDI association across several examined specifications, accompanied by substantial uncertainty about the stability and interpretation of openness and financial-depth effects. Trends, covariance estimators and dynamic errors materially alter the strength of the claims. The project therefore treats replication as the beginning of empirical assessment and preserves both favourable and unfavourable evidence in a single reproducible record.
