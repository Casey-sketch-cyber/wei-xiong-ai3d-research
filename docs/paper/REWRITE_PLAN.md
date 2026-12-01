# 全文重写故事方案（v6，投 *PeerJ Computer Science*）

> Gemini 起草，2026-12-01。依据 `docs/paper/REWRITE_V6.md` 与 `paperwrite` 仓库最新 `skills/research-paper-story-writing/SKILL.md`（提交 `f83e8af`）。本步仅定故事方案与题目候选，暂不修改 `manuscript.tex`，待 Claude 审查及作者选定题目后再启动 `gemini/rewrite-v6` 撰写 `docs/paper/peerj-cs/manuscript-v6.tex`。

---

## 0. 同刊参考论文与 PeerJ CS 须知核对

### 0.1 PeerJ Computer Science 作者须知复核（2026-12-01）
- **摘要格式**：上限 500 词（3,000 字符）；须知明确要求采用**加粗分段小标题**（run-in style，加粗后接句点、每段另起一行），即 `Background.`、`Methods.`、`Results.`、`Conclusions.`；不得含参考文献或脚注；非常见缩写首次出现须写全称。
- **因此 v6 决定**：继续保留 PeerJ 须知要求的四段加粗小标题，同时按 `SKILL.md` §4 的 *Plain-language abstract* 写法将全文控制到约 230–250 词、零内部标签、不超过 6 个核心数字。

### 0.2 同刊参考论文借鉴（*PeerJ Computer Science*）
在研读任务书指定的 3 篇同刊论文（`cs-1953`、`cs-2415`、`cs-636`）基础上，另检索并对照了 3 篇同刊计算机视觉/图像补全/画作分析论文：
- **Quishpe-Usca et al. (2024), `peerj-cs.1953`**（*The effect of hair removal and filtering on melanoma detection...*）：题目直白说明“预处理选择对任务效果的影响”，不堆术语；注意规避其“摘要比正文说得更满”的毛病。
- **Isik (2024), `peerj-cs.2415`**（*Comprehensive empirical evaluation of feature extractors in computer vision*）与 **Dida & Yi (2021), `peerj-cs.636`**（*Empirical evaluation of methods for de novo genome assembly*）：标准评测论文采用 `Introduction → Related Work → Methods → Results → Discussion → Conclusions`，以读者关心的问题（“哪种方法在哪类数据上更可靠”）而非工具内部术语作为主线；评测类审稿人重点追问样本代表性、基线公平性、敏感性分析与适用范围边界。
- **同刊近邻视觉/画作/扩散补全论文**：Sub-r-pa et al. (2026, `peerj-cs.3778`, *YOLO-augment strategy with diffusion-based inpainting for enhanced traffic sign detection*)、Du & Cai (2024, `peerj-cs.2303`, *Design of Chinese painting style classification model based on multi-layer aggregation CNN*)、Xiang et al. (2024, `peerj-cs.2336`, *Adaptive classification of artistic images using multi-scale convolutional neural networks*)。这些论文共同特点是题目直接点出“具体图像对象 + 任务 + 模型类别”，面向广义计算机科学审稿人而非单一小圈子。

### 0.3 现稿基线可读性诊断（`readability_tex.py` 实测）
现稿（PR #65 后 `manuscript.tex`）数字密度已达标（Results 为 5.1–9.0 / 100 词），但句长与内部术语超标严重：全文平均句长 **29.1 词**（目标 ≤ 25）、超 35 词句子占比 **28%**（目标 ≤ 15%）、最长句 **90 词**（目标 ≤ 50）、内部术语 **2.9 / 100 词**（§4.3 高达 **7.1**，Conclusions 达 **5.5** 且平均句长 **44.7 词**）。v6 的重写将彻底从“围绕三项协议转”切换为“从博物馆与研究者真正关心的问题讲起”，并严格压进 `SKILL.md` §8 的五项预算。

---

## 1. 一句话中心信息（One-Sentence Central Message）

- **English:** Across 120 digitized paintings from two museums, pixel-level AI inpainting models reconstruct small synthetic paint losses far more accurately than newer diffusion models regardless of painting medium, while three routine testing choices—mask scaling, hole-fill color, and safety-filter counting—can swing measured error sharply without changing which model wins.
- **中文：** 在两座博物馆的 120 幅数字化名画上，面对 1%–5% 的小面积合成破损，像素级 AI 图像补全模型在四种画材上的还原准确度均远高于较新的扩散模型；与此同时，测试流程中的三项常规工程选择（掩码缩放、洞内填充色、被拦截输出的计数方式）会大幅拉动测得误差，但并不会改变四种模型的胜负排序。

---

## 2. 关键内容表（`SKILL.md` §2 Key Content Map）

