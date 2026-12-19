# 数据来源与测量记录

[English](../en/data.md) · [复现指南](reproduction.md)

## 新加坡来源观测

原报告共 62 页，提供年度观测和基准回归估计。[来源记录](../../data/provenance.json)列出原文件的 SHA-256 哈希值与相关页码。

公开宏观文件 [singapore_1975_2020.csv](../../data/source/singapore_1975_2020.csv)转录自第 58 页。每行对应一个日历年，每个数值保留原展示精度，共有连续完整的 46 年，没有插补。原报告将 WDI 列为上游数据库，但没有可复现的原始获取日期或版本。因此，该 CSV 是原报告的冻结快照，不是经过核对的当前 WDI 版本提取。

| 字段 | 计量方式 | 原报告对应 WDI 指标 |
|---|---|---|
| `year` | 日历年 | 1975—2020 年，含首尾年份 |
| `fdi_gdp` | FDI 净流入，GDP 百分比 | `BX.KLT.DINV.WD.GD.ZS` |
| `fdi_usd_million` | FDI 净流入，当期百万美元 | `BX.KLT.DINV.CD.WD` 除以 1,000,000 |
| `gdp_growth` | 实际 GDP 年增长率，% | `NY.GDP.MKTP.KD.ZG` |
| `trade` | 出口加进口，GDP 百分比 | `NE.TRD.GNFS.ZS` |
| `inflation` | CPI 年通胀率，% | `FP.CPI.TOTL.ZG` |
| `private_credit` | 私人部门国内信贷，GDP 百分比 | `FS.AST.PRVT.GD.ZS` |

映射依据原报告定义和指标目录，不代表已经与当前数据库逐行核对。`FS.AST.PRVT.GD.ZS` 是更广泛的金融机构口径，与仅银行口径的 `FD.AST.PRVT.GD.ZS` 不同。均值和回归表复现只能核查转录，不能独立验证 WDI 版本。

根据第 58 页表头及数值量级，FDI 金额以百万美元计，保留两位小数；EViews 汇总输出有时展示了底层更高精度。复现容差容纳这一展示精度差异。百分比变量保存为 `6.21`，而不是 `0.0621`。

## 基准与转换

[reported_coefficients.csv](../../data/source/reported_coefficients.csv)记录第 4、6、42、43 页的 OLS 系数及标准误；[reported_ar_coefficients.csv](../../data/source/reported_ar_coefficients.csv)记录第 55—56 页的 AR 误差输出。原表 p 值 `0.0000` 是舍入显示，不代表数学概率为零。新增计算的结果表保留更多数值精度。

派生宏观变量包括 `log_amount`、`log_credit`、`log_ratio`、时间趋势及明确的一阶差分。自然对数事先检查输入为正；可能为负的增长率和通胀率不取对数。样本剔除仅用于单独记录的敏感性分析，不修改冻结观测。

## 教育数据获取与映射

主要文档为 CRAN AER 手册第 23—25 页的 `CollegeDistance` 条目。下载器访问公开的 [Rdatasets CSV 镜像](https://vincentarelbundock.github.io/Rdatasets/csv/AER/CollegeDistance.csv)。AER 软件包标示 `GPL-2 | GPL-3`，但软件包许可不能直接视为解决所有上游数据权利。因此，仓库提供下载步骤和汇总结果，下载数据仅在本地保存。

完整提取含 4,739 行，`region == "other"` 保留 3,796 行。原变量 `ED`、`BYTEST`、`CUE80`、`STWMFG80`、`DIST` 分别映射为 `education`、`score`、`unemp`、`wage`、`distance`。二元控制由明确类别标签转换；族群指标为 `afam` 和 `hispanic`，参照组为 `other`。未虚构学校或地理聚类标识及调查权重。

## 来源标注与再使用

宏观上游来源为：**The World Bank: World Development Indicators: 具体提供机构见 WDI 各指标元数据。** 本 CSV 通过转录并保留原报告的舍入值形成，版本尚无法恢复。世界银行数据通常适用 CC BY 4.0，但受具体数据集及第三方条件约束，见[数据目录许可页](https://datacatalog.worldbank.org/public-licenses)及[指标元数据索引](references.md#数据与软件)。

外部数据和原始文档不属于本仓库软件 MIT 许可的适用范围。引用与再使用需保留原始归属及适用条款。该项目不代表世界银行、AER 维护者或原研究者的认可。

## 2026 年 12 月 18—19 日数据复核

本次使用留存的原报告文字及页面图像，未重新取得 PDF，无法复核其哈希。第 4、6、42、43 页文字中可找到 19 行 OLS 的系数、标准误和 p 值。第 55–56 页图像与 24 行 AR 参数和标准误一致。第 58 页图像确认了样本范围、单位及表格结构。原始 WDI 下载日期仍未知。

世界银行六个批量文件均标注更新于 2026 年 12 月 16 日。以 SGP 和年份匹配，名义 FDI 换算为百万美元后，276 个值中 255 个绝对差小于 0.005。[其余 21 项](../../data/wdi_differences_2026-12-16.csv)包括 2016–2020 年经济增长率、贸易占比、信贷占比和 FDI 占比，以及 1989 年 FDI 占比（9.47499553 对 9.48）。最大差异为 2016 年贸易占比，低约 1.5011 个百分点。通胀与名义 FDI 全部在容差内。差异本身无法区分历史修订与原表处理。

对同一 46 年样本使用新版全部未舍入值重估 FDI 占比方程，增长、贸易、通胀和信贷系数依次为 0.683165、0.047857、−0.627060、0.303466。经小样本校正的 HAC(2) 双侧 t 检验 p 值依次为 0.0036、0.0809、0.1708、约 3.35 × 10⁻⁸。四项系数方向与 5% 检验结论均未改变。此处只复算主方程，正文仍采用原表。

从 `https://api.worldbank.org/v2/en/indicator/{code}?downloadformat=csv` 依次下载上表六个代码的 ZIP 文件，每个文件名仅保留代码。运行 `python scripts/compare_wdi.py 文件夹路径`。端点会更新，精确复算需要同版 ZIP。差异表按世界银行 WDI 各指标来源计算，适用上列许可说明。

教育数据复核使用 [CRAN AER 1.2-17](https://cran.r-project.org/src/contrib/AER_1.2-17.tar.gz) 的 `data/CollegeDistance.rda`。按原行序展开因子标签后，与镜像 4,739 行的 14 个变量逐项比较，66,346 个值全部一致，不计行名。镜像 SHA-256 与来源记录一致，非西部样本为 3,796 人。
