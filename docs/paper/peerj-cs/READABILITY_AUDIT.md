# PeerJ 可读性修订的数字核查

基准稿为 `f8d8da3`，Gemini 修订为 `a130e5d`。下表与分节附表记录由 Codex 复核的最终稿。按段落和比较配对保留符号、单位、分母和区间，重复出现的数字按所在语境核对。四位小数按数值字符去重的交叉检查覆盖 203 项从 Results 移出的值，分节表另记重复出现、整数、比例及参数。

## 核对结论

- 保留的 Results 点估计及区间与对应表行一致。新增的量级表述从同一比较的均值或既定实用阈值换算。
- 修正五项 SDXL 指标的量级概括、PowerPaint 的 LaMa 参照、排除分析的范围、两种缺损尺寸的归属，以及预填色符号和 LaMa 分层阈值的表述。安全开启、被拦截重放和混合队列的结果按各自分母报告。Chicago 的组间区间仍明确跨零。
- Table S2 注释明列可从既有计数核对的 720、96、360、35/90、26/90 和 360/360。措辞修正保留了有表格对应的数值精度。讨论中保留 0.0123 这一原值，出处见下方。
- 摘要、关键词、六张正文图及其图注、表 1–7、致谢、声明、参考文献与比较基准一致。正文图 5、图 6 在 LaTeX 中分别使用内部标签 `figure:6`、`figure:5`，编译后的标号及首次引用仍为 1–6。Methods 中提前出现的编号正文表引用已整理，首次引用按 1–7。

## Results 数字密度

按可见小节正文统计。排除图表块、标题、引用及图表号，数字串含整数和小数，统计每 100 个英语词的数字数。保留正文提到的版本号和计量数字，单独统计形如 [下限, 上限] 的区间。

| 小节 | 基准稿数字密度 | Gemini 数字密度 | 核对稿数字密度 | 基准稿区间数 | 核对稿区间数 |
| --- | ---: | ---: | ---: | ---: | ---: |
| §4.1 | 27.30 | 8.53 | 8.56 | 14 | 3 |
| §4.2 | 37.97 | 11.48 | 11.65 | 12 | 3 |
| §4.3 | 38.15 | 8.59 | 8.35 | 24 | 6 |
| §4.4 | 26.13 | 6.32 | 6.10 | 5 | 2 |
| §4.5 | 19.48 | 8.82 | 8.50 | 2 | 2 |

各小节均低于每百词 12 个数字，区间共 16 个，原为 57 个。

## Results 以外的删减与改写

| 原位置 | 移出、重排或换算的量 | 可读出处或处理 |
| --- | --- | --- |
| Introduction 的第一、第二项贡献 | 约 45% 降幅改为近一半，模型卡 0.99 改用短名 | Table 3 Overall paired works 和 Table S2 G 注（44.7%），Table 4 图注及 Methods §3.3（0.99）。 |
| Methods §3.1 | 原尺度先导 16 幅及 Cleveland 原掩码 60 幅在流程概述中省去重复 | Table S1 的 SDXL 总体样本与 Table 3 图注，Methods §3.3 仍给出两项。 |
| Methods §3.3 主参数和原掩码敏感性 | 512-pixel 两处重复已集中；原掩码 720 每馆 | 512 在 main setup 定义及两项对照说明保留，Table S2 A–C 注直接给出两模型各 360、每馆合计 720。 |
| Methods §3.3 预填与重放 | 0.99、8.0、20、2026、512 重复项，中心 60 幅（5%）、原尺度 16 幅（每色 96）、全量 ring 360；重放 19 幅、79 条重复及混合队列的 360 | Table 4 图注和 main/model-card setup 定义，Table S2 D–F 及 H 注，Table 5 的混合队列行。 |
| Discussion §5.1 | MAT–LaMa 分层最大 MAE 0.0045、LPIPS 0.0123，以及原文的 −0.0847 至 −0.1685、0.1114/0.0325 | Table 7（Chicago 纸本水墨、MAT）、Table 4 黑色两行、Table S2 E 行分别覆盖。0.0123 恢复在正文，范围为分层点估计。冻结 CMA 主实验汇总的油画木板组点估计是 0.0123238574，区间上限略高于 0.02，因此不据此宣称所有组的区间均在实用阈值内。 |
| Discussion §5.2–5.3 | 0.047 至 0.190 改为同表四位小数 0.0471 和 0.1901；16 改拼写；其余范围不变 | Table 3 / Table S2 G 和 E；除以 0.01 为约五至十九倍。16 幅在 Supplementary Note S1 与 Table S1。 |

## Results 分节交叉表

以下保留对基准稿与 Gemini 原提案的详细逐项核对。前面的核对结论记录了随后落实的修正。

## §4.1 四模型排序

