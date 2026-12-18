# 复现步骤与结果索引

[English](../en/reproduction.md) · [项目概览](../../README.zh-CN.md)

## 环境与命令

应使用独立 Python 环境。本次记录运行在 Windows、Python 3.14.7 下完成，核心依赖为 NumPy 2.5.4、pandas 3.1.1、SciPy 1.18.1、statsmodels 0.15.0 和 Matplotlib 3.11.2。科学计算及测试的完整依赖闭包记录于 `requirements.lock.txt`；核对来源所用的 PDF 渲染器不属于分析依赖。本次未执行其他 Python 版本。

```bash
python -m venv .venv
```

Windows PowerShell 使用 `.venv\Scripts\Activate.ps1` 激活，POSIX 终端使用 `source .venv/bin/activate`。若本地策略限制激活，可直接调用虚拟环境内的 Python。

```bash
python -m pip install -r requirements.lock.txt
python scripts/run_analysis.py
python -m pytest -q
```

重建包括教育部分的全部交付结果时执行：

```bash
python scripts/fetch_education.py
python scripts/run_analysis.py --education .private/CollegeDistance.csv
python -m pytest -q
python scripts/verify_repository.py --run-tests
```

下载器仅需联网获取一次；存在本地提取文件后，分析无需外部服务。应将下载 SHA-256 与 `results/metadata/run.json` 比较；镜像后续修订可能影响结果，精确复现应保留匹配的本地文件。宏观输入已提交并记录哈希，因此无需原 PDF 或实时 WDI 下载。

分析脚本覆盖生成的表格和图形。仅运行宏观部分时，共享系数表及 OLS 核验表不含教育结果，执行记录也会更新；已有教育专用文件仍保留。使用 `--education` 才能完整重建本次交付。给定记录环境，计算结果在数值层面可重复，但 SVG 元数据、字体缓存及数值库差异可能导致图片并非逐字节一致。

## 结果索引

| 文件 | 用途 |
|---|---|
| `coefficients.csv` | 各 OLS 模型和协方差组合的区间、p 值、样本量和自由度 |
| `replication_audit.csv` | 原报告与复算 OLS 系数及标准误比较 |
| `ar_replication_audit.csv` | 原报告与复算动态模型参数比较 |
| `ar_error_comparison.csv` | 似然、AIC/BIC、收敛、根及创新项诊断 |
| `ar_error_coefficients.csv` | 转回原始解释变量单位的 AR 误差参数 |
| `model_fit.csv` | 模型内部拟合指标；不得跨不同因变量直接排序 |
| `diagnostics.csv` | 方差、序列相关、函数形式及稳定性诊断 |
| `stationarity.csv` | 两种确定性设定下的 ADF/KPSS，含边界警告 |
| `vif.csv` | 非截距解释变量 VIF |
| `descriptive_statistics.csv` | 原始及对数宏观序列的分布汇总 |
| `leave_one_year_out.csv` | 两个基准模型逐年剔除路径 |
| `sample_sensitivity.csv` | 比率模型的五种样本与 HAC(2) 推断 |
| `temporal_predictions.csv` | 每个评价年份及规则的训练截止年、样本量、预测和误差 |
| `temporal_scores.csv` | 同结果尺度的 RMSE 与 MAE |
| `fitted_values.csv` | 基准实际值、拟合值及残差 |
| `education_joint_test.csv` | 常规与 HC3 双约束检验 |
| `results/metadata/run.json` | 版本、输入哈希、执行范围及数值容差 |
| `results/metadata/education_summary.json` | 教育均值、相关系数、弹性及代入导数 |

CSV 均位于 `results/tables/`。图 00—08 位于 `results/figures/`，分别提供 PNG 预览和文字可编辑的 SVG。底层数值来自已提交宏观观测和结果表，没有以生成式插画代替实证证据。

## 图表解释

图 00 展示研究流程；01 分别标明六个来源序列的单位；02 在固定 OLS 系数下比较区间，并明确变化尺度；03 展示残差路径与近似 ACF 置信带；04 展示名义模型信贷对数系数的趋势敏感性；05 是观测删除敏感性，不是时变参数；06 比较条件预测误差；07 比较增加控制后的教育距离关联。主要报告提供图注及可读取的文字解释。

## 核验范围

七项 pytest 测试涵盖来源均值与回归复现、独立构造的 HAC 夹心协方差、三种异常输入、时间信息泄漏，以及已保存 AR 收敛与复现记录。`verify_repository.py` 还检查本地文档链接、中英文文件配对、输入指纹、图形配对、数值核验及保护路径排除。它是自动一致性证据，不是历史数据的独立验证或同行评审结论。

本次实际执行状态保存在 `results/metadata/validation.json`。重新运行检查器会以当前检出内容的状态替换该记录。复现后的修改可在本仓库内使用 `git diff` 检查。

`credit_partition.csv` 记录偏变异权重、斜率和贡献。`credit_predictions.csv` 每年两行，记录有无信用变量时的预测值及平方损失和绝对损失的降幅。图 08 使用这两张表。