| Key content | 内容（面向非本领域读者的清晰表述） | 对应位置 | 支撑证据 |
| --- | --- | --- | --- |
| **Task / question** | 博物馆数字化与文保规划人员能否直接用现成的 AI 图像补全模型，准确可视化画作上的小面积破损（1%–5% 的细裂缝、剥落和缺块）？选型是否随画材和基底（布面油画、木板油画、纸本水彩、纸本水墨）改变？为什么不同评测的分数会大相径庭？ | Intro Part 1 | 全文研究设计（Fig. 1, Fig. 2） |
| **Target quantity** | 缺失区域内补全结果与原画的像素级颜色误差（主指标，0–1 标度平均绝对误差，实用等效边界 0.01，约 2.55 灰阶），辅以感知相似度、纹理/结构相似度、感知色差及可评分输出比例。 | Intro Part 1 | Table 1, Table 2, Table 5 |
| **Surface failure** | 已有画作补全评测要么混评不同画材、要么仅按题材（人像/风景）分组，且普遍忽略现代扩散补全管线里的低层工程实现；结果是实践者无从判断哪种模型适合哪类画作，研究者也无法判断分数差异到底来自模型能力还是测试细节。 | Intro Part 2 | §2.2 文献对照；Fig. 1(a)–(c) |
| **Root cause** | 三个被忽视的测试与部署机制直接扭曲了测得误差和参与评分的样本：① 扩散模型将二值破损掩码粗缩 8 倍时，会丢掉过半 1% 细裂缝/小剥落像素；② 去噪强度小于 1 时，编码器会读入擦除洞内填入的占位色，黑色占位会把生成结果拉暗；③ 内置安全过滤器会按画作内容静默拦截输出，只评返回图像会暗中改变样本分母。 | Intro Part 2 | Fig. 1(a)–(c), Fig. 4, Fig. 6, Table 3, Table 4, Table 5, Note S3 |
| **Our solution** | 建立一套推理前提交版本控制并冻结的跨馆评测流程：在克利夫兰艺术博物馆（60 幅）与芝加哥艺术博物馆（60 幅）各按四种画材均衡抽样，不经额外缩放提取 512×512 裁片并施加 6 种共享合成破损，在统一对齐输入窗口上评测 4 个固定模型（LaMa、MAT、PowerPaint v1、SDXL Inpainting），并逐一单变量剥离掩码对齐、洞内填色与安全拦截的影响。 | Intro Part 3 | Fig. 2, Table 1, Table 2, Note S1, Note S2 |
| **Why it works** | 两馆独立复现避免单馆偶然性；每组内共享完全相同的 6 组掩码消除几何偏差；统一对齐输入并仅在原破损洞内合成计分，既保证扩散模型看到每个破损像素又保留洞外原像素零改动；单变量三色实验与 79 例无过滤重放把工程误差与模型本身能力彻底拆开。 | Intro Part 3 | Fig. 2, Table 3, Table 4, Table 5, Table S1, Table S2, Fig. S1 |
| **Extra contributions** | ① 提供跨两馆、四画材、六破损的可操作选型规律（小面积破损下选型不依赖画材，像素级基线稳定且无拒答）；② 发现画材间误差差距的幅度随馆藏漂移（单馆显著对比在另一馆消失）；③ 给出面向画作补全评测的三项必备报告清单及可复现 MIT 代码与 Zenodo 归档。 | Intro Part 4 | Table 6, Table 7, Fig. 5, Table S2 (Panel I), Fig. S1, Zenodo v1.0.1 |
| **New understanding (新认知)** | 读者读完后获得两层清晰认识：① 面对 1%–5% 小面积合成破损，较老的像素级模型（LaMa 与 MAT 几乎等效）在所有测试画材和破损形态下都大幅优于两款测试扩散模型，选模型不必按画材切换；② 掩码缩放、洞内填色和安全拦截会让同一模型的误差摆动实用阈值的 5–19 倍并改写样本构成，但并未翻转模型胜负——今后评测必须报告这三项才能公平对比。 | Abstract, Intro, Discussion, Conclusions | Table 1–7, Fig. 1, Fig. 3–6, Table S1–S2, Fig. S1 |
| **Evidence** | 主排序两馆复现（Table 1, Table 2, Fig. 3）；掩码漏覆盖 59.54%/52.93% 与对齐使 PowerPaint 降错 44.7%、可用率从 83.3% 降至 78.1%（Table 3, Fig. 4, Table S1, Table S2 Panels A/C/G, Fig. S1）；三色填色使 SDXL 降错 0.0532–0.0725、亮度反转，全量环带填色降错近三分之二但仍超 LaMa 三倍以上（Table 4, Table S2 Panels D–F, Fig. S1）；安全拦截克利夫兰 21.9% vs 芝加哥 2.8% 与 79 例重放误差更高（Table 5, Fig. 6, Table S2 Panel H, Fig. S1）；六破损×四画材排序不变但组间差值不跨馆复现（Table 6, Table 7, Fig. 5, Table S2 Panel I）。 | Results (§4.1–§4.5) | 上述全部表图与补件 |

---

## 3. 关键词（先于题目确定，6 个）

`image inpainting; digital painting restoration; museum paintings; diffusion models; benchmark evaluation; image quality metrics`

> 说明：保留 6 个检索友好、跨计算机视觉与数字文化遗产领域的通用关键词，去掉原稿中的圈内词 `evaluation protocols`、`full-reference metrics` 和 `latent diffusion`，更贴合 *PeerJ Computer Science* 审稿人匹配池。

---

## 4. 新题目候选（5 个，请作者从中挑选或微调）

全部候选严格避开 `protocol`、`fidelity`、`prefill`、`under-coverage`、`latent` 等圈内词，明确点出对象与发现，结论严格限定在所测模型与 1%–5% 合成破损范围内：

1. **候选 1（双发现直白型，推荐）**
   - **English:** *Evaluating AI Image Inpainting on Museum Paintings: Why Non-Diffusion Models Win and How Testing Choices Shift Scores*
   - **中文直译：** 博物馆画作的 AI 图像补全评测：为何非扩散模型更准确，以及测试选择如何改变评分
   - **特点：** 前半句一眼交代对象与研究类型，冒号后并列交代两大发现（谁更准 + 测试选择为何影响分数），零圈内术语，对计算机和文保审稿人都直观。

2. **候选 2（陈述式，突出胜负与画材发现）**
   - **English:** *Pixel-Level AI Models Outperform Diffusion Inpainting on Small Synthetic Painting Losses Across Two Museum Collections*
   - **中文直译：** 在两座博物馆藏画的小面积合成破损补全中，像素级 AI 模型优于扩散补全模型
   - **特点：** 标准 `SKILL.md` 推荐的陈述式题目，信息凝练且严守范围（`Small Synthetic Painting Losses`、`Two Museum Collections`）；弱点是没有把“测试选择影响误差”放进题目。

