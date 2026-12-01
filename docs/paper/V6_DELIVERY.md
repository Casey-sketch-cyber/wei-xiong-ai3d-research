# v6 全文重写交付说明（`SKILL.md` §11 交付件与 §9 对抗自审）

> 对应稿件：`docs/paper/peerj-cs/manuscript-v6.tex`（分支 `gemini/rewrite-v6`）。基线 `docs/paper/peerj-cs/manuscript.tex` 原样保留，待 Claude 审查并通过后由 Codex 核对数字/引文并替换重编。

---

## 1. 各节中文提纲与段落角色标注（`SKILL.md` §11.1–§11.2）

### Abstract（四段加粗 PeerJ 须知结构）
- **Background** [opening / gap]：说明现成 AI 补全工具越来越多地被提议用于数字化画作小面积破损可视化，但评测结果依赖罕见报告的测试选择，实践者不确定选型是否随画材或隐藏管线细节而变。
- **Methods** [method]：在克利夫兰与芝加哥两馆 120 幅四画材画作上，不经额外缩放提取裁片并施加 1%/5% 六种合成破损，对比两款非扩散模型（LaMa、MAT）与两款扩散模型（PowerPaint v1、SDXL Inpainting），用 0–1 标度平均像素色差评分，并测试掩码缩放、部分去噪下洞内填色和安全过滤计数三项选择。
- **Results** [evidence]：两馆四画材六破损点估计排序完全一致（非扩散模型紧咬并胜出）；三项测试选择剧烈拉动误差与样本覆盖（59.5%、近 45%、部分去噪下 0.0725、21.9% vs. 2.8%），且修正三项后两款扩散模型仍落后于 LaMa 与 MAT。
- **Conclusions** [conclusion]：针对所测馆藏的小面积合成破损，非扩散模型跨画材稳健可靠；未来评测必须报告掩码对齐、洞内填色与被拦截输出。

### Section 1. Introduction（4 段 + 4 条贡献）
- **P1** [opening]：画作数字化补全强调局部忠实还原而非自由发挥（引 ICOM-CC、AIC 与 Kachkine 2025），因真实破损缺原图答案，自动评测依赖遮蔽完好馆藏画作并与原画对比。
- **P2** [challenge]：指出所测扩散管线中三项常被忽视的工程选择（8 倍粗缩放漏掉细破损、0.99 部分去噪读入洞内占位色、内置安全过滤器静默拦截）如何改变分数与样本（Fig. 1）。
- **P3** [challenge]：指出已有基准混评画材或仅按题材分组，实践者仍不知选型是否随物理画材改变，也不知扩散模型落后是否仅因默认测试设置所致。
- **P4** [method / advantage]：介绍推理前冻结的两馆 120 幅四画材评测流程（Fig. 2），首次明确界定 *non-diffusion models*（单次前向直接作用于像素网格）与 *diffusion models*（压缩网格迭代生成），通过单变量对照拆开工程影响与模型能力。
- **P5** [contributions]：四条可核验贡献，每条至多一个数量事实（`59.5%`、`0.0725`、`21.9% vs. 2.8%`、`0.01` 实用阈值），点估计排序一致且组间差值随馆藏变化。

### Section 2. Related Work（3 小节 × 2 段）
- **2.1 P1** [background]：经典边界传播/块匹配到深度学习全局先验，落到 LaMa 与 MAT 等单次前向非扩散基线。
- **2.1 P2** [background / gap]：扩散补全路线（SDXL、PowerPaint v1、BrushNet、FLUX.1 Fill），锁定本文所测两管线的三项操作/部署差异。
- **2.2 P1** [background]：文化遗产计算修复（根特祭坛画、敦煌壁画、深层图像先验、ARTeFACT、真实形状移植），区分文保还原与创意编辑。
- **2.2 P2** [challenge / advantage]：逐一对照四项最接近基准（Cipolina-Kun、Imagest、MDTD-ArtIR、非同行评审档案 Controlled-300），明确本文在画材分层、不缩成 256 缩略图、双馆复现与三项选择定量上的增量。
- **2.3 P1** [background]：感知—失真权衡及像素误差、CIEDE2000、LPIPS、DISTS 与局部失真诊断指标。
- **2.3 P2** [motivation]：ICOM-CC 与 AIC 伦理准则映射到数字评测的三条操作规范（洞外原像素零改动、冻结输入输出、如实报告拒答）。