| 原稿位置及移出正文的量 | 核对到的可读表格位置和解释 |
| --- | --- |
| 第 1 段，Cleveland 41 幅完整作品的 246 个条件。Chicago 54 幅完整作品的 324 个条件。 | Table 1 图注。41、54 仍留在正文。246、324 各为对应作品数乘每幅六条件。 |
| 第 1 段，Cleveland 完整队列 LaMa 0.0315、MAT 0.0339、PowerPaint v1 0.0581、SDXL 0.3076。 | Table 1 的 Cleveland（n = 41）四个模型行，Masked MAE 列。 |
| 第 1 段，Chicago 完整队列 LaMa 0.0387、MAT 0.0421、PowerPaint v1 0.0650、SDXL 0.2709。 | Table 1 的 Chicago（n = 54）四个模型行，Masked MAE 列。 |
| 第 1 段，SDXL 主设置 strength = 1.0。 | Table S2 的 D–F 注，另见修订稿 §3.3 对 main setup 的定义。 |
| 第 2 段，Chicago MAT 比较的 60 幅与 MAE 差 +0.0032 [0.0023, 0.0041]。 | Table 2 的 Chicago × MAT 行。Cleveland 的 60 幅及 +0.0022 [0.0015, 0.0030] 仍在正文。 |
| 第 2 段，Cleveland MAT 的局部 LPIPS 差 +0.0102 [0.0070, 0.0135]。 | Table 2 的 Cleveland × MAT 行，Local LPIPS difference 列。 |
| 第 2 段，Chicago MAT 的局部 LPIPS 差 +0.0088 [0.0066, 0.0110]。 | Table 2 的 Chicago × MAT 行，Local LPIPS difference 列。 |
| 第 2 段，Chicago PowerPaint v1 的 MAE 差 +0.0263 [0.0221, 0.0310]。 | Table 2 的 Chicago × PowerPaint v1 行。Cleveland 的 +0.0266 [0.0203, 0.0337] 仍在正文。 |
| 第 2 段，Chicago SDXL 主设置的 MAE 差 +0.2480 [0.2035, 0.2956]。 | Table 2 的 Chicago × SDXL (main) 行，60 幅。此区间与下述 59 幅排除检查不同。 |
| 第 3 段，Cleveland 原掩码 LaMa 和 MAT MAE 分别降低 0.0040 [0.0033, 0.0047]、0.0055 [0.0046, 0.0064]，均基于 60 幅。 | Table S2 A 的 CMA × LaMa / original input mask 和 CMA × MAT / original input mask 行。表内采用原掩码减共享扩张掩码，分别为 −0.0040 [−0.0047, −0.0033]、−0.0055 [−0.0064, −0.0046]。 |
| 第 3 段，Cleveland 原掩码 41 幅共同完整作品 LaMa 0.0276、MAT 0.0285。 | Table S2 A–C 注中的 CMA 完整四模型队列。与 A 主行的全 60 幅配对均值分开。 |
| 第 3 段，Chicago 原掩码 LaMa 和 MAT MAE 分别降低 0.0058 [0.0047, 0.0070]、0.0081 [0.0066, 0.0097]，均基于 60 幅。 | Table S2 A 的 AIC × LaMa / original input mask 和 AIC × MAT / original input mask 行。表中的同向有符号差为 −0.0058 [−0.0070, −0.0047]、−0.0081 [−0.0097, −0.0066]。 |
| 第 3 段，Chicago 原掩码 54 幅共同完整作品 LaMa 0.0325、MAT 0.0334。 | Table S2 A–C 注中的 AIC 完整四模型队列。 |
| 第 3 段，Cleveland 排除 The Trinity 后 59 幅，SDXL 减 LaMa 的主设置 MAE 差 +0.2597 [0.2137, 0.3065]，环带预填充差 +0.0776 [0.0704, 0.0852]。 | Table S2 B 的 CMA × SDXL / main setup 和 CMA × SDXL / ring prefill 行，均为 n = 59。 |
| 第 3 段，Chicago 排除挂卡水彩后，MAT +0.0031（59 幅）、PowerPaint v1 +0.0265（53 幅）、SDXL +0.2480（59 幅）。 | Table S2 B 的 AIC 卡托水彩排除组三行。等值的 +0.2480 在此为 59 幅排除行的点估计。ID aic-114337 在正文和 Table S2 A–C 注保留。 |

保留值和定量措辞核对。Table 1 的 41/54 幅和两馆 SDXL 平均 Lab 色差 30.5106/26.4494 支撑“均高于 26”。PowerPaint 对 LaMa 的局部 LPIPS 和 DISTS 分别在 Cleveland 为 0.1696/0.0643 ≈ 2.64 和 0.1417/0.0491 ≈ 2.89，在 Chicago 为 0.1482/0.0685 ≈ 2.16 和 0.1234/0.0570 ≈ 2.16。比较的参照必须写明为 LaMa，Chicago 的 PowerPaint/MAT LPIPS 比值仅约 1.92。Table 1 的 SDXL/LaMa 误差比随指标和馆藏从约 5.1 到 38.4，故将“所有五个指标均近一个数量级”收回到已核实的“五个指标均明显更高”。Table 2 精确支持 Cleveland 的三个保留差和区间 +0.0022 [0.0015, 0.0030]、+0.0266 [0.0203, 0.0337]、+0.2690 [0.2203, 0.3186]；+0.2690 高于归一化范围的四分之一。§3.4 的 MAE 和 LPIPS 实用阈值 0.01 和 0.02 未变，“约 2.55 灰阶”由 0.01 × 255 得出，已在 §3.4 定义。两馆 MAT–LaMa LPIPS 区间的上限均低于 0.02。排除结论限于 Table S2 B 报告的比较，Cleveland 表内仅报告 SDXL 主设置与环带设置减 LaMa。

