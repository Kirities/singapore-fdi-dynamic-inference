# Autoregressive Error Modeling and HAC-Robust Inference for Singapore FDI

*Financial depth, trend sensitivity and out-of-sample prediction, 1975–2020*

[简体中文](README.zh-CN.md) · [Full report](docs/en/report.md) · [Python analysis](src/inference_lab/models.py)

Credit and foreign investment both expanded over much of Singapore’s development. A regression in levels can therefore combine a shared trend with shorter-run movements. Using 46 annual observations, this study separates those components, compares alternative error models and tests the information that lagged credit adds to predictions.

![Conditional prediction RMSE for five specifications, 2001–2020](overview.svg)

[Figure data](results/tables/temporal_scores.csv) · [Figure code](tools/render_overview.py)

## Credit, trend and inference

Adding a linear time trend cuts the estimated association between credit depth and FDI by **74%**. Across 46 annual observations for Singapore (1975–2020), a 10 percentage point difference in private credit relative to GDP corresponds to **3.04 percentage points** more net FDI inflows relative to GDP, holding growth, trade openness and inflation constant. Adding a linear time trend reduces the estimated difference to **0.79 percentage points**.

Trade openness is sensitive to how uncertainty is estimated. The coefficient stays at 0.0483, while the p-value ranges from 0.0371 with conventional standard errors to 0.1698 with HC3 and 0.0772 with HAC(2). GDP growth shows a positive association with FDI intensity under all three approaches.

After adjustment for growth, openness and inflation, linear time accounts for **77.08%** of remaining credit variation. Adding lagged credit to a model with lagged FDI, a trend and lagged controls increases prediction RMSE from **6.34 to 6.49** percentage points in 2001–2020.

## Baseline estimates and inference

For the baseline FDI/GDP model, all regressors are measured in percentage points:

| Regressor | Coefficient | Conventional p | HC3 p | HAC(2) p |
|---|---:|---:|---:|---:|
| GDP growth | 0.689946 | 0.0024 | 0.0059 | 0.0032 |
| Trade/GDP | 0.048337 | 0.0371 | 0.1698 | 0.0772 |
| Inflation | −0.630768 | 0.1096 | 0.1634 | 0.1671 |
| Private credit/GDP | 0.303613 | <0.0001 | <0.0001 | <0.0001 |

The [complete coefficient table](results/tables/coefficients.csv) contains estimates, standard errors, 95% intervals, p-values, sample sizes and residual degrees of freedom for every covariance choice.

![FDI intensity associations and alternative 95% confidence intervals; trade inference is sensitive to the covariance estimator](results/figures/02_inference_comparison.png)

For a 10 percentage point credit difference, the HAC(2) 95% interval shifts from [2.13, 3.94] to [−0.92, 2.50] percentage points. Once the model accounts for common trends, the data allow for either sign.

Across 20 expanding windows in 2001–2020, adding the trend reduced root mean squared error from 6.22 to 5.98 percentage points. Each prediction used realised economic conditions for the target year, so the comparison measures performance conditional on those inputs. [Prediction errors](results/tables/temporal_scores.csv)

## Sources of the credit association

The [credit decomposition](results/tables/credit_partition.csv) first removes the same controls from credit, FDI intensity and time. It splits remaining credit into the part aligned with time and the part perpendicular to it. The first accounts for 77.08% of the variation and has a much steeper association with investment. Together these features give it **94.04% of the baseline credit slope**. When time enters the regression directly, the remaining component receives full weight. That change in weighting explains why the coefficient falls by 74% even though the time component accounts for a larger proportion of the original slope.

Removing individual years has a different effect. Across the [46 single-year deletions](results/tables/leave_one_year_out.csv), the baseline credit coefficient ranges from 0.2810 to 0.3287. Every deletion preserves most of the contrast between early and late years. A trend changes the comparison throughout the sample. The stability of the positive credit coefficient under deletion therefore coexists with substantial uncertainty about its magnitude at comparable points along the development path.

## Persistence in nominal investment

The second outcome measures net inflows in millions of current U.S. dollars and takes their logarithm. The original nominal regression leaves a sequence of highly persistent errors. Allowing two autoregressive lags gives the lowest AIC among the three error orders examined. Using the [estimated recursion](results/tables/ar_error_coefficients.csv), a unit innovation leaves about 0.625 units of the disturbance ten years later if no further innovations occur. The lag-ten innovation test still detects dependence, with a p-value of 0.0194.