3. **候选 3（完整陈述式，兼顾胜负与隐藏测试选择）**
   - **English:** *Non-Diffusion Models Outperform Diffusion Inpainting on Small Synthetic Painting Losses, While Hidden Testing Choices Shift Error*
   - **中文直译：** 在画作小面积合成破损补全中，非扩散模型优于扩散模型，而隐藏的测试选择会显著改变测得误差
   - **特点：** 一句话完整涵盖两层核心发现，不夸大、无圈内词。

4. **候选 4（参考 PeerJ CS `cs-1953` 的 “The effect of X on Y” 句式）**
   - **English:** *The Effect of Mask Scaling, Hole Color, and Safety Filters on Benchmarking AI Inpainting for Museum Paintings*
   - **中文直译：** 掩码缩放、洞内填色与安全过滤器对博物馆画作 AI 图像补全评测的影响
   - **特点：** 与 `peerj-cs.1953` 句式高度呼应，非常贴合 *PeerJ Computer Science* 风格；把三个工程因素翻译成普通人秒懂的日常词（mask scaling / hole color / safety filters）。

5. **候选 5（问题引导 + 实证副标题）**
   - **English:** *How Well Do Off-the-Shelf AI Inpainting Models Reconstruct Small Losses in Museum Paintings? A Two-Museum Evaluation Across Four Media*
   - **中文直译：** 现成 AI 图像补全模型还原博物馆画作小面积破损的效果如何？横跨两座博物馆与四种画材的实证评测
   - **特点：** 直接从读者最关心的问题切入，非常亲切；适合偏好直白实证标题的读者。

---

## 5. 新摘要草稿（Plain-Language Abstract，符合 PeerJ CS 四段加粗要求）

> **设计自查**：遵循 `context → gap → "Here we" → results → answer to the gap`；零内部标签/符号（`readability_tex.py` 实测 `lab/100 = 0.0`）；一句白话定义核心指标；全篇约 **275 词**，平均句长约 **18 词**，最长句 **≤ 28 词**（`>35w = 0%`）。

**Background.** Museums increasingly test off-the-shelf artificial intelligence (AI) image-inpainting tools to visualize small missing areas in digitized paintings. Yet published studies often report conflicting error scores. Practitioners still do not know whether the best model depends on painting medium or on hidden testing choices.

**Methods.** Here we compare four off-the-shelf models on 120 open-access paintings from the Cleveland Museum of Art and the Art Institute of Chicago. Two are pixel-level models (LaMa and MAT), and two are diffusion models (PowerPaint v1 and Stable Diffusion XL Inpainting). The paintings span oil on canvas, oil on wood, watercolor on paper, and ink on paper. Each crop, taken without further resampling from the museum's image, receives six synthetic crack, flake, and patch losses covering 1% or 5% of the area. We score reconstructions against the original paint using average pixel-level color error on a zero-to-one scale. We also test three routine choices: mask downsampling, the placeholder color placed in the erased hole, and counting of safety-filtered outputs.

**Results.** Across both museums, all four media, and all six loss patterns, the two pixel-level models stayed closely matched and beat both diffusion models without exception. Meanwhile, routine testing choices swung measured error sharply. Coarse downsampling dropped an average of 59.5% of thin crack pixels. Aligning masks to the model grid cut PowerPaint's error by nearly 45%, while lowering its share of returned images. Replacing a black hole fill with the average surrounding color shifted Stable Diffusion XL's error by 0.0725 and reversed image darkening. PowerPaint's safety filter blocked 21.9% of Cleveland tests versus 2.8% in Chicago, skewing which artworks remained in the scored sample.

**Conclusions.** For small synthetic losses in these collections, pixel-level models work consistently across painting media without tuning to the medium. Reporting mask alignment, hole-fill color, and blocked outputs is essential for fair, reproducible evaluations.

*(注：若在正式写 TeX 时希望更严格贴近“最多约 6 个数字”，可把 `1% or 5%` 改写为英文词 `one or five percent`，使阿拉伯数字恰好停在 `120`、`59.5%`、`45%`、`0.0725`、`21.9%`、`2.8%` 共 6 个。)*

---

## 6. 新章节大纲（段落级，每段“开头衔接 → 结尾要点”，面向首末句测试）

> 遵循 `SKILL.md` §3（引言先倒推后正写）、§5（方法：总览 → 动机/设计/技术优势，实现细节后置）、§6（结果按故事排查链排序）、§8（每段 `context → content → conclusion`，末句必须是结论而非表号或括注；句长均值 20–23 词，超 35 词句子 < 5%，Results/Discussion 术语 ≤ 2/100 词）。

### Section 1. Introduction（目标：~620 词，5 段 + 4 条简短贡献）
- **P1 [Opening / Task & Target]:** 博物馆和文保人员用现成 AI 补全工具可视化画作上的裂缝、剥落和缺块，但文化遗产场景要的不是“看起来像”，而是忠实还原原作色彩与结构 → 真实历史破损缺少原画答案，因此自动评测只能遮住完好馆藏画作、把生成结果与原画逐像素对比。
- **P2 [Challenge 1 — Hidden testing choices]:** 已有画作补全评测比较了多类神经网络，却常忽略现代扩散补全管线里的三项低层工程处理（Fig. 1） → 粗放的掩码缩放、洞内占位色选择以及安全过滤拦截，各自都可能大幅改变测得误差或暗中筛掉一批画作。
- **P3 [Challenge 2 — Missing medium & cross-museum evidence]:** 除了测试细节不透明，现有多模型评测要么把不同画材混在一起打分，要么仅按人像、风景等视觉题材分组 → 博物馆实践者至今不清楚，换了油画、水彩或水墨后，最准确的模型是否也要跟着换。
- **P4 [Our solution & why it works]:** 为正面回答这两个问题，我们构建了一套推理前提交版本控制并冻结的两馆评测流程（Fig. 2），在克利夫兰与芝加哥两座博物馆共 120 幅四种画材的画作上对比四个固定模型 → 通过跨馆独立复现、统一输入窗口和逐项单变量拆解，我们把“模型本身能力”与“测试工程影响”彻底分开。
- **P5 [Contributions — 4 crisp bullets]:** 每条仅保留一个数量事实（`59.5%`、`0.0725`、`21.9% vs. 2.8%`、`0.01` 实用阈值），绝不复抄摘要句，结尾点明“两馆四画材六破损排序一致，且三项选择必须报告”。