### Section 3. Materials and Methods（4 小节）
- **3.1 P1–P2** [overview / roadmap]：模块化预指定流程（Fig. 2），推理前版本控制冻结与代码校验记录，以及正文与 Supplemental Article S1（Notes S1–S3, Tables S1–S2, Figure S1）的分工。
- **3.2 P1–P3** [method / advantage]：两馆各 60 幅四画材均衡队列、克利夫兰 CC0 与芝加哥 1686-px IIIF 确定性抽样及保留两件冻结边界个案、不经额外缩放提取 512×512 裁片与跨馆跨画材完全匹配的六种合成掩码。
- **3.3 P1–P5** [method / advantage]：四模型与 *baseline test* 定义；Control 1（掩码对齐、*original-mask test*、*native-scale pilot*、*center-masked pilot*）；Control 2（部分去噪下洞内占位色、*model-card settings*、*ring-fill settings*、1024/空提示词敏感性与 12 例目视核查）；Control 3（安全过滤双跑核验与 79 例 *safety replay*）；集中交代固定实现参数并指向 Note S2/S3。
- **3.4 P1–P3** [method]：白话定义主指标（0–1 像素误差，图表标 `MAE`）及四项次要指标（像素/均值 `ΔE₀₀`、`LPIPS`、`DISTS`）与亮度偏移；作品级等权分母、10,000 次自助抽样区间与事前设定的 0.01 / 0.02 实用等效边界。

### Section 4. Results（5 小节）
- **4.1 P1–P3** [evidence + robustness]：两馆 *baseline test* 排序一致（`LaMa ≈ MAT < PowerPaint v1 < SDXL`；SDXL 为 LaMa 的 7 至近 10 倍，Table 1 & Fig. 3）；作品级配对证实 LaMa/MAT 落于 0.01 边界内而扩散模型大幅落后（Table 2）；稳健性核查（原掩码、两件排除，Table S2 Panels A–B & Fig. S1）并引出 §4.2。
- **4.2 P1–P4** [evidence + robustness]：8 倍粗缩放漏掉 59.54%（1% 裂缝）与 52.93%（1% 剥落）像素（Table 3 & Fig. 4）；网格对齐使 PowerPaint 降错 44.7% 但可用率从 83.3% 降至 78.1%（Table S2 Panel G）；SDXL 总体持平系细破损改善与大缺块恶化抵消，40 幅交集排序不变；先导佐证（Table S1 & Table S2 Panel C）并引出 §4.3。
- **4.3 P1–P4** [evidence + robustness + visual audit]：*model-card settings*（`strength = 0.99`）下仅换洞内填色即在两组先导引发实用边界 5–7 倍的误差摆动（`−0.0532`、`−0.0725`，5% 缺块 `−0.1137`）并反转亮度（Table 4 & Table S2 Panel D）；全量 60 幅 *ring-fill settings* 降错近三分之二（`−0.1901`）但仍超 LaMa 三倍以上（`+0.0789`，Table S2 Panel E）；1024 与空提示词稳健性检查揭示分辨率与黑填色把像素与纹理指标拉向相反方向（Table S2 Panel F）；12 例目视核查与两例逐像素复现，引出 §4.4。
- **4.4 P1–P3** [evidence + robustness]：PowerPaint 可用率克利夫兰 78.1% vs. 芝加哥 97.2%（Table 5 & Fig. 6）；19 幅画整图目录主题无法定位局部裁片触发原因；79 例 *safety replay* 全部恢复，重放组差值 `+0.0369` 与安全开启组 `+0.0266` 区间重叠且分母不同，表明被拦截样本并非更容易，合并 60 幅排序不变（Table 5 & Table S2 Panel H），引出 §4.5。
- **4.5 P1–P3** [evidence]：12 个破损形态×馆藏组合点估计排序完全一致（Table 6 & Fig. 5）；8 个画材×馆藏分层点估计排序一致且 MAT 全落 0.01 内、PowerPaint 与 SDXL 全为正（注明克利夫兰水彩 PowerPaint 下界 0.0086 触及 0.01，Table 7）；但画材间差距幅度不跨馆复现（克利夫兰 `−0.1303` 到芝加哥 `−0.0228`，Table S2 Panel I）。

