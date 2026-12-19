# 新加坡 FDI 的自回归误差建模与 HAC 稳健推断

*金融深化、趋势敏感性与样本外预测（1975—2020 年）*

[English](README.md) · [研究报告](docs/zh-CN/report.md) · [分析代码](src/inference_lab/models.py)

新加坡私人部门信贷与外商直接投资在较长时期内同步扩张，水平回归可能同时捕捉长期趋势和短期波动。研究使用 46 个年度观测值分离这两部分变动，比较不同误差模型下的统计推断，并检验滞后信贷信息对样本外预测的贡献。

![2001—2020 年五种模型的条件预测均方根误差](overview.svg)

[导读图数据](results/tables/temporal_scores.csv) · [绘图代码](tools/render_overview.py)

## 信贷、趋势与统计推断

加入线性时间趋势后，信贷深度与外商直接投资之间的估计关联减弱了约 **74%**。1975—2020 年，新加坡私人部门信贷占 GDP 的比重每高 10 个百分点，外商直接投资净流入占 GDP 的比重平均高 **3.04 个百分点**。在同一组控制变量之外加入线性时间趋势后，估计差距缩小至 **0.79 个百分点**。

贸易开放度的估计则对标准误的计算方法敏感。保持回归方程不变，贸易系数为 0.0483，常规、HC3 和 HAC(2) 标准误对应的 p 值分别为 0.0371、0.1698 和 0.0772。GDP 增长率与 FDI 占比的正相关在三种方法下均较为明确。

控制增长、开放度和通胀后，线性时间趋势解释了剩余信用变异的 **77.08%**。在含滞后外资强度、时间趋势和滞后控制变量的模型中，加入滞后信用使 2001—2020 年预测均方根误差从 **6.34 升至 6.49** 个百分点。

## 基准回归与统计推断

基准 FDI/GDP 模型的解释变量均按百分点计量：

| 解释变量 | 系数 | 常规 p 值 | HC3 p 值 | HAC(2) p 值 |
|---|---:|---:|---:|---:|
| GDP 增长率 | 0.689946 | 0.0024 | 0.0059 | 0.0032 |
| 贸易/GDP | 0.048337 | 0.0371 | 0.1698 | 0.0772 |
| 通货膨胀率 | −0.630768 | 0.1096 | 0.1634 | 0.1671 |
| 私人信贷/GDP | 0.303613 | <0.0001 | <0.0001 | <0.0001 |

[完整系数表](results/tables/coefficients.csv)提供各协方差设定下的估计值、标准误、95% 区间、p 值、样本量与残差自由度。

![FDI 强度条件关联与不同的 95% 置信区间；贸易变量的推断对协方差估计方式敏感](results/figures/02_inference_comparison.png)

按信贷占比相差 10 个百分点换算，HAC(2) 的 95% 置信区间从 [2.13, 3.94] 变为 [−0.92, 2.50] 个百分点。控制共同趋势后，样本对信贷与 FDI 之间关联方向的估计更不确定。

2001—2020 年的 20 次扩展窗口检验中，加入趋势后，均方根误差从 6.22 降至 5.98 个百分点。每次检验都使用当年已实现的解释变量，衡量的是给定同期经济状况时的预测误差。 [预测误差表](results/tables/temporal_scores.csv)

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

[来源记录](data/provenance.json)列出原表页码和文件指纹。年度数据沿用原表的两位小数精度，原始 WDI 下载版本未知。配套的教育研究使用 3,796 条美国非西部地区观测，数据缺少学校和地理聚类标识。

软件使用 [MIT 许可证](LICENSE)。外部数据保留原来源条款，见[数据来源说明](docs/zh-CN/data.md)。软件许可证不适用于研究正文与原始文档。

重建结果表后，运行 `python tools/render_overview.py` 更新导读图。