### Section 2. Related Work（目标：~650 词，3 小节、每小节 2 段）
- **2.1 Image inpainting models from pixels to diffusion（2 段）**
  - **P1 [Pixel-level lineage]:** 早期补全依靠边界外推与块匹配，深度学习则转向全局先验与大感受野卷积/注意力（LaMa、MAT） → 这些像素级模型直接处理原分辨率网格、不依赖文本提示也不含内容过滤器，成为稳健的局部还原基线。
  - **P2 [Diffusion lineage & gap]:** 另一条路线在压缩特征网格中做迭代扩散生成（SDXL、PowerPaint v1、BrushNet、FLUX.1 Fill） → 在本文测试的扩散管线里，8 倍掩码缩放、部分去噪时的洞内填色以及默认开启的安全过滤器，会直接左右最终测得的准确度与样本覆盖率。
- **2.2 Painting restoration datasets and multi-model benchmarks（2 段）**
  - **P1 [Heritage restoration landscape]:** 早期计算修复以根特祭坛画等个案展示为主，随后发展出敦煌壁画、古画双编码器、深层图像先验、以及真实破损标注集（ARTeFACT）与形状移植研究 → 相比面向创意增删的艺术编辑工具，文保导向的修复评测更关注局部忠实度而非自由发挥。
  - **P2 [Closest 4 benchmarks & our difference]:** 与本文最接近的四项多模型基准（Cipolina-Kun、Imagest、MDTD-ArtIR、非同行评审档案 Controlled-300）各自受限于单幅样本、统一缩成 256 像素、半透明纹理退化或仅按题材分组 → 相对这些先例，我们在不二次缩放馆方发布图的前提下，按物理画材与基底分层、跨两馆独立复现，并定量测算三项隐藏测试选择的影响。
- **2.3 Automatic image quality metrics and conservation ethics（2 段）**
  - **P1 [Distortion vs. perception metrics]:** 自动修复评价需要在像素准确度与感知相似度之间取得平衡（感知—失真权衡） → 结合像素级颜色误差、感知色差以及学习型感知与纹理指标，可在无人工打分前提下全面刻画局部还原与视觉失真。
  - **P2 [Conservation ethics to benchmark rules]:** ICOM-CC 术语决议与美国文保协会执业准则要求补全具备可记录、可检测、可逆与尊重原作材料的特征 → 将这些伦理原则落到计算评测中，就意味着必须原样保留洞外所有原画像素、锁定输入输出记录，并如实报告全部被拦截样本而非静默丢弃。

### Section 3. Materials and Methods（目标：~1,100 词，4 小节，每小节遵循 Motivation → Design → Advantage，细节后置）
- **3.1 Study design and pre-specified workflow（2 段）**
  - **P1 [Overview & motivation]:** 为区分模型差异与测试误差，我们设计了模块化的两馆评测流程（Fig. 2） → 所有实验阶段都在运行推理前提交版本控制并冻结，防止事后挑样本或改口径。
  - **P2 [Roadmap & scope]:** 本节依次说明两馆画作抽样、四模型与三项对照设计、以及自动评价与统计检验，并将完整实现参数、哈希校验、敏感性全表（Tables S1–S2）和森林图（Figure S1）收入补充材料 → 读者无需深入底层日志即可复核全部核心结论。
- **3.2 Museum painting cohorts and synthetic damage masks（3 段）**
  - **P1 [Motivation & balanced sampling]:** 单馆样本容易受特定拍摄标准或藏品风格左右，因此我们从两座公开馆藏各均衡抽取 60 幅画作（四种画材与基底各 15 幅，共 120 幅） → 克利夫兰与芝加哥两套独立队列为跨馆复现提供了直接检验。
  - **P2 [Collection rules & frozen edge cases]:** 克利夫兰取自全尺寸 CC0 发布图（含 16 幅与早期先导重叠的画作及一幅源图全黑的冻结裁片 *The Trinity*），芝加哥取自官方 1686 像素宽公有领域图像且做到同组画家不重复、与克利夫兰零重叠（含一幅贴卡纸本水彩 `aic-114337`） → 保留全部冻结边界个案并单独做排除核查，确保抽样过程零人为挑选（细节见 Note S1）。
  - **P3 [Unresampled crops & shared masks]:** 每幅画在方向与 sRGB 校正后，不经额外缩放提取一张 512×512 裁片，施加 6 种共享合成破损（细裂缝、散落剥落、连续缺块 × 1% 与 5% 面积） → 同一位次的掩码在四组画材与两座博物馆间完全一致，从而把几何形状差异彻底锁定为零。