### Section 5. Discussion（3 小节）
- **5.1 P1–P2** [practical takeaway]：对 1%–5% 局部破损，选型不依赖画材，非扩散基线稳定可靠；结合实测证据回答题目中的 “Why”（三项管线行为解释部分差距，但全部修正后仍存显著基线差距，不另造未检验机制）。
- **5.2 P1–P3** [methodological standard]：以 0.0471–0.1901（约 5–19 倍实用边界）摆动为据，提出三项必备基准报告项及前置版本冻结与跨馆复现建议。
- **5.3** [limitations]：5 条带粗体短标题的范围边界与后续工作（合成掩码与单种子 512、物理尺度未标定、画材与题材/年代共变、先导重叠与边界个案、自动指标非文保正当性）。

### Section 6. Conclusions（1 段 7 句短句）
- **P1** [conclusion]：精炼收束两馆 120 幅评测的核心排序、三项测试选择的双重作用（部分解释差距、大幅拉动误差，但修正后差距仍在），以及博物馆选型与未来评测报告建议。

---

## 2. 主张—证据表（`SKILL.md` §11.3 Claim–Evidence Map）

| Claim | Evidence | Status |
| --- | --- | --- |
| Under the baseline test, point-estimate rankings held as `LaMa ≈ MAT < PowerPaint v1 < SDXL` in both Cleveland and Chicago, with SDXL reaching 7–9.8× LaMa's pixel error and >26 mean-Lab `ΔE₀₀`. | Table 1, Table 2, Fig. 3 (`docs/NATIVE_MAIN.md`, `docs/AIC_REPLICATION.md`) | supported |
| LaMa and MAT are practically interchangeable inside the pre-specified 0.01 pixel-error and 0.02 perceptual-distance margins in both museums (+0.0022 [0.0015, 0.0030] in Cleveland; +0.0032 [0.0023, 0.0041] in Chicago). | Table 2 (`docs/NATIVE_MAIN.md`, `docs/AIC_REPLICATION.md`) | supported |
| Pixel-model original-mask runs and edge-case exclusions (*The Trinity*, `aic-114337`) preserve the pairwise ordering. | Table S2 (Panels A–B), Fig. S1 (`docs/NATIVE_REVIEW.md`, `docs/AIC_REPLICATION.md`) | supported |
| Default 8× nearest-neighbor downsampling drops 59.54% of 1% crack pixels and 52.93% of 1% flake pixels across 60 Cleveland works; aligning to 8×8 blocks cuts PowerPaint pixel error by 44.7% (−0.0471 [−0.0589, −0.0360]) on 40 complete works while lowering output availability from 83.3% (300/360) to 78.1% (281/360). | Table 3, Fig. 4, Table S2 (Panel G), Fig. S1 (`docs/NATIVE_APERTURE.md`) | supported |
| Grid alignment leaves Cleveland SDXL overall pixel error nearly flat (+0.0008 [−0.0081, 0.0101]) due to opposite shape-level shifts, and preserves the four-model ordering on the 40-work intersection; both earlier pilots corroborate this geometry-dependent pattern. | Table 3, Table S1, Table S2 (Panels C, G), Fig. S1 (`docs/NATIVE_APERTURE.md`, `docs/LATENT_ALIGNMENT.md`) | supported |
| Under SDXL's model-card partial-denoising settings (`strength = 0.99`), switching black hole fill to an 8-pixel surrounding ring mean shifts pixel error by −0.0532 [−0.1029, −0.0123] (native pilot; −0.1137 on 5% patches) and −0.0725 [−0.0998, −0.0475] (center pilot, ~18 gray levels) and reverses darkening. | Table 4, Table S2 (Panel D), Fig. S1 (`docs/SDXL_PREFILL.md`, `docs/OFFICIAL_INFERENCE.md`) | supported |
| Scaling ring-fill settings to all 60 Cleveland works cuts SDXL error by nearly two thirds (−0.1901 [−0.2354, −0.1460]) yet leaves SDXL over three times LaMa's error (+0.0789 [0.0714, 0.0870]) with every medium above the 0.01 margin; 1024-pixel and empty-prompt checks likewise stay >15× margin above LaMa. | Table S2 (Panels E–F), Fig. S1 (`docs/NATIVE_REVIEW.md`, `docs/OFFICIAL_INFERENCE.md`) | supported |
| PowerPaint's safety filter blocks 21.9% of Cleveland tests (78.1% available) versus 2.8% in Chicago (97.2% available); replaying all 79 blocked Cleveland cases recovers every output, shows withheld cases were not easier (+0.0369 [0.0190, 0.0583] vs. +0.0266 [0.0203, 0.0337] on 41 safety-on works), and preserves the ordering on the combined 60-work cohort (+0.0279 [0.0211, 0.0357]). | Table 5, Fig. 6, Table S2 (Panel H), Fig. S1 (`docs/NATIVE_REVIEW.md`, `docs/AIC_REPLICATION.md`) | supported |
| Point-estimate rankings hold across all 12 damage-by-museum cells and all 8 medium-by-museum groups (with Cleveland watercolor PowerPaint lower bound at 0.0086 touching the 0.01 margin), while between-medium gap sizes do not replicate across collections (−0.1303 [−0.2562, −0.0039] in Cleveland vs. −0.0228 [−0.1303, 0.0877] in Chicago). | Table 6, Table 7, Fig. 5, Table S2 (Panel I) (`docs/NATIVE_MAIN.md`, `docs/AIC_REPLICATION.md`) | supported |

