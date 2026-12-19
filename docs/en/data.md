# Data provenance and measurement register

[简体中文](../zh-CN/data.md) · [Reproduction](reproduction.md)

## Singapore source observations

The 62-page source report provides annual observations and benchmark regression estimates. Its [provenance record](../../data/provenance.json) identifies the report by SHA-256 hash and lists the relevant pages.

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

## Data checks on 18–19 December 2026

Retained text and page images were available. The original PDF was unavailable for a fresh hash check. The coefficients, standard errors and p-values for all 19 OLS rows appear in the extracted text of pages 4, 6, 42 and 43. Images of pages 55–56 agree with the 24 AR parameter estimates and standard errors. The page 58 image confirms coverage, units and layout. The original WDI retrieval date remains unknown.

All six World Bank bulk files carried an update date of 16 December 2026. Matching SGP by year and converting nominal FDI to USD millions yielded absolute differences below 0.005 for 255 of 276 values. The [21 exceptions](../../data/wdi_differences_2026-12-16.csv) cover growth, trade/GDP, credit/GDP and FDI/GDP in 2016–2020 plus FDI/GDP in 1989 (9.47499553 versus 9.48). The largest gap was 2016 trade/GDP, lower by 1.5011 percentage points. Inflation and nominal FDI matched throughout within tolerance. These discrepancies alone cannot distinguish historical revisions from processing in the report.

Refitting the FDI/GDP equation over the same 46 years with all unrounded bulk values gave slopes of 0.683165, 0.047857, −0.627060 and 0.303466 for growth, trade, inflation and credit respectively. Corresponding two-sided t-test p-values with corrected HAC(2) covariance were 0.0036, 0.0809, 0.1708 and approximately 3.35 × 10⁻⁸. Signs and 5% decisions were unchanged. This check covers the primary equation only. The main analysis retains the report values.

For each code above, save the ZIP from `https://api.worldbank.org/v2/en/indicator/{code}?downloadformat=csv` under the code alone. Run `python scripts/compare_wdi.py PATH_TO_FOLDER`. The endpoint changes over time, so exact reproduction requires the same release. The differences table derives from World Bank WDI and the indicator providers under the attribution terms above.

The education check compared the mirror against `data/CollegeDistance.rda` in [CRAN AER 1.2-17](https://cran.r-project.org/src/contrib/AER_1.2-17.tar.gz). After decoding factor labels in original row order, all 66,346 entries across 4,739 rows and 14 variables matched, excluding row names. The mirror SHA-256 matched the provenance record and the non-West subset contained 3,796 students.