- **3.3 Tested models and the three controlled comparisons（5 段）**
  - **P1 [Four models + baseline name]:** 我们在单张 GPU 上评测两款像素级模型（LaMa、MAT）与两款扩散模型（PowerPaint v1、SDXL Inpainting），并把四模型共享 8×8 网格对齐输入、512 分辨率、默认完全去噪与安全过滤开启的统一评测称为 *baseline test*（Tables 1, 2, 6, 7） → 统一基线让四款模型站在完全相同的可视窗口上接受检验。
  - **P2 [Control 1 — Mask alignment]:** 扩散模型在内部会把掩码粗缩 8 倍，常漏掉细窄破损；为此 *baseline test* 先将输入掩码扩到所有相交的 8×8 方格，最终仅在原始破损洞内贴回生成像素并保留洞外原像素 → 为量化这一处理的影响，我们在全部 60 幅克利夫兰画作上追加了未扩张的 *original-mask test*（Table 3; Table S2, Panel G），并用早期的 16 幅 *native-scale pilot*（Table S1）和 60 幅 *center-masked pilot*（Table S2, Panel C）交叉验证。
  - **P3 [Control 2 — Hole-fill color & SDXL settings]:** 当扩散去噪强度低于 1（如 SDXL 官方示例的 0.99 强度，简称 *model-card settings*）时，编码器会读入擦除区域内的占位颜色 → 我们在两组先导上单变量对比了黑色、中灰与洞外 8 像素环带均值三种填色（Table 4; Table S2, Panel D），再将表现最好的环带填色组合（简称 *ring-fill settings*）扩至全部 60 幅克利夫兰画作，并检验 1024 分辨率、空提示词及 12 例随机目视核查（Table S2, Panels E–F）。
  - **P4 [Control 3 — Safety-filter accounting & replay]:** 内置安全过滤器会静默拒答部分画作，直接丢弃会扭曲分母；因此我们对每次拦截均以同种子复跑一次以排除偶发错误，持久拦截则记入计划分母 → 为检验克利夫兰 79 条拦截条件是否改变了结论，我们对这 79 条执行单次无过滤的 *safety replay*，并核查所涉 19 幅画的馆藏目录主题（Table 5; Table S2, Panel H）。
  - **P5 [Compact implementation summary]:** 集中交代一处关键固定参数（单张 RTX 3090、种子 2026、主要推理步数与引导系数、统一绘画修复提示词、不改动洞外像素的逐像素校验），其余模型版本、调度器、权重修订号及 FLUX.1 Fill 显存预检全指向 Note S2 与 Note S3 → 正文保持清爽，同时完整保留可复现路径。
- **3.4 Evaluation metrics and statistical analysis（2 段）**
  - **P1 [Metrics in plain words + mapping]:** 主指标是原始破损洞内的平均像素颜色误差（normalized mean absolute error，图表标注 `MAE`，0 到 1 标度），并辅以感知色差（像素级与均值 `ΔE₀₀`）、局部感知相似度（`LPIPS`）和局部纹理结构相似度（`DISTS`），预填色实验另算带符号亮度偏移 → 多维自动指标同时覆盖色彩偏差、视觉观感与局部纹理，全部数值越低越贴近原画。
  - **P2 [Denominators, bootstrap & practical margin]:** 每幅画对六种破损等权汇总，四模型总表采用共同完整作品分母（克利夫兰 41 幅、芝加哥 54 幅），成对比较保留各自全部完整对；区间采用 10,000 次作品级自助抽样（95% 百分位区间），并在主实验前设定 0.01 像素误差（约 8 位色深下 2.55 个灰阶）和 0.02 感知距离为实用等效边界 → 这一实用阈值使读者一眼分辨哪些差异在实践中真正有意义。

### Section 4. Results（目标：~1,550 词，5 小节；数字 ≤ 12/100 词，术语 ≤ 2/100 词，总区间 ≤ 16，每段以 takeaway 收尾）
- **4.1 Pixel-level models beat diffusion models in both museums（3 段）**
  - **P1 [Main ordering — Table 1 & Fig. 3]:** 在 *baseline test* 中，像素级模型在克利夫兰与芝加哥两馆均大幅领先两款扩散模型，完整排序均为 `LaMa ≈ MAT < PowerPaint v1 < SDXL`（Table 1） → 像素级基线稳定贴近原画色调与笔触，而 SDXL 的色差与像素误差接近前者的十倍（Fig. 3）。
  - **P2 [Paired margins — Table 2]:** 作品级配对差值证实，LaMa 与 MAT 在两馆中都稳稳落在 0.01 实用等效边界之内（克利夫兰 `+0.0022 [0.0015, 0.0030]`），而 PowerPaint v1 和 SDXL 均远超该边界（克利夫兰分别为 `+0.0266 [0.0203, 0.0337]` 与 `+0.2690 [0.2203, 0.3186]`，芝加哥幅度相近） → 对小面积局部破损而言，LaMa 与 MAT 几乎可以互换，而扩散模型的误差差距具有明显实践意义。
  - **P3 [Robustness checks & link to §4.2]:** **Robustness checks.** 像素模型改用未扩张原掩码，或排除克利夫兰全黑裁片与芝加哥贴卡水彩，均未改变任何排序与结论（Table S2, Panels A–B; Figure S1） → 既然扩散模型大幅落后，下一步自然要问：这种差距有多少来自它们对细小破损掩码的粗放缩放？