---

## 3. 可读性预算核查（`docs/paper/tools/readability_tex.py` 实测）

```text
Section                                       words meanSL maxSL  >35w num/100 lab/100
Abstract                                        351   15.5    27    0%     2.3     0.0
Introduction                                    730   19.6    32    0%     1.8     0.0
  Image inpainting from pixels to diffusion     212   18.7    27    0%     1.4     0.0
  Painting restoration datasets and multi-mo    230   25.0    34    0%     3.5     0.0
  Automatic image quality metrics and conser    197   18.5    28    0%     1.0     1.0
  Study design and pre-specified workflow       179   23.5    31    0%     1.1     0.0
  Museum collections, sampling, and syntheti    318   22.3    30    0%     4.7     0.6
  Tested models and three controlled compari    626   20.4    35    0%     5.6     0.5
  Evaluation metrics and statistical analysi    268   19.6    32    0%     7.5     1.1
  Non-diffusion models beat diffusion models    313   24.1    34    0%     5.1     0.0
  Coarse mask scaling drops over half of thi    424   23.7    33    0%     7.3     0.0
  Hole-fill color strongly shifts SDXL error    420   20.4    34    0%     7.1     0.0
  Safety-filter refusals vary across museums    314   20.5    30    0%     6.4     0.0
  Rankings hold across damage shapes and med    287   23.1    34    0%     5.9     0.0
  Practical guidance for museum and heritage    210   20.5    27    0%     2.9     0.0
  Three reporting rules for painting-inpaint    250   18.3    34    0%     2.4     0.0
  Scope boundaries and future work              279   16.8    35    0%     4.3     0.0
Conclusions                                     125   18.4    32    0%     0.8     0.0
ALL                                            5733   20.5    48    1%     4.3     0.2
```

- 全部 18 个节/小节单节超 35 词句子占比均为 **0%**、平均句长均 **≤ 25.0**（全文均值 **20.5 词**，原稿为 29.1 词；结论由 44.7 词降至 **18.4 词**）；
- Results 与 Discussion 全部小节内部术语密度均为 **0.0 / 100 词**（目标 ≤ 2；原稿 §4.3 高达 7.1，结论 5.5）；
- Results 全部小节数字密度为 **5.1–7.3 / 100 词**（目标 ≤ 12），括号置信区间合计 **17 个**且每句最多 **1 个**。

---

## 4. 对抗自审清单（`SKILL.md` §9 Adversarial Self-Review）

### 1. Contribution
- **What new knowledge do readers gain?** — **pass.** 读者获得两层实证认识：面对 1%–5% 小面积合成破损，非扩散模型（LaMa/MAT）跨两馆四画材六破损稳定胜过所测扩散模型；三项常被忽视的测试选择（掩码缩放、部分去噪下洞内填色、安全拦截计数）会让同一模型误差摆动 5–19 倍实用边界并改变样本构成，且修正后差距仍在。
- **Is the failure we address meaningful and not trivial?** — **pass.** 误差摆动达 0.0471–0.1901（实用边界 0.01 的 5–19 倍），安全拦截在克利夫兰油画达近 39%，足以让缺乏报告标准的评测得出完全失真的分数对比。
- **Is the idea non-obvious, or is the gain predictable?** — **pass.** 掩码对齐使 PowerPaint 降错 44.7% 却同步拉低可用率（83.3% → 78.1%），对 SDXL 则正负抵消；1024 分辨率叠用黑填色反而恶化像素误差却改善纹理距离；单馆显著的水彩—油画差距在芝加哥消失——均非直觉可提前猜出。
- **Which novelty type do we claim?** — **pass.** 明确界定为实证评测发现与基准报告规范（finding / evaluation methodology），不宣称 "first" / "novel" / "unprecedented"，并如实引用 TD-Paint 与 Diffusers #8450 的先例。