## §4.2 掩码漏覆盖和对齐

| 原稿位置及移出正文的量 | 核对到的可读表格位置和解释 |
| --- | --- |
| 第 1 段，Cleveland 360 个计划条件。 | Table S2 G 注的 360 计划条件分母和 Table 3 图注。60 幅仍在正文。 |
| 第 1 段，较宽几何的漏覆盖 22.46%（5% 裂纹）、25.01%（5% 剥落）、13.85%（1% 广片缺失）、6.63%（5% 广片缺失）。 | Table 3 对应四行的 Missed hole pixels 列。1% 裂纹 59.54% 和 1% 剥落 52.93% 仍在正文。 |
| 第 1 段，扩张比例 2.649×（1% 裂纹）、2.870×（1% 剥落）、1.164×（5% 广片缺失）。 | Table 3 对应三行 Stride-8 expanded / original area ratio 列。前两项承接“接近三倍”。 |
| 第 2 段，PowerPaint v1 的 40 幅对应 240 个完整条件，MAE 原值 0.1055 → 0.0583。 | Table 3 Overall paired works 行 PowerPaint v1 列与表注，Table S2 G 的 CMA exact common cohort × PowerPaint v1 行和 G 注。 |
| 第 2 段，PowerPaint v1 的局部 LPIPS 0.2139 → 0.1714；差 −0.0425 [−0.0593, −0.0248]。 | Table S2 G 的 CMA exact common cohort × PowerPaint v1 行，Local LPIPS。 |
| 第 2 段，PowerPaint v1 的逐像素色差 11.0931 → 6.3145；差 −4.7786 [−5.8002, −3.8261]。 | Table S2 G 同行，Pixel ΔE00。 |
| 第 2 段，PowerPaint v1 的平均 Lab 色差 8.5506 → 3.5543；差 −4.9963 [−6.0864, −3.9571]。 | Table S2 G 同行，Mean Lab ΔE00。 |
| 第 2 段，PowerPaint v1 的局部 DISTS 0.1650 → 0.1430；差 −0.0220 [−0.0340, −0.0096]。 | Table S2 G 同行，Local DISTS。 |
| 第 2 段，PowerPaint v1 的 1% 裂纹 −0.1494、1% 剥落 −0.1707、5% 裂纹 +0.0164、5% 广片缺失 +0.0206。 | Table 3 对应四个几何行的 PowerPaint v1 MAE change 列。结论需限定为 5% 广片缺失，1% 广片缺失为 −0.0016，区间跨零。 |
| 第 2 段，原掩码与扩张掩码下 PowerPaint v1 完整作品数 44/60 和 41/60，两类油画条目 64→55/90 和 70→64/90。 | Table S2 G 注，布面油画和木板油画分述。300/360（83.3%）、281/360（78.1%）仍在正文。 |
| 第 2 段，两个掩码都可评分 275 个条件，仅原掩码 25 个，仅扩张 6 个，两者皆未评分 54 个。 | Table S2 G 注的可评分状态交叉计数。 |
| 第 3 段，SDXL 60 幅共 360 个配对条件，MAE 原值 0.3007 → 0.3015。 | Table 3 Overall paired works 行 SDXL 列和图注，Table S2 G 的 60 幅 CMA main cohort × SDXL 行与 G 注。 |
| 第 3 段，SDXL 局部 LPIPS 差 +0.0035 [−0.0030, 0.0101]、局部 DISTS 差 +0.0074 [0.0041, 0.0107]。 | Table S2 G 的 60 幅 CMA main cohort × SDXL 行。DISTS 点变化较小，区间高于零。 |
| 第 3 段，SDXL 的 1% 裂纹 −0.0704、1% 剥落 −0.0652、5% 裂纹 −0.0034（区间跨零）、1% 广片缺失 +0.0269、5% 剥落 +0.0594、5% 广片缺失 +0.0574。 | Table 3 对应六个几何行的 SDXL MAE change 列。结论应指明 SDXL 的两种广片缺失尺寸都上升。 |
| 第 3 段，四模型同一交集的 40 幅对应 240 条件。原掩码 LaMa、MAT、PowerPaint v1、SDXL 的 MAE 0.0274 / 0.0284 / 0.1055 / 0.3087；共享扩掩码 0.0313 / 0.0337 / 0.0583 / 0.3115。 | Table S2 G 的四条 CMA exact common cohort 行及 G 注。PowerPaint 的 0.1055、0.0583 与第 2 段是同一统计量的再次引用，SDXL 此处 40 幅与同段上述 60 幅另行统计。40 幅仍在正文。 |
| 第 4 段，16 幅原尺度先导，随机种子 2026，1% 裂纹与剥落漏覆盖约 53%–56%。 | Table S1 的 Crack 1% 和 Flake 1% 行列有 SDXL / PowerPaint 的漏覆盖 55.96% / 56.29%、53.14% / 53.14%，支持原稿整数取整。Table S1 Overall 行列出 n = 16，表后注见 seed 2026。 |
| 第 4 段，原尺度先导 12 幅完整作品的 PowerPaint v1 MAE 0.0974 → 0.0550，降幅 43.5%；1% 裂纹 −0.1252、1% 剥落 −0.1553。 | Table S1 Overall、Crack 1%、Flake 1% 行及表后注。总体差 −0.0424 [−0.0617, −0.0251] 仍在正文，“超过五分之二”由表注的 43.5% 验证。 |
| 第 4 段，原尺度先导 16 幅 SDXL MAE 0.2963 → 0.2730；差 −0.0233 [−0.0374, −0.0104]。 | Table S1 Overall native pilot 行，SDXL MAE change 列，n = 16 表头与该行统计口径一致。 |
| 第 4 段，中心掩码先导 60 幅，紧凑 5% 孔洞原始漏覆盖 7.19%，SDXL MAE 差 +0.0179 [0.0076, 0.0310]，LaMa 差 +0.0072 [0.0043, 0.0107]。 | Table S2 C 的两条 CMA center-masked pilot 行，均 60 幅，A–C 注列 7.19%。5% 孔洞面积仍在正文。 |

