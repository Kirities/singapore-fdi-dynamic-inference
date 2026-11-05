# Educational attainment and geographic access

[简体中文](../zh-CN/education.md) · [Main report](report.md)

## Research question and sample

The companion analysis asks whether completed education is associated with prior achievement, local labour-market conditions and distance to a four-year college, and whether the distance association is sensitive to observed family characteristics. It preserves the second empirical setting in the supplied document without implying a shared causal model with Singapore FDI.

The public AER `CollegeDistance` extract has 4,739 observations. Selecting `region == "other"` yields the 3,796 non-West observations matching the supplied regressions. The source describes the High School and Beyond cohort observed in 1980 and followed in 1986. Education is a degree-based assignment of years rather than a continuously measured duration; distance is measured in tens of miles. The source description links the data to Rouse's research. This project reproduces the supplied regressions, not the instrumental-variable design in Rouse's original paper. [AER documentation, CollegeDistance](https://cran.r-project.org/web/packages/AER/AER.pdf); [Rouse, 1995](https://doi.org/10.1080/07350015.1995.10524596)

Raw observations are downloaded into `.private/` and not redistributed here. The delivered download SHA-256 is `7e41d11d682572b34de068b474c4d3b4e4c1778d5cce49ba73768cb10008abc7`.

## Reproduced models

The baseline is

$$E_i=\gamma_0+\gamma_s S_i+\gamma_u U_i+\gamma_w W_i+\gamma_d D_i+\varepsilon_i,$$

where \(E\) denotes education years, \(S\) the achievement score, \(U\) county unemployment, \(W\) the state manufacturing wage and \(D\) distance in ten-mile units. Sample means of score, unemployment, wage and distance are approximately 51.00193, 7.654874, 9.556499 and 1.724921, respectively. Education is correlated 0.476004 with score and −0.009724 with unemployment. These unadjusted correlations need not coincide with partial regression associations.

| Term | Baseline coefficient | Conventional standard error |
|---|---:|---:|
| Intercept | 9.304226 | 0.226578 |
| Score | 0.098149 | 0.002955 |
| Unemployment | 0.017641 | 0.009845 |
| Manufacturing wage | −0.054577 | 0.020152 |
| Distance | −0.054621 | 0.012568 |

The source's alternative model fits log education on log score, log unemployment and log wage, omitting distance. Its score elasticity is 0.344964. The quantity

$$0.344964\frac{\overline E}{\overline S}=0.093538$$

is a plug-in calculation at arithmetic sample means. It is not an average marginal effect from the fitted conditional mean, and it does not account for retransformation. Because distance is omitted in the log model, comparison with the levels model changes both functional form and conditioning set. A log of distance is not taken: zero distances are genuine observed values, not a reason to delete records or add an arbitrary constant.

## Control and functional-form sensitivity

The expanded level model adds the available gender, ethnicity, parental college, homeownership, urban-location, family-income and tuition controls. A further specification adds \((S_i-\overline S)^2\). These controls were selected as an exploratory assessment of observed confounding; they are not proven sufficient for causal identification, and some may belong to related behavioural pathways.

| Model | Distance coefficient | HC3 95% interval | HC3 p |
|---|---:|---:|---:|
| Baseline | −0.054621 | [−0.078538, −0.030705] | <0.0001 |
| Expanded controls | −0.032586 | [−0.057401, −0.007771] | 0.0101 |
| Expanded + quadratic score | −0.032735 | [−0.057537, −0.007934] | 0.0097 |

The distance association attenuates by about 40% in absolute magnitude after adding the controls, while remaining negative under HC3 inference. The quadratic score coefficient is 0.000241 with HC3 p = 0.4047. The result does not support adding complexity merely to obtain a different conclusion.

![Distance coefficients and HC3 intervals for three education specifications](../../results/figures/07_education_sensitivity.png)

## Joint restrictions and inference limits

The joint null \(H_0:\gamma_u=\gamma_w=0\) differs from conducting two separate t tests. The conventional F test gives F(2, 3791) = 4.1292, p = 0.0162; the HC3 Wald F approximation gives 4.2834, p = 0.0139. This joint rejection does not imply that both slopes are individually distinguishable from zero.

The extract lacks school and geographic cluster identifiers and survey-design weights. HC3 handles observation-specific heteroskedasticity, but not within-school or within-county dependence, and the results are not design-weighted population estimates. Geographic proximity is not randomly assigned; residential selection, college placement and unobserved family resources remain possible confounders. The contemporary association should not be read as an estimate of how adding a college would change attainment. The cohort also does not establish contemporary relationships in higher education.

Complete coefficients, joint tests and summary calculations are preserved in the shared results tables and [education summary](../../results/metadata/education_summary.json). Numerical agreement and negative confidence intervals support the reported conditional associations under the specified covariance convention; they do not remove the stated sampling and identification limits.