- **4.2 Coarse mask scaling drops over half of thin damage pixels and trades accuracy for coverage（4 段）**
  - **P1 [How much is missed — Table 3 & Fig. 4]:** 回答上述问题：默认 8 倍粗缩放丢掉了克利夫兰 60 幅画作上过半的细小破损像素——1% 裂缝漏掉 59.54%，1% 剥落漏掉 52.93%（Table 3; Fig. 4） → 将输入掩码对齐到 8×8 网格后漏检降为零，代价是细破损的输入遮挡面积扩大近三倍。
  - **P2 [PowerPaint gain vs. availability drop — Table 3 & Table S2 Panel G]:** 在全量 *original-mask test* 中，网格对齐让 PowerPaint v1 的像素误差大降 44.7%（`−0.0471 [−0.0589, −0.0360]`，约五倍实用阈值），感知与色差指标同步改善，但同时把可评分输出率从 83.3% 压低到 78.1%（主要掉在两组油画） → 同一项掩码对齐处理会同时显著拉低误差并收紧可用样本，评测时必须一并报告。
  - **P3 [SDXL cancellation & ranking preserved — Table 3 & Table S2 Panel G]:** 对 SDXL 而言，网格对齐的总体像素误差几乎持平（`+0.0008 [−0.0081, 0.0101]`），因为细裂缝和细剥落的改善与 5% 大缺块的恶化相互抵消；而在四模型共同完整的 40 幅画交集上，无论是否对齐，排序都保持不变 → 掩码缩放大幅改变模型分数却并未颠倒胜负。
  - **P4 [Robustness checks & link to §4.3]:** **Robustness checks.** 早期 *native-scale pilot* 与 *center-masked pilot* 复现了这种依赖破损粗细的相反走向（Table S1; Table S2, Panel C; Figure S1） → 既然掩码对齐仍未缩小 SDXL 与像素级模型的巨大差距，我们接着检验 SDXL 的洞内占位色与去噪强度是否能挽回局面。
- **4.3 Hole-fill color strongly shifts SDXL error and brightness, yet cannot close the gap（4 段）**
  - **P1 [Univariate color shift — Table 4 & Table S2 Panel D]:** 在 *model-card settings* 下，仅把擦除洞内的占位色从黑色换成洞外 8 像素环带均值，就使 SDXL 在两个先导中的误差远超实用边界并反转画面明暗（原尺度先导下降超过三分之一，`−0.0532 [−0.1029, −0.0123]`，5% 连续缺块几乎腰斩，`−0.1137 [−0.2137, −0.0272]`；中心先导下降 `−0.0725 [−0.0998, −0.0475]`，约 18 个灰阶） → 权重、提示词和种子一字未改，单靠洞内占位色就能把测得误差拉偏实用阈值的五到七倍。
  - **P2 [Full-cohort ring-fill test — Table S2 Panel E & Fig. S1]:** 把表现最佳的 *ring-fill settings* 扩到全部 60 幅克利夫兰画作后，SDXL 误差比基线大降近三分之二（`−0.1901 [−0.2354, −0.1460]`），其余四项指标全面好转，但最终误差仍超过 LaMa 三倍以上（`+0.0789 [0.0714, 0.0870]`）且四种画材无一例外 → 更合理的初始化大幅救回了 SDXL 的表现，却仍无法追平非扩散基线。
  - **P3 [Robustness checks — Table S2 Panel F & Fig. S1]:** **Robustness checks.** 提高到 1024 分辨率或清空提示词同样未能缩小对 LaMa 的巨大差距；更值得注意的是，1024 分辨率叠用黑色占位反而让像素误差恶化（`+0.0974 [0.0300, 0.1603]`）且更暗，同时纹理指标却在改善 → 分辨率与占位色会把像素准确度和感知指标拉向相反方向。
  - **P4 [Visual audit & link to §4.4]:** **Visual audit.** 随机目视核查 12 例克利夫兰 SDXL 输出可见暗部亮纹、颗粒底材上的平滑色块、色带断裂及原画不存在的直线几何伪影，两例复跑逐像素一致 → 排查完误差来源后，我们还需核实 PowerPaint 内置安全过滤器的拒答是否造成了样本偏差。
- **4.4 Safety-filter refusals differ sharply across museums and selectively drop harder cases（3 段）**
  - **P1 [Coverage contrast — Table 5 & Fig. 6]:** 完全相同的 PowerPaint v1 配置在两座博物馆给出了截然不同的输出率：克利夫兰仅 78.1% 可评分（21.9% 在 19 幅画上两次同种子复跑均遭拦截，油画最重），芝加哥则高达 97.2%，其余三个模型在两馆均 100% 完成 → 安全过滤器的拒答率高度依赖具体馆藏构成，绝非固定常数。
  - **P2 [Catalog audit — Table S2 Panel H notes]:** 核查被拦截的 19 幅克利夫兰画作目录主题，多数为人物题材，少数为风景、植物或动物，也包含全黑裁片 *The Trinity* → 由于目录描述整幅画而过滤器判断的是局部生成裁片，单凭题材无法预判哪些裁片会被拦截。
  - **P3 [Robustness checks & link to §4.5]:** **Robustness checks.** 对全部 79 条被拦截条件做单次无过滤 *safety replay* 后全部恢复输出，且这批被筛掉样本相对 LaMa 的误差差距更大（`+0.0369 [0.0190, 0.0583]` 对比安全开启组的 `+0.0266`），合并 60 幅总误差略升（`+0.0279 [0.0211, 0.0357]`）但四模型排序不变（Table 5; Table S2, Panel H; Figure S1） → 确认三项测试选择均未翻转总排序后，最后检查模型胜负是否会随破损形态或画材而变。
- **4.5 Model rankings hold across damage shapes and painting media, while gap sizes shift by collection（3 段）**
  - **P1 [Across 6 damage geometries — Table 6 & Fig. 5]:** 按破损形态与面积细分，两馆共 12 个组合的排序完全一致（`LaMa ≈ MAT < PowerPaint v1 < SDXL`）；LaMa、MAT、PowerPaint 的误差均在 5% 高于 1% 且在 5% 连续缺块最高，而 SDXL 基线误差在所有形态下居高不下并在 1% 细裂缝最高 → 破损变大或变碎会改变误差高低，却不会改变该选哪类模型。
  - **P2 [Across 4 painting media — Table 7]:** 按四种物理画材与基底细分，两馆共 8 个分层的排序同样无一翻转：MAT 在所有分层均留在 0.01 实用边界内（上限均 ≤ 0.0071），PowerPaint 与 SDXL 则全部显著高于 LaMa → 面对局部小破损，最优模型选择并不依赖画材或基底。
  - **P3 [Collection-specific gap sizes — Table 7 & Table S2 Panel I]:** 与稳定的排序相反，画材之间误差差距的*幅度*并未跨馆复现——克利夫兰里 SDXL 相对 LaMa 的差距在水彩上明显小于布面油画（`−0.1303 [−0.2562, −0.0039]`），到了芝加哥该差值缩至接近零（`−0.0228 [−0.1303, 0.0877]`），PowerPaint 最小差距所在画材也发生转移 → 跨馆复现证明，排序结论稳健，但单馆观察到的画材差距幅度不能直接外推。