保留值和定量措辞核对。Table 3 图注和 Table S2 G 注支持 60 幅、8× 下采样、8×8 网格、六种几何、对齐后零漏覆盖、1% 裂纹 59.54% 与 1% 剥落 52.93%。Table 3 和 Table S2 G 的 40 幅完整配对队列支持 PowerPaint −0.0471 [−0.0589, −0.0360]，44.7% 的相对降幅来自未舍入均值；4.71 倍既定 0.01 MAE 阈值支持“约五倍”。Availability 百分比来源为 300/360 = 83.33…%、281/360 = 78.05…%。Table 3 与 Table S2 G 验证 SDXL 60 幅对齐差 +0.0008 [−0.0081, 0.0101]。精确四模型交集 40 幅未变，掩码扩张前后 LaMa 和 MAT 均最接近，PowerPaint v1 与 SDXL 随后。Table S2 C 和 Table S1 分别保留中心掩码先导和原尺度先导的对照口径。

### §4.3 · Prefill initialization

基准稿 `f8d8da3` 与 Gemini 稿 `a130e5d` 的对应数据段都是 `manuscript.tex` 第 202、206、208 行。以下按原段落和比较逐项核查。均值用“对照组 → 比较组”的顺序；括号区间是配对作品级 95% bootstrap 区间。

#### 删项及可读出处

