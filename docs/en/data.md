# Data provenance and measurement register

[简体中文](../zh-CN/data.md) · [Reproduction](reproduction.md)

## Singapore source observations

The immediate source is the supplied 62-page PDF, *Basic Econometrics Assignment.pdf*. The repository retains its analytical content through transcribed observations, benchmark coefficients and page references. It does not redistribute the original PDF, personal identifiers, grading material or similarity-report pages. Its SHA-256 fingerprint is stored in [provenance.json](../../data/provenance.json).

The public macro file is [singapore_1975_2020.csv](../../data/source/singapore_1975_2020.csv), transcribed from page 58. Each row is one calendar year and each numeric entry preserves the displayed precision. There are 46 complete consecutive years and no imputed observations. The source describes WDI as the upstream database, but a reproducible original retrieval date and upstream version are unavailable. The CSV is a frozen source-report snapshot, not a verified extract of the current WDI release.

| Column | Measurement | Source WDI mapping |
|---|---|---|
| `year` | Calendar year | 1975–2020 inclusive |
| `fdi_gdp` | FDI net inflows, % of GDP | `BX.KLT.DINV.WD.GD.ZS` |
| `fdi_usd_million` | FDI net inflows, current USD million | `BX.KLT.DINV.CD.WD` divided by 1,000,000 |
| `gdp_growth` | Real GDP growth, annual % | `NY.GDP.MKTP.KD.ZG` |
| `trade` | Exports plus imports, % of GDP | `NE.TRD.GNFS.ZS` |
| `inflation` | CPI inflation, annual % | `FP.CPI.TOTL.ZG` |
| `private_credit` | Domestic credit to private sector, % of GDP | `FS.AST.PRVT.GD.ZS` |

Mappings follow the definitions in the supplied report and the indicator catalogue; they do not establish a row-level match to the current database. In particular, `FS.AST.PRVT.GD.ZS` is the broader financial-corporation measure, not the distinct bank-only `FD.AST.PRVT.GD.ZS`. Numerical agreement with the source means and regression tables provides a transcription check, not an independent WDI-vintage check.

FDI amounts are measured in millions according to the page-58 header and magnitude. They are rounded to two decimals, whereas EViews summary output sometimes displays additional underlying precision. The replication tolerances allow these displayed-precision differences. Percentage rates are stored as values such as `6.21`, not fractional values such as `0.0621`.

## Benchmarks and transformations

[reported_coefficients.csv](../../data/source/reported_coefficients.csv) transcribes OLS estimates and standard errors from pages 4, 6, 42 and 43. [reported_ar_coefficients.csv](../../data/source/reported_ar_coefficients.csv) records the AR-error outputs on pages 55–56. A displayed source p-value of `0.0000` is rounded output, not a claim that the mathematical p-value equals zero. New computations retain more precision in their result tables.

Derived macro columns are `log_amount`, `log_credit`, `log_ratio`, the time trend and explicit first differences. Natural logarithms are checked for positive inputs. No logarithm is applied to growth or inflation, which can be negative. Sample exclusions are sensitivity definitions, recorded separately; they do not alter the frozen observations.

## Education access and mapping

Primary dataset documentation is the CRAN AER manual, `CollegeDistance` entry, pp. 23–25. The downloader uses the public [Rdatasets CSV mirror](https://vincentarelbundock.github.io/Rdatasets/csv/AER/CollegeDistance.csv). The original AER package is documented under `GPL-2 | GPL-3`; a software-package license should not be assumed to resolve every upstream data right. This repository consequently supplies download instructions and aggregate results while retaining the downloaded extract locally.

The extract has 4,739 rows; `region == "other"` retains 3,796. Source names `ED`, `BYTEST`, `CUE80`, `STWMFG80` and `DIST` map to `education`, `score`, `unemp`, `wage` and `distance`. Binary controls are created explicitly from documented category labels; ethnicity indicators are `afam` and `hispanic`, with `other` as the reference. No school/region-cluster identifiers or survey weights are fabricated.

## Attribution and reuse

Upstream macro attribution: **The World Bank: World Development Indicators: indicator-specific providers as listed in WDI metadata.** The present CSV is adapted by transcribing and retaining rounded source-report values; its vintage remains unresolved. World Bank data generally use CC BY 4.0, subject to dataset-specific and third-party conditions. See the [data catalogue licensing page](https://datacatalog.worldbank.org/public-licenses) and each [indicator metadata record](references.md#data-and-software).

External data and source documents are not covered by the repository's software MIT license. Citation and reuse must preserve original attribution and applicable source terms. The project is not endorsed by the World Bank, AER maintainers or original researchers.