### Section 5. Discussion（目标：~750 词，3 小节；术语 ≤ 2/100 词，局限拆成 5 条）
- **5.1 Practical guidance for museum and heritage teams（2 段）**
  - **P1 [Operational rule]:** 对 1%–5% 的小面积局部破损，实践结论直截了当：选择强像素级模型（LaMa 或 MAT）跨布面油画、木板油画、纸本水彩与纸本水墨均稳健可靠，无需调提示词也无安全过滤拒答 → 博物馆团队可以把精力放在影像校准与文保审核上，而不必按画材逐一换模型。
  - **P2 [Deployment hazards of diffusion]:** 若团队仍考虑用扩散模型探索大面积语义缺损的生成假设，必须警惕两大隐患：默认设置或黑色占位会带来严重色偏与变暗（即使最佳环带填色仍落后 LaMa 三倍以上），且内置安全过滤器可能在部分油画藏品中拦下近四成条件 → 扩散工具更适合受控的辅助设想，不宜直接作为批量自动补全工具。
- **5.2 Three reporting rules for painting-inpainting benchmarks（3 段）**
  - **P1 [Why reporting rules matter]:** 同一权重与同一批画作，仅因掩码对齐与初始化设置就让误差摆动 0.0471 到 0.1901（实用阈值的 5 到 19 倍），安全过滤则暗中改变评分样本 → 为避免工程噪音冒充算法进步，画作补全评测应当统一报告三项核心信息。
  - **P2 [3 numbered reporting items]:** ① 掩码如何映射到模型网格、覆盖率及严格洞内合成边界（并附像素模型原掩码对照）；② 去噪强度小于 1 时的擦除与洞内占位色规则（与完全去噪基线并报）；③ 计划分母、可评分样本与被拦截数（拒答偏高时附无过滤敏感性检验） → 这三项记录让不同论文的数字真正具备可比性。
  - **P3 [Pre-specification & replication value]:** 推理前冻结抽样顺序、掩码哈希与实用边界，并跨独立馆藏复现，能有效拦住单馆偶然差异（如克利夫兰的水彩—油画对比在芝加哥消失） → 透明的前置规范与跨馆复现应当成为文化遗产 AI 评测的常规底线。
- **5.3 Scope boundaries and future work（5 条带粗体短标题的编号条目，内容与现稿完全等价、零删减）**
  - **1. Synthetic masks and single-seed 512-pixel scope**（程序合成掩码 vs 真实破损形状移植的供体许可稀缺问题；单种子 2026 与 512 分辨率 vs SDXL 1024 与 FLUX.1 Fill 的后续空间）。
  - **2. Unstandardized physical painting scale**（两馆发布图分辨率不同，等像素裁片物理尺寸不一，后续需馆藏毫米标定）。
  - **3. Confounded material, subject, and imaging factors**（画材与题材、年代、笔触和数字化链路共变，分层对比属描述性而非纯材质因果）。
  - **4. Pilot overlap and frozen edge cases**（克利夫兰 16 幅与先导重叠由芝加哥独立队列缓释，两件边界画作均做排除核查）。
  - **5. Limits of automatic image metrics**（自动指标只测与数字化照片的数值吻合，不等同历史真实性或文保正当性，实体修复决定仍归专业修复师）。

### Section 6. Conclusions（目标：~110 词，4–5 句短句，平均句长 ≤ 23 词，零内部术语堆砌）
- **P1 [Concise closing]:** 用 4–5 句干净有力的短句收束全文：复述 120 幅两馆评测的核心答案（像素级模型 LaMa 与 MAT 在小面积合成破损下跨两馆、四画材、六破损稳定胜出）→ 强调三项隐藏测试选择（掩码缩放、洞内填色、安全拦截）会剧烈拉动误差和样本构成，但未改变胜负排序 → 落脚到行动号召：博物馆小破损可视化可放心首选非扩散基线，而未来的文化遗产补全评测必须如实报告这三项工程选择，才能产出可比较、可信赖的证据。

---

## 7. 挪到补充材料（或后置收束）的技术细节清单

为把正文平均句长压至 20–23 词、Results/Discussion 内部术语压至 ≤ 2/100 词，以下技术细节**不再在正文主干反复展开**，而是保留在 Supplemental Article S1（Notes S1–S3, Tables S1–S2, Figure S1）或集中收束到 §3.3 末段一句：