| 原段与比较 | 从该处移走的数值 | 可读表、行或补充注释 |
| --- | --- | --- |
| 202 · 固定 model-card 设置 | strength 0.99、CFG 8.0、请求 20 步、实际 19 步、Diffusers v0.35.2、512 分辨率、seed 2026 | Table 4 图注及 Table S2 D–F 注列前述设置。Diffusers **v0.35.2** 见 Supplemental Note S2 的 SDXL 条目。实际 19 步及计算条件亦见 Note S3。§3.3 保留全部参数。 |
| 202 · 原尺度黑色与环带色，全队列 | 16 幅、每色 96 条条件；MAE 0.1513 → 0.0981；LPIPS 0.4208 → 0.3781，−0.0427 [−0.0857, −0.0076]；亮度偏差 −0.0847 → +0.0339，+0.1186 [0.0768, 0.1685] | Table 4 的 native-scale pilot 黑色与 8-px 环带色两行。Table S2 D 的 native-scale Ring mean vs. Black（源 126 行起）给差值及区间。Table 4 的 16×6 等于 96，逐色应用相同条件。 |
| 202 · 原尺度中灰与环带色 | 中灰 RGB 128、MAE 0.1302、亮度偏差 +0.0553；MAE +0.0321 [0.0136, 0.0543] | Table 4 的 native-scale pilot Mid-gray 行；Table S2 D 的 native-scale Mid-gray vs. Ring mean（135 行起）。§3.3 也保留 RGB 128。 |
| 202 · 原尺度 5% 连片缺损 | MAE 0.2332 → 0.1195 | Table S2 D 的 native-scale 5% contiguous-loss Ring mean vs. Black（144 行起）。该行保留条件样本量 16。其 −0.1137 [−0.2137, −0.0272] 仍在正文。 |
| 202 · 中心遮挡黑色与中灰 | 60 幅；MAE 0.2342 → 0.1777，−0.0566 [−0.0851, −0.0287]；亮度偏差 −0.1685 → +0.0251 | Table 4 中心 5% 遮挡的 Black、Mid-gray 行（60×1）；Table S2 D 的 center-masked Mid-gray vs. Black（153 行起）。 |
| 202 · 中心遮挡黑色与环带色 | 共用黑色 MAE 0.2342、环带色 MAE 0.1618；亮度偏差 −0.1685 → +0.0188 | Table 4 中心 5% 遮挡的 Black、8-px ring mean 行；Table S2 D 的 center-masked Ring mean vs. Black（162 行起）。其 −0.0725 [−0.0998, −0.0475] 仍在正文。 |
| 202 · 段末重复报告 | 两种遮挡协议的 MAE 降幅幅值 0.0532、0.0725；16 幅的 5% 连片缺损幅值 0.1137；样本与条件标签 16、5% | Table 4 respective native/center black-to-ring 行、Table S2 D（126、144、162 行起）；三处有符号的估计仍在正文。实践阈值 0.01 移到段首，五到七倍的量级仍在段末。 |
| 206 · Cleveland 全队列设置与分母 | 环带方案 strength/CFG/步数 0.99/8.0/20（随后又一次简写 0.99）；主方案 1.0/7.5/25；360 条条件、第二次重复的 60 幅 | Table S2 D–F 注有两种设置的定义，§3.3 给完整名称。Table S2 E 的全队列三行均为 n=60，§3.2 的程序遮挡设计为每幅 6 种条件。旧稿直接写明环带方案 360 条条件，CSV 对应行为 n_conditions=360。建议在 S2 E 注直接印出 60×6=360。 |
| 206 · 环带方案对 SDXL 主方案，MAE | 0.3015 → 0.1114 | Table S2 E 的 CMA main cohort Ring vs. SDXL main（172 行起）。−0.1901 [−0.2354, −0.1460] 仍在正文。 |
| 206 · 同一比较，LPIPS | 0.4920 → 0.3816，−0.1104 [−0.1348, −0.0856] | Table S2 E 该行 Local LPIPS 列。 |
| 206 · 同一比较，像素对 ΔE00 | 31.3677 → 12.9671，−18.4006 [−22.6573, −14.2282] | Table S2 E 该行 Pixel ΔE00 列。 |
| 206 · 同一比较，平均 Lab ΔE00 | 30.0251 → 8.5715，−21.4536 [−25.6475, −17.2692] | Table S2 E 该行 Mean Lab ΔE00 列。 |
| 206 · 同一比较，DISTS | 0.3438 → 0.3209，−0.0229 [−0.0336, −0.0119] | Table S2 E 该行 Local DISTS 列。 |
| 206 · 环带方案对共享输入 LaMa、MAT | MAT MAE +0.0767 [0.0691, 0.0850]；LaMa LPIPS +0.3153 [0.2923, 0.3397]；MAT LPIPS +0.3052 [0.2812, 0.3302] | Table S2 E 的 Ring vs. LaMa（181 行起）及 Ring vs. MAT（190 行起）。LaMa MAE +0.0789 [0.0714, 0.0870] 仍在正文。 |
| 206 · 环带方案对 LaMa，CMA 分层 | 布面油画 +0.0763、木板油画 +0.0790、纸本水彩 +0.0834、纸本水墨 +0.0771；“95% 下界均超过 0.01”的置信度限定 | Table S2 E 199、208、217、226 行起，各 15 幅；四个下界分别 0.0633、0.0625、0.0682、0.0624，全部超过 0.01。全表注给 95% 口径。 |
| 208 · 中心遮挡分辨率与提示词敏感性 | 60 幅配对样本；1024 模型卡与主方案比较时第二次说明 strength=1.0，改由命名设定承担 | Table S2 F 各行 n=60（236–288 行），Table S2 D–F 注定义 SDXL 主设置 strength=1.0。§3.3 也给参数。主设置分辨率比较的第一次 strength=1.0 仍在正文。 |
| 208 · 中心遮挡主设置 1024 对 512 | MAE 0.2647 → 0.2492，−0.0156 [−0.0342, 0.0029]；LPIPS −0.0728 [−0.0858, −0.0602]；DISTS −0.0503 [−0.0614, −0.0395] | Table S2 F 的 SDXL 1024 main vs. SDXL 512 main（236 行起）。 |
| 208 · 中心遮挡空提示对恢复提示 | MAE −0.0327 [−0.0522, −0.0133]，空提示均值 0.2320 | Table S2 F 的 SDXL 512 empty prompt vs. SDXL 512 restoration prompt（245 行起）。 |
| 208 · 两条中心遮挡支路对共享输入 LaMa | 1024 支路 MAE +0.1728 [0.1387, 0.2097]，空提示支路 +0.1519 [0.1261, 0.1801] | Table S2 F 的 SDXL 1024 vs. aperture-matched LaMa（254 行起，stride 4），及 SDXL 512 empty vs. aperture-matched LaMa（263 行起，stride 8）。 |
| 208 · 同为 1024，模型卡设置加黑色对主设置 | 模型卡方案的 strength=0.99 详数用命名替代；MAE 0.2492 → 0.3465；亮度偏差 +0.0697 → −0.3483 | Table S2 F 的 SDXL 1024 model-card + black vs. SDXL 1024 main（272 行起）；D–F 注保留 strength=0.99。MAE +0.0974 [0.0300, 0.1603] 仍在正文。 |
| 208 · 同为模型卡设置加黑色，1024 对 512 | DISTS −0.0284 [−0.0419, −0.0141] | Table S2 F 的 SDXL 1024 model-card + black vs. SDXL 512 model-card + black（281 行起）。 |

