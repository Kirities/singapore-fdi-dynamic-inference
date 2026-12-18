# Reproduction and results map

[简体中文](../zh-CN/reproduction.md) · [Project overview](../../README.md)

## Environment and commands

Use a dedicated Python environment. The recorded run used Python 3.14.7 on Windows, NumPy 2.5.4, pandas 3.1.1, SciPy 1.18.1, statsmodels 0.15.0 and Matplotlib 3.11.2. The exact scientific/test dependency closure is recorded in `requirements.lock.txt`; the PDF renderer used during source inspection is not an analysis dependency. Python versions other than the recorded one were not executed in this delivery.

```bash
python -m venv .venv
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`; on POSIX shells, use `source .venv/bin/activate`. If local activation policy prevents activation, invoke the environment's Python executable directly.

```bash
python -m pip install -r requirements.lock.txt
python scripts/run_analysis.py
python -m pytest -q
```

For all delivered outputs, including education, run:

```bash
python scripts/fetch_education.py
python scripts/run_analysis.py --education .private/CollegeDistance.csv
python -m pytest -q
python scripts/verify_repository.py --run-tests
```

The downloader needs network access once. Analysis needs no external service after the extract is present. Check the downloaded SHA-256 against `results/metadata/run.json` for the delivered version. A later mirror revision can change results; preserve the matching local file if exact replay is needed. The macro input is committed and hashed, so its reproduction does not require the PDF or a live WDI download.

The script overwrites generated tables and figures. A macro-only run omits education from the shared coefficient/OLS-audit tables and updates run metadata accordingly; existing education-specific files are left untouched. The complete command with `--education` regenerates the full delivery. Figures and tables are deterministic at the numerical level given the recorded environment, but SVG metadata, font caches and numerical libraries can prevent byte-for-byte equality of every image.

## Output inventory

| Artifact | Purpose |
|---|---|
| `coefficients.csv` | Every OLS model/covariance combination, confidence interval, p-value, n and degrees of freedom |
| `replication_audit.csv` | Supplied versus computed OLS estimates and standard errors |
| `ar_replication_audit.csv` | Supplied versus computed dynamic-model parameters |
| `ar_error_comparison.csv` | Likelihood, AIC/BIC, convergence, roots and innovation diagnostics |
| `ar_error_coefficients.csv` | AR-error estimates transformed back to original regressor units |
| `model_fit.csv` | Within-model fit summaries; different outcomes must not be directly ranked |
| `diagnostics.csv` | Variance, dependence, functional-form and stability diagnostics |
| `stationarity.csv` | ADF/KPSS under both deterministic conventions, including KPSS warnings |
| `vif.csv` | Nonconstant regressor VIFs |
| `descriptive_statistics.csv` | Distribution summaries of observed and logged macro series |
| `leave_one_year_out.csv` | One-year deletion paths for both baseline models |
| `sample_sensitivity.csv` | Five explicit ratio-model samples, HAC(2) inference |
| `temporal_predictions.csv` | Training endpoint, n, prediction and error for every evaluation year/rule |
| `temporal_scores.csv` | Common-scale RMSE and MAE |
| `fitted_values.csv` | Actual, fitted and residual baseline series |
| `education_joint_test.csv` | Conventional and HC3 two-restriction tests |
| `results/metadata/run.json` | Versions, input hashes, execution scope and numerical tolerances |
| `results/metadata/education_summary.json` | Education means, correlations, elasticity and plug-in derivative |

CSV tables are under `results/tables/`. Figures 00–08 are under `results/figures/`, with PNG previews and editable-text SVG exports. Their underlying values are the committed macro observations and these result tables. No AI-generated illustration is used as empirical evidence.

## Figure interpretation

00 maps the analytical workflow. 01 displays six source series with separate units. 02 compares intervals for fixed OLS coefficients and explicitly scaled changes. 03 displays residual paths and approximate ACF bands. 04 isolates the trend sensitivity of the nominal log-credit coefficient. 05 shows deletion sensitivity, not time-varying parameters. 06 compares conditional prediction errors. 07 compares the education distance association under additional controls. Detailed captions and accessible text descriptions accompany each use in the research report.

## Verification scope

The seven pytest cases cover source means/regression replication, an independently constructed HAC sandwich, three malformed input cases, temporal leakage and stored AR convergence/replication. `verify_repository.py` additionally checks local document targets, paired language documents, input fingerprints, figure pairs, stored numerical audits and protected-path exclusions. Its report is automatic consistency evidence, not independent validation of the historical data or a peer-review decision.

The live execution result is recorded in `results/metadata/validation.json`. Re-running the verifier replaces that record with the status of the current checkout. To inspect modifications after reproduction, use `git diff` in this repository only.

`credit_partition.csv` contains partial variance weights, slopes and contributions. `credit_predictions.csv` contains two rows per target, with predictions excluding and including credit and the reductions in squared and absolute loss. Figure 08 uses both tables.
