# 参考文献与访问记录

[English](../en/references.md) · [BibTeX](../../references.bib)

## 研究文献

1. Dunning, J. H. (1988). The eclectic paradigm of international production: A restatement and some possible extensions. *Journal of International Business Studies, 19*, 1–31。[出版 DOI](https://doi.org/10.1057/palgrave.jibs.8490372)。用于理论定位，不作为实证识别策略。
2. Walsh, J. P., & Yu, J. (2010). *Determinants of foreign direct investment: A sectoral and institutional approach*. IMF Working Paper 10/187。[DOI](https://doi.org/10.5089/9781455202218.001)；[IMF 出版记录](https://www.imf.org/en/publications/wp/issues/2016/12/31/determinants-of-foreign-direct-investment-a-sectoral-and-institutional-approach-24135)。用于行业异质性背景。
3. Newey, W. K., & West, K. D. (1987). A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix. *Econometrica, 55*(3), 703–708。[DOI](https://doi.org/10.2307/1913610)；[1986 年 NBER 前期版本](https://www.nber.org/papers/t0055)。用于 HAC 方法；前期版本年份不同于期刊出版年份。
4. Duan, N. (1983). Smearing estimate: A nonparametric retransformation method. *Journal of the American Statistical Association, 78*(383), 605–610。[出版 DOI](https://doi.org/10.1080/01621459.1983.10478017)。用于对数结果的重转换。
5. Rouse, C. E. (1995). Democratization or diversion? The effect of community colleges on educational attainment. *Journal of Business & Economic Statistics, 13*(2), 217–224。[DOI](https://doi.org/10.1080/07350015.1995.10524596)；[普林斯顿记录](https://collaborate.princeton.edu/en/publications/democratization-or-diversion-the-effect-of-community-colleges-on-/)。用于数据来源说明，本项目不复现其工具变量设计。

## 数据与软件

- 世界银行：*World Development Indicators*。[FDI/GDP](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/BX.KLT.DINV.WD.GD.ZS)、[名义 FDI](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/BX.KLT.DINV.CD.WD)、[GDP 增长](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NY.GDP.MKTP.KD.ZG)、[贸易/GDP](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/NE.TRD.GNFS.ZS)、[CPI 通胀](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/FP.CPI.TOTL.ZG)、[私人信贷/GDP](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/FS.AST.PRVT.GD.ZS)元数据及[许可页](https://datacatalog.worldbank.org/public-licenses)。本项目数值输入转录自原报告，不是当前版本下载。
- Kleiber, C., & Zeileis, A.：CRAN *AER: Applied Econometrics with R* 手册中的 `CollegeDistance` 条目。[主要文档](https://cran.r-project.org/web/packages/AER/AER.pdf)标示版本 1.2-17；[下载器所用 Rdatasets 镜像](https://vincentarelbundock.github.io/Rdatasets/csv/AER/CollegeDistance.csv)。
- statsmodels：[ADF](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.adfuller.html)、[KPSS](https://www.statsmodels.org/stable/generated/statsmodels.tsa.stattools.kpss.html)、[SARIMAX](https://www.statsmodels.org/stable/generated/statsmodels.tsa.statespace.sarimax.SARIMAX.html)及[稳健协方差](https://www.statsmodels.org/dev/generated/statsmodels.regression.linear_model.OLSResults.get_robustcov_results.html)文档。访问的稳定版页面展示 0.14.6，实际运行安装为 0.15.0，二者分别记录。

## 访问与核验边界

来源核查于 2026 年 11 月 5 日进行，使用主要机构、出版社及软件记录。CRAN 手册、普林斯顿记录、IMF 出版页及相关软件文档可访问。部分出版社全文、DOI 端点和 IMF PDF 返回访问错误，相应位置使用书目记录、可检索的出版社摘要或机构记录，不声称已检查所有引用论文全文。原始 WDI 提取版本仍未知，实时元数据核查不能替代历史版本复现。