#### 保留值、导出值及措辞核对

| 新稿陈述 | 核对 |
| --- | --- |
| native black-to-ring −0.0532 [−0.1029, −0.0123] 和“超过三分之一” | 与 Table 4 / S2 D 同值同小数位。0.0532÷0.1513=35.2%。8 像素环带见 Table 4 及 §3.3。 |
| 5% contiguous-loss black-to-ring −0.1137 [−0.2137, −0.0272]、误差约减半 | Table S2 D 同值同小数位，0.1137÷0.2332=48.8%。D–F 注确认这是六个 native 条件的最大均值降幅。 |
| center black-to-ring −0.0725 [−0.0998, −0.0475]；8-bit 尺度约 18 灰阶 | 与 Table 4 / S2 D 同值同小数位。0.0725×255=18.4875，约 18。这里是归一化 RGB MAE 的尺度换算。 |
| 两种 crop 协议“five to seven times” 0.01 的阈值 | 0.0532÷0.01=5.32，0.0725÷0.01=7.25，旧稿措辞作为约数成立，推荐补 “about”。 |
| Cleveland n=60 的环带方案差值 −0.1901 [−0.2354, −0.1460]、“nearly two thirds” | Table S2 E 同值同小数位；0.1901÷0.3015=63.05%。LPIPS、DISTS、两种 ΔE00 的估计都小于零。这里比较同时改变 strength、CFG、步数和预填色， “the combined setup cut” 最明确。 |
| 同队列对 LaMa +0.0789 [0.0714, 0.0870]，“more than three times LaMa’s error”，对 MAT 间距相近 | Table S2 E 同值同小数位，0.1114÷0.0325=3.43；对 MAT 的差值为 +0.0767。分层阈值陈述应注明 **gap to LaMa**，因为 E 的分层行是相对 LaMa。 |
| 中心 pilot 两条稳健性支路“more than fifteen times” 0.01 阈值 | Table S2 F 的点估计分别为 17.28 倍、15.19 倍。主设置 1024 相对 512 的 MAE 区间跨零，LPIPS 和 DISTS 区间均小于零。空提示相对恢复提示的 MAE 区间小于零。 |
| 1024 模型卡 + 黑色对主设置 +0.0974 [0.0300, 0.1603]，伴随更强负亮度偏差；同模型卡参数 1024 对 512 的 DISTS 下降 | Table S2 F 同值同小数位，亮度偏差由 +0.0697 转为 −0.3483。后一比较的 DISTS −0.0284 [−0.0419, −0.0141]。 |
| 12 个审计条件、2 个逐像素复现，§4.3 标题的 strength<1.0 | 12、2 与 Supplemental Note S3 一致；“12 outputs”准确地是 12 个条件（源总共来自 11 幅作品），不是 12 幅。标题数值在原修订中均相同，方法用 Note S3 支撑。 |

第 202 行的 “reversed output brightness” 应改为 “reversed the sign of luminance bias”。被核对的量是输出减参考的带符号亮度偏差；Table 4 两个 pilot 的偏差均由负值转为正值。第 206 行的分层句可表述为 “In every medium-and-support group, the lower confidence bound for the gap to LaMa exceeded the 0.01 practical margin.” 两处均无需变更实际估计。建议 Table S2 注释列出 96 与 360 两个条件数便于按原值检索。

### §4.4 安全拦截与重放

逐段对照 `f8d8da3` 与 `a130e5d` 的正文第 212、216、218 行。按原始段落分别统计阿拉伯数字，不计图表编号、引用或模型版本号。Gemini 稿三段共删 64 次数值出现，新增一个明确作品分母 41。下表的数字组合按原段上下文列出，重复出现保留核对记录。

