# Autoregressive Error Modeling and HAC-Robust Inference for Singapore FDI

[简体中文](README.zh-CN.md)

**Singapore FDI, financial depth and specification sensitivity, 1975–2020**

![Research design: measurement, replication, inference and stability analysis](results/figures/00_research_design.png)

This research project reconstructs Singapore's annual foreign direct investment data, reproduces the supplied regression evidence, and examines whether its interpretation survives changes in covariance estimation, deterministic trends, error dynamics and evaluation period. A companion analysis of educational attainment shows how the same principles apply to a large cross-section.

The central finding is that **replicating a coefficient does not establish the stability of its economic interpretation**. GDP growth remains positively associated with FDI intensity across several specifications. Trade openness is sensitive to the inference method, while the large financial-depth association falls sharply after accounting for time trends or persistent errors. These are observational associations; the design does not identify policy effects.

## Evidence at a glance

| Research component | Completed analysis |
|---|---|
| Singapore data | 46 annual observations, six variables, transcribed from the supplied source table |
| OLS replication | 19 coefficients and standard errors across the Singapore and education cases; absolute tolerance `0.0001` |
| Dynamic replication | 24 AR-error parameters and standard errors; numerical tolerance `0.002` |
| Statistical inference | Conventional, HC3 and Bartlett HAC covariance; HAC lags 1, 2 and 4 |
| Specification analysis | Linear trends, log intensity, first differences and AR(1)–AR(3) errors |
| Stability analysis | Leave-one-year-out estimates, five sample definitions, ADF/KPSS, RESET and CUSUM |
| Temporal evaluation | 20 expanding-window conditional predictions, 2001–2020 |
| Education companion | 3,796 non-West observations; family controls, nonlinear score term and a joint restriction test |
| Research artifacts | Eight figures in PNG/SVG, machine-readable tables and separate English/Chinese documentation |

All reported extensions were executed. They are exploratory analyses developed after reviewing the supplied results, not preregistered tests. The original PDF remains outside the public repository; its fingerprint and relevant page references are preserved in [provenance metadata](data/provenance.json).

## Main results

For the baseline FDI/GDP model, all regressors are measured in percentage points:

| Regressor | Coefficient | Conventional p | HC3 p | HAC(2) p |
|---|---:|---:|---:|---:|
| GDP growth | 0.689946 | 0.0024 | 0.0059 | 0.0032 |
| Trade/GDP | 0.048337 | 0.0371 | 0.1698 | 0.0772 |
| Inflation | −0.630768 | 0.1096 | 0.1634 | 0.1671 |
| Private credit/GDP | 0.303613 | <0.0001 | <0.0001 | <0.0001 |

The [complete coefficient table](results/tables/coefficients.csv) contains estimates, standard errors, 95% intervals, p-values, sample sizes and residual degrees of freedom for every covariance choice.

![FDI intensity associations and alternative 95% confidence intervals; trade inference is sensitive to the covariance estimator](results/figures/02_inference_comparison.png)

Adding a linear trend reduces the nominal log-FDI coefficient on log credit from **7.6898 to 1.9699**. In the ratio model, the credit coefficient falls from **0.3036 to 0.0790**, with a HAC(2) interval spanning zero. AR(2) errors improve likelihood fit, but a longer-horizon innovation diagnostic still rejects at lag 10. These results qualify the original narrative of uniformly robust determinants.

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

The study is a replication and specification analysis of a historical sample, not a current-data investment forecast. The original World Bank retrieval vintage cannot be independently reconstructed from the PDF. Published macro observations therefore reproduce the supplied table, with its two-decimal precision, rather than silently replacing it with revised WDI values. Education HC3 inference does not account for school or geographic clustering because those identifiers are absent from the downloaded extract.

Software is available under the [MIT license](LICENSE). External data retain their source terms; see [data provenance](docs/en/data.md). Research text and source documents are not relicensed by the software license.
