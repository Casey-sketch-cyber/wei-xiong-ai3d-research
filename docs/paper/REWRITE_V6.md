# 全文重写任务书（v6，投 PeerJ Computer Science）

> Claude 起草，2026-12-01。作者决定：按最新的论文写作 skill 全文重写，题目也重起。作者把题目译成中文后看不懂，“三项协议……评估”之类的说法让人摸不着头脑。分工：**Gemini 写，Claude 审，Codex 最后核数字和引文并重编**。

## 为什么要重写

数字密度已经降下来了（Results 每 100 词 5–9 个）。现在读着累，主要是句子太长、内部术语太多。用 `docs/paper/tools/readability_tex.py` 量了现稿 `peerj-cs/manuscript.tex`：

| 指标 | 现稿 | skill 目标 |
| --- | --- | --- |
| 平均句长 | 29.1 词 | ≤ 25（20–23 最舒服） |
| 超过 35 词的句子 | 28% | ≤ 15%（争取 < 5%） |
| 最长句 | 90 词 | ≤ 40–50 |
| 内部术语（每 100 词） | 全文 2.9，§4.3 为 7.1，结论 5.5 | Results、Discussion ≤ 2 |
| 结论的平均句长 | 44.7 词 | — |

题目 “Three Protocol Choices Shape Measured Fidelity of AI Inpainting on Museum Paintings” 的问题在于：“protocol choices”“measured fidelity” 都是圈内话，读者看完不知道研究了什么、发现了什么。整篇文章也一直围着“三项协议”转，没有从读者关心的问题讲起：AI 能不能帮博物馆修补破损画作的数字图像？哪种模型好？为什么不同研究的结论对不上？

## 依据

1. **写作 skill**：`github.com/Casey-sketch-cyber/paperwrite` 的 `skills/research-paper-story-writing/SKILL.md`，开工时拉取最新版（当前为 `f83e8af`）。重点看：
   - §1 工作流：先 story，后 prose；
   - §2 关键内容表；
   - §3 引言的倒推与正写；
   - §4 摘要和题目，含 “Plain-language abstract”；
   - §8 “Readability and flow”：context → content → conclusion、首末句测试、Gopen & Swan 句子规则、可读性预算；
   - §9 对抗自审。