| 原段落 | 删减的数字与口径 | 可读出处与核验 |
| --- | --- | --- |
| 开头，Cleveland 总量 | 281/360 计划条件中可评分，79 个条件被拦截 | Table 5「Cleveland (safety checker on)」281/360；同表图注及「Cleveland conditional replay」79/79；Table S2 H 注释同时给 281 原通过、79 次重放。 |
| 开头，Cleveland 布面油画 | 拦截 35/90，可评分 61.1%，8/15 幅完整 | Table 5 同行 55/90 可评分、61.1%、8/15。35 是 90−55 的直接推导；原审 Table 5 未明列 35。严格按表内明列要求，可在 Table S2 H 注释补写 35/90。 |
| 开头，Cleveland 木质基底油画 | 拦截 26/90，可评分 71.1%，8/15 幅完整 | Table 5 同行 64/90 可评分、71.1%、8/15。26 是 90−64 的直接推导；可在 Table S2 H 注释补写 26/90。 |
| 开头，Cleveland 纸本水彩 | 78/90、86.7%、12/15 幅完整 | Table 5「Watercolor on paper」Cleveland 行逐项相同。 |
| 开头，Cleveland 纸本水墨 | 84/90、93.3%、13/15 幅完整 | Table 5「Ink on paper」Cleveland 行逐项相同。 |
| 开头，Chicago 总量 | 可评分 350/360，54/60 幅完整中的计划分母 60 | Table 5「Chicago (safety checker on)」350/360、54/60；54 已留正文。 |
| 开头，Chicago 布面油画与纸本水彩 | 布面 96.7%、87/90；水彩 100%、90/90 | Table 5 对应 Chicago 两行相同，水彩显示 100.0%。 |
| 开头，其余模型 | 两馆 LaMa、MAT、SDXL 各 360/360 | Table 2 对 LaMa 的 MAT、SDXL 比较均为 60 幅完整作品，两馆一致。Table 5「Complete 6-condition works」定义每幅六条件，故可推导 60×6/360。两馆冻结报告 `docs/NATIVE_MAIN.md` 的验证段和 `docs/AIC_REPLICATION.md` 的主实验段明列 360/360。严格按表内明列要求，可在 Table S2 H 注释补写。 |
| 目录题材 | 人物 12 幅／58 个拦截，动物 3 幅／6 个，风景、林地或植物 4 幅／15 个 | Table S2 H 注释按同一整幅作品属性和六条件拦截定义列出全部六个值。 |
| 重放，条件与作品 | 原「79 个待重放」及「79/79 成功」共三次写 79；原前后两次提 19 幅，现一次；每幅至少 1、最多 6 条，Trinity 六条 | Table 5「Cleveland conditional replay」79/79 及表注「19 affected Cleveland works」「between 1 and 6 conditions per work」「all 6 … The Trinity」；Table S2 H 注释「19 works, 79 conditions」。重放仍以单次、各作品内均值后作品等权定义。 |
| 重放，仅被拦截队列 | PowerPaint MAE 0.0714；相对 LaMa 的 LPIPS +0.1263 [0.0714, 0.1898] | Table 5「Cleveland conditional replay」及 Table S2 H「PowerPaint v1, safety-off replay」。0.0714 作为绝对 MAE 与 LPIPS 区间下限各出现一次，已分别核对。 |
| 重放，安全开启完整队列 | PowerPaint MAE 0.0581；相对 LaMa 的 MAE +0.0266 的区间 [0.0203, 0.0337]；41 幅、每幅六条件、共 246 条 | Table 5「Cleveland (safety checker on)」；Table S2 H 安全开启行及注释，Table 1 表注亦明确 41 幅／246 条。+0.0266 保留在重放段，41 在开头仍明确。 |
| 重放，混合队列 | 281 个原通过与 79 个重放合并；PowerPaint MAE 0.0604、LaMa MAE 0.0325、LPIPS 差 +0.1032 [0.0820, 0.1257] | Table S2 H 混合行的绝对均值、LPIPS 列与注释；Table 5「Cleveland combined mixed cohort」复核 60/60 幅、360/360 条及 0.0604。 |
| 重放，混合队列的对照模型 | MAT 0.0347、SDXL 主配置 0.3015 | Table S2 E 同 60 幅／360 条的「SDXL model card + ring vs. MAT」参考均值 0.0347、「… vs. SDXL main」参考均值 0.3015；后者亦为 G 组 60 幅主 SDXL 扩张行的比较均值。冻结 `docs/NATIVE_REVIEW.md` 混合队列段明确四模型同条件的完整排序。 |

保留值逐项通过复核

- Cleveland 78.1% 与 41 幅完整作品、Chicago 97.2% 与 54 幅完整作品，匹配 Table 5 两馆安全开启总计。Cleveland 21.9% 由 79÷360 得到，19 幅由 Table 5 表注与 Table S2 H 核对。两次同种子尝试保留，固定运行定义见 Methods Protocol Control 3 与 `docs/NATIVE_REVIEW.md` 核查段。Cleveland 各组可评分率支持两种油画拦截较多。Chicago 四组 95.6% 至 100.0% 支持高可评分率。
- 按 19 幅等权的重放 MAE 差 +0.0369 [0.0190, 0.0583]，安全开启完整作品 +0.0266，60 幅混合队列 +0.0279 [0.0211, 0.0357]，与 Table 5、Table S2 H 同模型、同精度、同参照。H 的 LPIPS、DISTS、两种 CIEDE2000 的重放点估计均高于安全开启完整样本，比较的是不同分母的描述性差距。
- 待修措辞。重放与安全开启完整样本分别是经历过拦截的 19 幅（仅原拦截条件）与 41 幅六条件齐全作品。将 “rose to … compared with …” 改为分句陈述这两个观测值。混合队列可表述为 “The combined gap was slightly larger than the complete safety-on gap, and the model ordering held.” 避免把不同队列的差异归因为开关本身。Methods 中 “to rule out transient runtime failures” 可沿用原来强度较弱的 “to check for transient runtime failures”。