A different explanation for a run of similar errors is that the regression omits a gradual change in the mean. Adding a time trend to the original nominal equation reduces its residual sum of squares by about 76.7%. The Durbin–Watson statistic rises from 0.736 to 1.926. These results make the choice of mean function central to interpreting persistence. The [diagnostics](results/tables/diagnostics.csv) and [model comparisons](results/tables/ar_error_comparison.csv) show which outcome and error specification each test concerns.

## Annual variation in prediction errors

The [yearly predictions](results/tables/temporal_predictions.csv) reveal why a trend improves conditional RMSE. Measured as actual less predicted, the average error falls from 2.90 to 1.37 points. The dispersion of errors around their respective means rises from 5.50 to 5.82 points. The reduction in systematic underprediction outweighs this increase. The median absolute miss falls from 3.97 to 2.71 points, while the largest absolute miss increases from 11.50 to 14.66. A planner concerned about a severe shortfall in investment would have reason to consider both results.

![Decomposition of credit variation and cumulative prediction gains](results/figures/08_credit_information.png)

The separate [paired prediction exercise](results/tables/credit_predictions.csv) varies only whether credit enters a model already containing the previous investment ratio, time and macroeconomic controls. In 2008 the prior-year model predicted 19.18 points without credit and 20.87 with it. The observed value was 7.02. This single revision added 44.02 squared points of error, exceeding the net increase of 40.72 over the full evaluation. Credit improved eleven individual predictions. The size of the adverse revisions determined the overall ranking.

The current-year comparison tells a different story about the same year. Adding credit lowered the 2008 prediction from 21.24 to 20.51, improving the error within that pair while leaving a large overestimate. Across all twenty years current credit changes RMSE only from 6.268 to 6.258. Both comparisons use a frozen historical dataset. A prospective forecast would also need the actual release dates and revisions of every input.

## Read the study

| Document | English | 中文 |
|---|---|---|
| Main research report | [Report](docs/en/report.md) | [研究报告](docs/zh-CN/report.md) |
| Mathematical methods and estimator choices | [Methods](docs/en/methods.md) | [方法说明](docs/zh-CN/methods.md) |
| Education companion | [Education analysis](docs/en/education.md) | [教育年限分析](docs/zh-CN/education.md) |
| Data, units and source reconstruction | [Data provenance](docs/en/data.md) | [数据与来源](docs/zh-CN/data.md) |
| Reproduction and output map | [Reproduction](docs/en/reproduction.md) | [复现指南](docs/zh-CN/reproduction.md) |
| Material corrections to the supplied interpretation | [Corrections](docs/en/corrections.md) | [修订说明](docs/zh-CN/corrections.md) |
| References and access records | [References](docs/en/references.md) | [参考文献](docs/zh-CN/references.md) |

## Reproduce

Python 3.11 or later is required. The recorded run used Python 3.14.7; exact installed versions are in [the execution record](results/metadata/run.json) and [requirements.lock.txt](requirements.lock.txt). The dependency lock records the tested environment; wheel availability can differ on older Python versions.

```bash
python -m venv .venv
# Activate .venv using the command appropriate to your shell.
python -m pip install -r requirements.lock.txt
python scripts/run_analysis.py
python -m pytest -q
```

The Singapore analysis runs offline after dependency installation. To regenerate the education outputs as well:

```bash
python scripts/fetch_education.py
python scripts/run_analysis.py --education .private/CollegeDistance.csv
python -m pytest -q
python scripts/verify_repository.py --run-tests
```

The education downloader retrieves a documented public mirror of AER's `CollegeDistance` data. Raw education records are kept locally in `.private/`; the public repository contains aggregate estimates and a download hash. A macro-only run updates shared tables to macro-only results and leaves existing education-only files untouched; use the full command above to regenerate the complete delivered evidence set.

## Scope

The [source record](data/provenance.json) identifies the original tables and file hash. Annual observations retain the two-decimal precision of those tables. The original WDI vintage is unknown. The companion education study uses 3,796 observations outside the western United States and lacks school and geographic identifiers for clustered inference.

Software is available under the [MIT license](LICENSE). External data retain their source terms; see [data provenance](docs/en/data.md). Research text and source documents are not relicensed by the software license.

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