| 现稿位置 | 移出/压缩的细节内容 | 现有/目标落点 | 核查结论 |
| --- | --- | --- | --- |
| §3.1 第 2–3 句 | 7 个历史实验阶段逐一罗列；运行旁车文件（sidecar）逐项字段名（`git_head`、`git_dirty`、diff 哈希、Python 源码哈希） | Supplemental Note S3（已完整记载） | 零信息损失 |
| §3.2 | 候选筛选计数、SHA-256 排序公式、EXIF/颜色配置文件转换细节、先导 16 幅与全尺寸升级细节 | Supplemental Note S1（已完整记载） | 零信息损失 |
| §3.3 模型清单 | 模型内部参数与适配细节（`truncation_psi = 1`、`P_ctxt`/`P_obj`、`DDIM`、`EulerDiscreteScheduler`、`9-channel UNet`、`Diffusers v0.35.2` 19 有效步、`CFG 7.5/8.0`、FLUX.1 Fill 31.43 GiB 预检） | §3.3 末段一句总览 + Supplemental Note S2 & S3（已完整记载） | 零信息损失 |
| §3.4 指标清单 | `D65` 光源、`CIE 1931 2°` 观察者、`AlexNet v0.1`、8 像素外框裁边细则、Rec. 709 亮度公式细节 | 指标定义用白话留在 §3.4，具体标准名简括为一小句（避免把公式词拆散到结果段） | 零信息损失 |
| §4.1–§4.5 | 全部次要指标数值、基线前后均值、像素模型原掩码敏感性、两项排除检验、16 幅/60 幅先导细节、1024/空提示词敏感性、目录主题细分计数、组间差值详表 | Table 1–7、Table S1、Table S2（Panels A–I 及表注）、Figure S1（均已由 Codex 核验入库） | 零信息损失 |

> **给 Codex / Claude 的图件说明**：现有 Fig. 1–6 和 Fig. S1 **无需重画或改动编号**；我们在正文首次引入概念时，用白话名与图表短标签做一次显式映射（见下节术语表），即可做到图与文 100% 对应且不触动已验收图件。

---

## 8. 术语表（白话替换、首次解释与图表标签对应）

本表严格对照 `docs/paper/tools/readability_tex.py` 中的 `LABELS` 监控列表以及 Fig. 1–6 / Table 1–7 / Fig. S1 的现有标签：

| 现稿圈内词 / 图表标签 | v6 正文首选白话用词 | 首次出现时的白话解释（英文示例） | 对应图表标签（显式映射） |
| --- | --- | --- | --- |
| `protocol` | testing workflow / evaluation design / testing choices | *"our pre-specified testing workflow, frozen in version control before running any model"* | Fig. 1–2 caption |
| `fidelity` | reconstruction accuracy / match to original paint | *"reconstruction accuracy—how closely the filled pixels match the original painting"* | Title / Intro |
| `latent` / `latent grid` | compressed internal grid (8-pixel grid) | *"a compressed internal grid eight times coarser than the image (the latent space)"* | Fig. 2, Fig. 4 |
| `under-coverage` | missed damage pixels / dropped hole pixels | *"missed damage pixels—parts of a thin loss that disappear when the mask is shrunk"* | Fig. 1(a), Fig. 4, Table 3 |
| `nearest-neighbor` | coarse 8× downsampling | *"coarse 8× downsampling (taking every eighth pixel without averaging, known as nearest-neighbor resizing)"* | §3.3 出现一次，后文用白话 |
| `prefill` | hole-fill color / placeholder color | *"the placeholder color placed inside the erased hole before generation (labeled 'Hole prefill' in Fig. 1b)"* | Fig. 1(b), Table 4, Table S2 |
| `VAE` | image encoder | *"the model's image encoder (variational autoencoder, detailed in Note S3)"* | 仅在 Methods/Note S3 出现一次，Results/Discussion 零出现 |
| `CFG` | prompt-guidance weight | *"prompt-guidance weight (classifier-free guidance, listed in Note S2)"* | 仅在 Methods/Table 4 出现，Results/Discussion 零出现 |
| `MAE` | pixel error / average pixel color error | *"average pixel-level color error on a 0-to-1 scale (mean absolute error, labeled MAE in tables and figures)"* | Fig. 2, Fig. 3, Fig. 5, Table 1–7, Fig. S1 |
| `LPIPS` | perceptual similarity | *"local perceptual similarity (LPIPS, measuring visual closeness with a neural feature network)"* | Fig. 2, Table 1–2, Table 4, Table S2 |
| `DISTS` | texture and structure similarity | *"local texture and structure similarity (DISTS)"* | Fig. 2, Table 1, Table S2 |
| `ΔE₀₀` / `CIELAB` | perceptual color difference | *"perceptual color difference (CIEDE2000, written ΔE₀₀ in tables)"* | Fig. 2, Table 1, Table S2 |
| `CMA` / `AIC` | Cleveland / Chicago | *"the Cleveland Museum of Art (labeled CMA in figures)"* / *"the Art Institute of Chicago (labeled AIC)"* | Fig. 1(c), Fig. 2, Table S2 |
| `setup` / `arm` | baseline test / model-card settings / ring-fill settings / safety replay | 统一用自然英文短语，避免在 Results/Discussion 出现裸 `setup`、`arm` 触发术语预算 | Table 1–7, Table S2 |
| `sidecar` | run provenance log | 移入 Supplemental Note S3；正文仅说 *"logged the exact code version for each run"* | Note S3, Data Availability |
| `non-diffusion` / `pixel-level` | pixel-level models (LaMa and MAT) | *"pixel-level models (LaMa and MAT), which work directly on the full image grid without text prompts or safety filters"* | Fig. 1(d), Fig. 2, Tables 1–7 |

---

## 9. 下一步确认事项（请 Claude 审查 & 作者选题目）

1. **请作者从第 4 节的 5 个题目候选中挑选 1 个**（或提出组合/修改意见）。
2. **请 Claude 审查**：
   - 一句话中心信息、关键内容表与五节大纲是否跑偏或说过头；
   - 新摘要草稿的 PeerJ 四段结构与白话程度是否合适（以及阿拉伯数字是否需进一步压到恰好 6 个）；
   - 第 7 节“移入补充材料/压缩”清单与第 8 节术语白话映射是否稳妥。
3. 方案确认且题目定稿后，Gemini 立即开分支 `gemini/rewrite-v6` 撰写 `docs/paper/peerj-cs/manuscript-v6.tex`，逐节跑 `docs/paper/tools/readability_tex.py` 达标并附 `SKILL.md` §11 交付件与 §9 对抗自审清单。
