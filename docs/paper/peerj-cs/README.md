# PeerJ Computer Science LaTeX 投稿版

正文排版采用 Claude 审查后的 Gemini v6（`e6bcd2e`）及已核对的 57 条参考文献。见 [v6 核对](V6_VERIFICATION.md)。审稿稿采用 12 pt Times、US Letter、1 英寸边距、左对齐和连续行号。引文按作者—年份显示。适用投稿要求与作者待确认项见[投稿交接](../SUBMISSION_PEERJ_CS.md)。

## 编译

投稿源码 ZIP 附带用于本次编译的 `wlpeerj.cls`、六份矢量图及补充文章的 TeX 源。独立检出时，将该类文件放在 `manuscript.tex` 旁，并从服务器审查包的 ZIP 提取 `figures/`。类文件是 PeerJ/Overleaf 模板采用的 `wlpeerj` v1.2，复编使用 rticles 的离线版本（提交 `accdfa39225570a8ad9b786fbb3077060d1e12a5`，SHA-256 `7e8fe7e34634bbb864a57ee168cc6614d4f59b3623373e77141b67e6fe7037ac`）。PeerJ/Overleaf 模板页列 CC BY 4.0，rticles 随包标 GPL-3。[官方模板](https://www.overleaf.com/latex/templates/latex-template-for-peerj-journal-submissions/ptdwfrqxqzbn) · [离线类来源](https://github.com/rstudio/rticles/blob/accdfa39225570a8ad9b786fbb3077060d1e12a5/inst/rmarkdown/templates/peerj/skeleton/wlpeerj.cls)

```sh
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
bibtex manuscript
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error supplement.tex
pdflatex -interaction=nonstopmode -halt-on-error cover-letter.tex
```

辅助 PDF 使用独立的单栏格式。补充文件在系统中标为 `Supplemental Article S1`。正式投稿信单独编译为一页 PDF。`tables/Table1.tex` 至 `tables/Table7.tex` 是正文的可编辑表源。补充文章的 [Table S2](tables/TableS2.tex) 汇总 39 项冻结对照。[效应 CSV](figdata/protocol_effects.csv) 按比较和指标逐行给出参照组、作品数、条件数、配对次数、两组均值、差值、区间和来源。差值方向统一为比较组减参照组。`figure_s1=yes` 标记 34 项用于森林图的配对 MAE 效应。G 组的额外共同队列比较和 I 组的独立画材对照见表。

## 图件映射

| 投稿图 | 服务器冻结矢量图文件名 |
| --- | --- |
| Fig1.png | `figure-1-teaser.pdf` |
| Fig2.png | `figure-2-pipeline.pdf` |
| Fig3.png | `figure-3-examples.pdf` |
| Fig4.png | `figure-4-latent-coverage.pdf` |
| Fig5.png | `figure-6-powerpaint-coverage.pdf` |
| Fig6.png | `figure-5-condition-mae.pdf` |
| FigS1.png | `figure-S1-forest.pdf`，同图嵌入补充文章 |

图号随正文首次引用。独立 PNG 从对应矢量 PDF 按 3000 px 宽渲染。最终投稿包位于服务器数据盘的 `paper/peerj-cs-submission/PeerJ-CS-submission-20261130.zip`。包内为正文、正式投稿信、补充文章、源码 ZIP、六张正文图、独立 Figure S1、七张可编辑正文表及补充数据。独立复现代码采用 MIT，当前归档快照为 `7d64eb8`。补充文章链接七份英文报告，中文原件在归档的 `docs/zh/`。八个机器可读补件随附 SHA-256 索引，MIT 软件 1.0.1 通过下列链接访问。[复现仓库](https://github.com/liangdagongjue-code/mengwei/tree/7d64eb84bbd5aa23f3e25e9c82ecc6b641566aa1) · [版本 DOI](https://doi.org/10.5281/zenodo.24677189)

正文可读性修订中移出的数值按原段、比较组和表格出处列在[逐项核对附表](READABILITY_AUDIT.md)。运行 `python3 docs/paper/peerj-cs/tables/emphasis_check.py` 可复验表格加粗规则并列出各格。
