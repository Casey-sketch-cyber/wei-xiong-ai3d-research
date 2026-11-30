# 表格加粗：突出重点数字

> Claude 起草，2026-11-30；作者已同意。交给 Codex 执行，完成后请 Claude 审查。这一轮只改表格里的字体粗细、分隔线和表注，**任何数值都不改**。

## 原则

- 加粗必须带信息。一种规则如果会把整列都加粗，那一列就不加粗，改在表注里用一句话说明。
- 两种加粗标准，各表只用其中一种，并在表注里写明：
  - **结果表**：同组内误差最小的值加粗，所有指标都是越小越好。
  - **差值表**：95% 置信区间整个落在实用阈值以外的差值加粗。MAE 的阈值是 ±0.01，LPIPS 是 ±0.02。这个标准与 Figure S1 的实心蓝点一致。
- 去掉整行加粗。要区分汇总行，用 `\midrule` 隔开。

## 逐表要求

| 表 | 做法 | 表注加一句（英文，按实际调整） |
| --- | --- | --- |
| 表 1 | 两个馆分别比，每个指标列里最小的值加粗 | “Bold marks the lowest value per metric within each collection; LaMa–MAT differences were within the practical margin (Table 2).” |
| 表 2 | 区间整个落在阈值外的差值加粗（MAE ±0.01，LPIPS ±0.02） | “Bold marks differences whose 95% CI lies entirely outside the practical margin (±0.01 MAE; ±0.02 LPIPS).” |
| 表 3 | 两个变化列中，区间整个落在 ±0.01 外的加粗。“Overall paired works” 一行去掉整行加粗，改用 `\midrule` 隔开；该行里的值仍按同一规则加粗 | 同表 2（只写 MAE） |
| 表 4 | 每个先导实验块内，Masked MAE、Local LPIPS 最小的值加粗，亮度偏差绝对值最小的值加粗；配对差值列按 ±0.01 规则加粗 | “Bold marks the best value within each protocol block (lowest error; luminance bias closest to zero) and paired differences whose 95% CI lies entirely outside ±0.01 MAE.” |
| 表 5 | 去掉四行整行加粗，用 `\midrule` 分开各组；只加粗两个馆开启安全检查时的总体可评分比例（78.1%、97.2%） | “Bold marks overall availability with the safety checker enabled.” |
| 表 6 | 每行（每种破损条件）里 MAE 最小的模型加粗 | “Bold marks the lowest MAE in each row.” |
| 表 7 | **不加粗**。PowerPaint v1、SDXL 两列每格的区间都在阈值以外，加粗会把整列都加粗 | “All PowerPaint v1 and SDXL intervals lie entirely above +0.01; all MAT intervals lie within ±0.01.”（先核对这句是否属实） |
| Table S2 | MAE 行按 ±0.01 规则加粗，与 Figure S1 的实心点逐一对应；保留面板标题和表头的粗体，去掉其它强调 | 同表 2 |

## 核对

1. 用脚本判断哪些格子该加粗，不要手挑。把规则写成可复跑的小脚本，比如 `docs/paper/peerj-cs/tables/emphasis_check.py`，输出每张表的加粗清单，并附在 PR 里。
2. 改前和改后，把 `\textbf{}` 剥掉后逐字对比表格，确认数值、行列和顺序都没变。
3. Table S2 的加粗格子数与 Figure S1 的实心点数一致（34 项里实心的那些）。
4. 重编 PDF，看一遍加粗后的效果；更新投稿包和清单哈希。可以和 §4.3 “Visual audit.” 那次重编合并成一次。
