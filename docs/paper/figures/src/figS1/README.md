# Figure S1 · 协议效应森林图

数据只从 [效应 CSV](../../../peerj-cs/figdata/protocol_effects.csv) 读取。选取 `metric=mae` 且 `figure_s1=yes` 的 34 行。Table S2 的 39 项比较均保留在 CSV 中。额外的共同队列对齐比较和独立画材组间对照见表。

```bash
python3 docs/paper/figures/src/figS1/make_figS1.py \
  --fonts "$FIGGENIE/assets/fonts" --output-dir "$FIGURE_OUTPUT"
```

矢量 PDF 嵌入 FigGenie 的 Arimo 字体。脚本输出 `fig.pdf`、宽 3000 px 的 `fig.png` 和 `preview.png`。PDF 以 `figures/figure-S1-forest.pdf` 嵌入 Supplemental Article S1 的 Table S2 之后，PNG 以 `FigS1.png` 单独提交。文件保存在服务器数据盘审查包中。

每个面板使用独立横轴。灰带标出 ±0.01 的 MAE 实用阈值，虚线标出零差值。区间完全在灰带外的比较用实心蓝点，接触灰带的比较用空心灰点。

## 图注

**Figure S1. Protocol and sensitivity effects on masked MAE.** Points show paired differences (comparison minus reference) and lines show their 95% bootstrap percentile intervals as reported in Table S2. The sample size *n* counts paired works. The grey band marks the pre-specified ±0.01 MAE practical margin, and the dashed line marks no difference. Filled blue markers denote intervals entirely outside the margin. Open grey markers denote intervals that reach it. Each panel has its own horizontal scale. Panels A–H show the selected paired effects from Table S2. The additional common-cohort alignment comparisons and the between-medium contrasts are reported in Table S2.