### §4.5 破损和画材分层

逐段对照正文第 228、238、242 行。按同一统计口径，共删 32 次阿拉伯数字出现，保留全部原有核心对比。第一段的范围端点与峰值在原稿重复出现，分别核对。

| 原段落 | 删减的数字与口径 | 可读出处与核验 |
| --- | --- | --- |
| 破损分层，5% 广片缺失峰值 | Cleveland LaMa 0.0345、MAT 0.0390、PowerPaint 0.0697；Chicago 同顺序 0.0477、0.0558、0.0956 | Table 6 两馆「Contiguous loss 5%」三列，对应各馆中该模型的最大均值。两个 5% 与 1% 在原先的条件描述和定性比较中均保留。 |
| 破损分层，SDXL | 主设置 strength 1.0；Cleveland MAE 范围 0.2874–0.3359，Chicago 0.2670–0.3003；1% 裂缝峰值又重复 0.3359、0.3003 | Methods §3.3 明确定义 main setup，且 Table S2 D–F 注释明列 1.0。Table 6 SDXL 列的 Cleveland 最小／最大为「Contiguous loss 1%」「Crack 1%」，Chicago 为「Crack 5%」「Crack 1%」。两个峰值均为对应「Crack 1%」行。 |
| 画材分层，共同样本 | Cleveland 依次 8、8、12、13 幅；Chicago 依次 13、12、15、14 幅 | Table 7 表注及 Table 5 两馆逐画材的「Complete 6-condition works」，顺序为布面油画、木质基底油画、纸本水彩、纸本水墨。MAT/SDXL 每组 15 幅配对与四模型共同样本的分母不同。 |
| 画材分层，配对范围 | MAT +0.0013 至 +0.0045，PowerPaint +0.0125 至 +0.0394，SDXL +0.1990 至 +0.3447 | Table 7 MAT 最低 Cleveland 布面油画、最高 Chicago 纸本水墨；PowerPaint 最低 Cleveland 纸本水彩、最高 Cleveland 布面油画；SDXL 最低 Cleveland 纸本水墨、最高 Chicago 木质基底油画。各项按本列比较，绝对 MAE 不混用。 |
| 跨馆组间差，SDXL 行 | Chicago 木质基底 +0.3447 vs 布面 +0.2286。+0.3447 与上一段范围上限重复 | Table 7 Chicago 两个油画行的 SDXL–LaMa 列。 |
| 跨馆组间差，PowerPaint 行 | Cleveland 水彩 +0.0125（与上一段范围下限重复），Chicago 水墨 +0.0210、布面 +0.0215 | Table 7 Cleveland 纸本水彩、Chicago 纸本水墨和布面油画行的 PowerPaint–LaMa 列。Chicago 水墨最小，布面是次小。 |

保留值逐项通过复核

- 12 个破损×馆别是 Table 6 的 12 行，形态与 1%／5% 条件一致。两馆各形态的 LaMa、MAT、PowerPaint 在 5% 的均值都高于 1%，且最大值为 5% 广片缺失。SDXL 行最大均值分别在两馆的 1% 裂缝。8 个画材×馆别是 Table 7 的八行。
- 0.01 是预设 MAE 实用阈值，见 Methods §3.4。MAT 最高 95% 区间上限 0.0071 来自 Table 7 Chicago 纸本水墨，保留值精度一致。PowerPaint 和 SDXL 的各组区间下限均为正，见 Table 7 同列。
- 水彩减布面油画的跨画材 SDXL–LaMa 差距对比在 Table S2 I，Cleveland −0.1303 [−0.2562, −0.0039]，Chicago −0.0228 [−0.1303, 0.0877]。区间与符号完全一致，使用 15+15 幅独立组内 bootstrap，不能把各馆差距误解为该馆某画材的绝对 MAE。
- 待修措辞。Chicago 的最小差距是墨画 +0.0210，布面油画 +0.0215 是次小。采用 “In Chicago, the two smallest gaps were on ink on paper and oil on canvas” 可去歧义。Chicago 画材对比的区间跨零，建议保留原稿的明确说明，以支持原结论所含的不确定性。

与 §4.5 关联的 §5.1 删减补核。原文的最大画材层级 MAT–LaMa 点估计 0.0045 MAE 在 Table 7 Chicago 水墨。另一个最大值 0.0123 LPIPS 来自 `peerj-data-cma-main.zip` 中的 `native-main-20261120/diagnostics/native-main-summary.json`，路径 `primary.pairs.lama__mat.by_stratum.oil_wood.metrics.local_lpips.difference_from_reference.mat.mean`，未舍入 0.012323857426720984，逐项对照八组冻结汇总，确认是最大点估计。Table 2 的 LPIPS 只汇总总体，Table 7 的画材列只报 MAE。当前可读表无同口径 0.0123，宜恢复原文的两种指标点估计，或补明确的可读表注。0.0123 对应区间 [0.0059, 0.0209]，只能作为点估计陈述。