2. **同刊参考论文**。先读下面几篇，看人家怎么起题目、怎么写摘要和引言、怎么安排结果；再自己在 PeerJ CS 上找 2–3 篇图像修复、文化遗产或评测类的论文：
   - [The effect of hair removal and filtering on melanoma detection: a comparative deep learning study with AlexNet CNN](https://peerj.com/articles/cs-1953/)（2024）。题目用 “The effect of X on Y” 句式，直白说明研究什么，和我们“设置对结果的影响”类型相近。注意：它的摘要比正文说得更满，这一点不要学。
   - [Comprehensive empirical evaluation of feature extractors in computer vision](https://peerj.com/articles/cs-2415/)（2024）。同为评测研究，章节是 Introduction → Related works → Methods → Results → Discussion → Conclusions；还可以看它的 [审稿记录](https://peerj.com/articles/cs-2415/reviews/)，了解审稿人对评测论文会问什么。
   - [Empirical evaluation of methods for de novo genome assembly](https://peerj.com/articles/cs-636/)：另一篇评测类论文的写法。

   注意：这几篇已发表文章的摘要都没有分段小标题，而我们按 PeerJ 作者须知用了 Background / Methods / Results / Conclusions 四段。开工前请再核对一次 [作者须知](https://peerj.com/about/author-instructions/cs)，以须知为准。
3. **当前基线**：`docs/paper/peerj-cs/manuscript.tex`，含表 1–7、图 1–6、Supplemental Article S1。PR #65 合并后的版本，所有数字和引文都已经过 Codex 和 Claude 核对。

## 第一步：故事方案（先不写 TeX）

在 `docs/paper/REWRITE_PLAN.md` 中写出以下内容，提交后请 Claude 审查，题目由作者从中挑选：

1. **一句话中心信息**：用英文和中文各写一句，非本领域的读者也要能看懂。
2. **skill §2 关键内容表**，逐格填写；“证据”一栏写到表号、图号。
3. **题目 3–5 个**。每个附一句中文直译，作者要能一眼看懂研究了什么、发现了什么。要求：
   - 不用 protocol、fidelity、prefill、under-coverage、latent 这类圈内词；
   - 点出对象（AI 修复 / inpainting、破损画作、博物馆图像）和发现；
   - 可以用 skill 推荐的陈述式题目（“X does Y when Z”），也可以参考 cs-1953 的 “The effect of X on Y”；
   - 不夸大。结论只覆盖所测的 4 个模型、2 个馆、合成的 1–5% 损失。
4. **关键词**：5–6 个，先于题目写。
5. **新摘要草稿**：按 skill §4 的 Plain-language abstract 写，最多约 6 个数字，不用内部标签；分段要求以 PeerJ 须知为准。
6. **新的章节大纲**：到段落一级。每段一行，写“开头衔接 → 结尾要点”（skill §8 “Division of work” 第 2 条），要能通过首末句测试。
7. **挪到补充材料的内容**：列出哪些技术细节移进 Supplemental Article S1，以减轻正文负担。例如实现参数、哈希、旁车文件字段、每个先导实验的细节。
8. **术语表**：正文里保留的每个专业名词，写出首次出现时的白话解释；图里的标签和正文用词要能对上。

## 第二步：全文重写（方案经作者确认后）

- 新文件写在 `docs/paper/peerj-cs/manuscript-v6.tex`。现稿 `manuscript.tex` 先保留，v6 合并后由 Codex 替换并重编。
- 表 1–7、图 1–6 和补充材料继续用 `\input` 引用。可以调整顺序，也可以提议把某张表挪到补充材料，但**表里的数值一个不改**。如果需要改图的文字标签，在 PR 里列出，由 Claude 改图。
- 每节写完后跑 `python3 docs/paper/tools/readability_tex.py docs/paper/peerj-cs/manuscript-v6.tex`，把结果贴进 PR。达到 skill 的预算：平均句长 ≤ 25，超过 35 词的句子 ≤ 15%，最长句 ≤ 50，Results 和 Discussion 的术语 ≤ 2 / 100 词，Results 的数字 ≤ 12 / 100 词。
- 按 skill §11 交付：每节的中文提纲、段落角色标注、主张—证据表（`Claim | Evidence | Status`），以及自审结果。
- 文末附上 skill §9 的对抗自审清单，逐项写 pass / needs revision。

## 不能动的底线

- 不新增实验，不新增或改动任何数字。正文里保留的数字，小数位与表格一致。
- 结论范围照旧：
  - 写 “pre-specified”，不写 “preregistered”；
  - 安全检查是部署选择；
  - 结论只针对所测的管线和 1–5% 的合成损失。
- 引文集合不变。需要新增的，写 `\todo{cite: …}` 并在 PR 里列出，由 Codex 核实。
- 各项声明不动：AI 声明只放在致谢（作者原文 + Claude / Gemini / Codex 那一句），作者贡献、基金、利益冲突和数据可得性也都不改。
- 分支：第一步 `gemini/rewrite-plan`，第二步 `gemini/rewrite-v6`。

## 审查与核对

- **Claude**：
  - 审故事方案；
  - 审全文：可读性预算、首末句测试、主张与证据是否对得上、有没有说过头；
  - 必要时找一位“冷读者”（不带上下文的新会话）用两句话复述主要发现，并列出读不顺的句子。
- **Codex**：
  - 用脚本比对 v6 与基线的数字序列，以及引文键集合；
  - 核对每个保留数字的出处；
  - 编译并重出投稿包。
