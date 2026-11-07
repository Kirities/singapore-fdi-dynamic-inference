# 新加坡 FDI 的自回归误差建模与 HAC 稳健推断

[English](README.md)

**新加坡 FDI、金融深化与模型设定敏感性，1975—2020 年**

![研究路径：测量、复现、统计推断与稳定性分析](results/figures/00_research_design.png)

本项目重建新加坡年度外国直接投资数据，复现原材料中的回归证据，并检验其解释能否经受协方差估计、确定性趋势、误差动态结构及评价区间的改变。配套的教育年限分析则将相同的推断原则应用于较大规模的横截面样本。

核心发现是：**系数能够复现，并不意味着其经济解释在不同设定下保持稳定。** GDP 增长在多种模型中与 FDI 强度保持正向关联；贸易开放度的统计显著性依赖推断方式；金融深化的较大关联则在控制时间趋势或持续性误差后明显减弱。本研究识别的是观察性条件相关关系，无法据此识别政策的因果效应。

## 证据概览

| 研究组成 | 已完成分析 |
|---|---|
| 新加坡数据 | 根据原材料数据表整理的 46 个年度观测、六个变量 |
| OLS 复现 | 新加坡与教育案例合计 19 个系数及其标准误，绝对容差为 `0.0001` |
| 动态模型复现 | 24 个 AR 误差模型参数及其标准误，数值容差为 `0.002` |
| 统计推断 | 常规、HC3 与 Bartlett HAC 协方差；HAC 滞后阶数为 1、2、4 |
| 模型设定分析 | 线性趋势、FDI 强度对数、一阶差分及 AR(1)—AR(3) 误差 |
| 稳定性分析 | 逐年剔除、五种样本定义、ADF/KPSS、RESET 与 CUSUM |
| 时间维度评价 | 2001—2020 年的 20 次扩展窗口条件预测 |
| 教育年限配套分析 | 3,796 个非西部观测；家庭控制变量、成绩非线性项及联合约束检验 |
| 研究成果文件 | 八幅图的 PNG/SVG 版本、可读取的结果表及相互独立的中英文文档 |

文中报告的拓展分析均已实际运行。这些分析是在阅读原材料结果之后形成的探索性研究，并非预注册检验。原始 PDF 不纳入公开仓库；[来源元数据](data/provenance.json)保存文件指纹与相关页码。

## 主要结果

基准 FDI/GDP 模型的解释变量均按百分点计量：

| 解释变量 | 系数 | 常规 p 值 | HC3 p 值 | HAC(2) p 值 |
|---|---:|---:|---:|---:|
| GDP 增长率 | 0.689946 | 0.0024 | 0.0059 | 0.0032 |
| 贸易/GDP | 0.048337 | 0.0371 | 0.1698 | 0.0772 |
| 通货膨胀率 | −0.630768 | 0.1096 | 0.1634 | 0.1671 |
| 私人信贷/GDP | 0.303613 | <0.0001 | <0.0001 | <0.0001 |

[完整系数表](results/tables/coefficients.csv)提供各协方差设定下的估计值、标准误、95% 区间、p 值、样本量与残差自由度。

![FDI 强度条件关联与不同的 95% 置信区间；贸易变量的推断对协方差估计方式敏感](results/figures/02_inference_comparison.png)

加入线性趋势后，名义 FDI 对数模型中信贷对数的系数从 **7.6898 降至 1.9699**；比率模型中的信贷系数从 **0.3036 降至 0.0790**，其 HAC(2) 区间跨过零。AR(2) 误差模型改善了似然拟合，但第 10 阶创新项诊断仍拒绝相应的无自相关原假设。这些结果要求对原材料中“决定因素普遍稳健”的叙事作出限定。

## 阅读路径

| 文档 | English | 中文 |
|---|---|---|
| 主要研究报告 | [Report](docs/en/report.md) | [研究报告](docs/zh-CN/report.md) |
| 数学方法与估计选择 | [Methods](docs/en/methods.md) | [方法说明](docs/zh-CN/methods.md) |
| 教育年限配套研究 | [Education analysis](docs/en/education.md) | [教育年限分析](docs/zh-CN/education.md) |
| 数据、单位与来源重建 | [Data provenance](docs/en/data.md) | [数据与来源](docs/zh-CN/data.md) |
| 复现步骤与结果索引 | [Reproduction](docs/en/reproduction.md) | [复现指南](docs/zh-CN/reproduction.md) |
| 对原材料解释的实质修订 | [Corrections](docs/en/corrections.md) | [修订说明](docs/zh-CN/corrections.md) |
| 参考文献与访问记录 | [References](docs/en/references.md) | [参考文献](docs/zh-CN/references.md) |

## 复现

要求 Python 3.11 或更高版本。已记录运行使用 Python 3.14.7；具体依赖版本见[执行记录](results/metadata/run.json)与 [requirements.lock.txt](requirements.lock.txt)。锁定文件记录的是已测试环境，不同 Python 版本可能无法取得相同的二进制安装包。

```bash
python -m venv .venv
# 根据所用终端激活 .venv。
python -m pip install -r requirements.lock.txt
python scripts/run_analysis.py
python -m pytest -q
```

依赖安装完成后，新加坡分析可以离线运行。完整重建教育分析时执行：

```bash
python scripts/fetch_education.py
python scripts/run_analysis.py --education .private/CollegeDistance.csv
python -m pytest -q
python scripts/verify_repository.py --run-tests
```

教育数据下载器访问 AER `CollegeDistance` 的公开镜像。原始教育观测仅保存在本地 `.private/` 中，公开仓库提供汇总估计与下载文件哈希。仅运行新加坡分析会将共享结果表更新为宏观部分，但不会删除已有的教育专用文件；重建本次交付的完整证据集应使用上述完整命令。

## 研究范围

本研究是历史样本的复现与模型设定分析，不是基于最新数据的投资预测。PDF 无法独立恢复最初的世界银行数据下载版本。因此，公开宏观观测保留原表的两位小数精度，而没有悄然用修订后的 WDI 数值替换。教育部分的下载数据缺少学校与地理聚类标识，HC3 推断无法处理这些层级的组内相关。

软件使用 [MIT 许可证](LICENSE)。外部数据保留原来源条款，见[数据来源说明](docs/zh-CN/data.md)。软件许可证不适用于研究正文与原始文档。