### 2. Clarity
- **Is the work reproducible from the text?** — **pass.** 正文交代队列规则、四个固定模型、三项对照、指标与统计方法，完整版本哈希、代码仓库与 Zenodo v1.0.1 DOI、八个机器可读补件与 Supplemental Article S1 全部锚定。
- **Does every module have a motivation?** — **pass.** §3 各小节与三项 Control 均按“动机 → 设计 → 优势”展开，且 §4.1–§4.5 由问题排查链串联。
- **Are terms and notation consistent?** — **pass.** 全文统一使用 `non-diffusion models` 并在首次出现时白话解释；所有白话指标名在 §3 与图/表标签（`MAE`, `LPIPS`, `DISTS`, `ΔE₀₀`, `CMA`, `AIC`, `Hole prefill`）做一次性显式映射。
- **Does each paragraph carry one message?** — **pass.** 每段围绕单一论点展开，长句均已拆解。
- **Can a reader follow each Results paragraph without stopping at every number? Are four or more limitations broken into labelled items?** — **pass.** Results 数字密度 5.1–7.3/100 词，每句至多 1 个置信区间，§5.3 五条局限拆为带粗体短标题的编号条目。
- **Does every paragraph end on its takeaway, and does the first-and-last-sentence read give the whole argument? Does the prose meet the readability budget? Do prose names match figure labels?** — **pass.** 全文段落遵循 `context → content → conclusion`（末句落结论而非裸表号），`readability_tex.py` 全部指标显著优于预算，且图 1–6 / 表 1–7 标签与正文映射一致。

### 3. Strength of results
- **Is the gain or finding meaningful, not marginal?** — **pass.** 非扩散与扩散模型差距及三项协议效应均远超 0.01 实用边界（5–27 倍）。
- **Is it consistent across datasets and settings?** — **pass.** 两座独立博物馆（克利夫兰与芝加哥）、四种画材、六种破损及多组敏感性与先导实验点估计排序完全一致，并诚实报告画材组间差值未跨馆复现。
- **Are failures reported?** — **pass.** 详实报告 PowerPaint 安全拦截、SDXL 12 例目视伪影、1024+黑填色反效果、克利夫兰全黑裁片 *The Trinity* 与芝加哥贴卡水彩 `aic-114337`。

### 4. Completeness
- **Are the key comparisons, baselines and metrics present?** — **pass.** 含两款非扩散基线、两款扩散模型及五项无人工打分自动全参考指标。
- **Are the sensitivity analyses there?** — **pass.** 涵盖像素模型原掩码、两件边界排除、60 幅全量原掩码对照、三色填色、60 幅环带填色、1024 分辨率、空提示词、79 例无过滤重放与两组先导（全部汇总于 Tables 1–7, S1, S2 与 Figure S1）。
- **Is the data challenging and representative enough?** — **pass.** 覆盖两馆 120 幅公开藏品、四种差异明显的物理画材与基底、三种破损形态×两档面积，且在 §5.3 诚实限定合成掩码与 512 像素单种子边界。

### 5. Soundness
- **Is the setting realistic?** — **pass.** 使用馆方公开发布图不经额外缩放提取裁片，严格在洞内合成并保留洞外原像素零改动，符合数字文保文档化与可逆原则。
- **Are any assumptions unreasonable?** — **pass.** 所有范围假设（程序掩码、单种子、自动指标不等同历史真实性、画材共变非纯材质因果）均在 §5.3 明确声明；标题中的 “Why” 在正文严格按实测证据回答，不另造未检验机制。
- **Is it robust without per-case tuning?** — **pass.** 固定模型权重、固定单一提示词与固定种子，无逐画调参。
- **Do the benefits outweigh the new limitations?** — **pass.** 统一 8×8 网格对齐与显式分母记录的额外开销极低，却能避免 5–19 倍实用阈值的评测偏差与隐藏样本流失，并诚实指出对齐会扩大细破损输入面积并略降 PowerPaint 可用率。
