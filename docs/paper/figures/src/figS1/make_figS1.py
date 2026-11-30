"""Figure S1: paired masked-MAE effects in Table S2.

Plot only rows selected in protocol_effects.csv. Each panel uses its own axis.
"""

import argparse
import csv
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MaxNLocator

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CSV = ROOT / "docs/paper/peerj-cs/figdata/protocol_effects.csv"
MARGIN = 0.01
BLUE, GREY, BAND, INK, MUTED = "#4472C4", "#8C8C8C", "#E7E6E6", "#262626", "#595959"
SIZE_TITLE, SIZE_LABEL, SIZE_TICK = 9.6, 8.7, 8.2
WIDTH_INCHES = 11.2

COLUMNS = (
    (
        ("A", "Original input masks vs. shared expanded masks"),
        ("B", "Edge-case exclusions: tested model vs. LaMa"),
        ("C", "Center pilot: expanded vs. original masks"),
        ("D", "Prefill color at fixed SDXL settings"),
    ),
    (
        ("E", "Cleveland full cohort: SDXL model card + ring"),
        ("F", "Center-masked SDXL sensitivities"),
        ("G", "Cleveland full cohort: expanded vs. original masks"),
        ("H", "PowerPaint v1 vs. LaMa by safety denominator"),
    ),
)

LABELS = {
    "cma_lama_original_mask": "LaMa, original mask · CMA",
    "cma_mat_original_mask": "MAT, original mask · CMA",
    "aic_lama_original_mask": "LaMa, original mask · AIC",
    "aic_mat_original_mask": "MAT, original mask · AIC",
    "cma_sdxl_main_exclusion": "SDXL main · CMA exclusion",
    "cma_sdxl_ring_prefill_exclusion": "SDXL ring prefill · CMA exclusion",
    "aic_mat_main_exclusion": "MAT · AIC exclusion",
    "aic_powerpaint_main_exclusion": "PowerPaint v1 · AIC exclusion",
    "aic_sdxl_main_exclusion": "SDXL · AIC exclusion",
    "center-mask-alignment-sdxl": "SDXL",
    "center-mask-alignment-lama": "LaMa",
    "prefill-native-ring-black": "Ring mean − black · native-scale pilot",
    "prefill-native-gray-ring": "Mid-gray − ring mean · native-scale pilot",
    "prefill-native-loss5-ring-black": "Ring mean − black · 5% contiguous loss",
    "prefill-center-gray-black": "Mid-gray − black · center-masked",
    "prefill-center-ring-black": "Ring mean − black · center-masked",
    "prefill-cma-ring-main": "vs. SDXL main setup",
    "prefill-cma-ring-lama": "vs. LaMa",
    "prefill-cma-ring-mat": "vs. MAT",
    "prefill-cma-ring-lama-oil-canvas": "vs. LaMa · oil on canvas",
    "prefill-cma-ring-lama-oil-wood": "vs. LaMa · oil on wood",
    "prefill-cma-ring-lama-watercolor-paper": "vs. LaMa · watercolor on paper",
    "prefill-cma-ring-lama-ink-paper": "vs. LaMa · ink on paper",
    "sdxl-center-main-1024-512": "SDXL 1024 − 512, main settings",
    "sdxl-center-empty-default": "Empty − restoration prompt",
    "sdxl-center-1024-lama": "SDXL 1024 − LaMa",
    "sdxl-center-empty-lama": "SDXL empty prompt − LaMa",
    "sdxl-center-1024-model-card-main": "Model-card − main settings, 1024",
    "sdxl-center-model-card-1024-512": "Model-card settings, 1024 − 512",
    "cma-mask-alignment-powerpaint-all": "PowerPaint v1 · complete pairs",
    "cma-mask-alignment-sdxl-all": "SDXL · complete pairs",
    "cma_powerpaint_safety_on": "Safety-on complete works",
    "cma_powerpaint_replay_only": "Withheld-only replay",
    "cma_powerpaint_mixed_safety_replay": "Safety-on + conditional replay",
}


def setup_fonts(font_dir):
    family = "DejaVu Sans"
    if font_dir:
        required = {"Arimo-Regular.ttf", "Arimo-Bold.ttf"}
        fonts = sorted(font_dir.glob("Arimo-*.ttf"))
        if not required.issubset(f.name for f in fonts):
            raise ValueError(f"Arimo regular and bold fonts are required in {font_dir}")
        for font in fonts:
            font_manager.fontManager.addfont(str(font))
        family = "Arimo"
    plt.rcParams.update({
        "font.family": family, "pdf.fonttype": 42, "font.size": SIZE_TICK,
        "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.size": 0,
        "xtick.major.size": 2.5, "xtick.labelsize": SIZE_TICK, "axes.edgecolor": MUTED,
        "xtick.color": MUTED, "axes.unicode_minus": True,
    })


def load_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = [row for row in csv.DictReader(stream)
                if row["metric"] == "mae" and row["figure_s1"] == "yes"]
    panels = {key for column in COLUMNS for key, _ in column}
    row_ids = [row["comparison_id"] for row in rows]
    if len(row_ids) != len(set(row_ids)) or set(row_ids) != LABELS.keys():
        raise ValueError("Figure S1 selection and row labels differ")
    if {row["table_panel"] for row in rows} != panels:
        raise ValueError("Figure S1 is missing a panel or has an unexpected panel")
    for row in rows:
        est, lo, hi = (float(row[k]) for k in ("estimate", "ci_low", "ci_high"))
        if not all(map(math.isfinite, (est, lo, hi))) or not lo <= est <= hi:
            raise ValueError(f"Invalid interval: {row['comparison_id']}")
        row.update(est=est, lo=lo, hi=hi)
    return rows


def draw_panel(ax, heading, rows, heading_x):
    n = len(rows)
    lo = min([-MARGIN] + [row["lo"] for row in rows])
    hi = max([MARGIN] + [row["hi"] for row in rows])
    pad = 0.08 * (hi - lo)
    ax.set_xlim(lo - pad, hi + pad)
    ax.set_ylim(0.35, n + 1.25)
    ax.patch.set_alpha(0)
    # Band and zero line span the data rows only, so the panel heading never sits on them.
    ax.fill_betweenx([0.35, n + 0.5], -MARGIN, MARGIN, color=BAND, lw=0, zorder=0)
    ax.plot([0, 0], [0.35, n + 0.5], color=MUTED, lw=0.6, ls=(0, (3, 2)), zorder=1)
    transform = ax.get_yaxis_transform()
    for y, row in zip(range(n, 0, -1), rows):
        beyond = row["lo"] > MARGIN or row["hi"] < -MARGIN
        color = BLUE if beyond else GREY
        ax.plot([row["lo"], row["hi"]], [y, y], color=color, lw=1.2,
                solid_capstyle="round", zorder=2)
        ax.plot(row["est"], y, "o", ms=4.4, mew=1.0, mec=color,
                mfc=color if beyond else "white", zorder=3)
        ax.text(-0.02, y, LABELS[row["comparison_id"]], transform=transform,
                ha="right", va="center", fontsize=SIZE_LABEL, color=INK)
        ax.text(1.028, y, f"n = {row['n_works']}", transform=transform,
                ha="left", va="center", fontsize=SIZE_TICK, color=MUTED)
    ax.text(heading_x, n + 0.84, heading, transform=transform, ha="left", va="center",
            fontsize=SIZE_TITLE, fontweight="bold", color=INK)
    ax.set_yticks([])
    for spine in ("left", "right", "top"):
        ax.spines[spine].set_visible(False)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=4))
    ax.tick_params(axis="x", pad=1.5)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--fonts", type=Path, help="FigGenie assets/fonts directory")
    parser.add_argument("--csv", type=Path, default=CSV)
    parser.add_argument("--output-dir", type=Path, default=HERE)
    args = parser.parse_args()
    setup_fonts(args.fonts)
    rows = load_rows(args.csv)
    grouped = {panel: [row for row in rows if row["table_panel"] == panel]
               for column in COLUMNS for panel, _ in column}

    row_height = 0.205
    gap = 0.26
    top_space, bottom_space = 0.39, 0.45
    height = (top_space + bottom_space + 3 * gap
              + row_height * max(sum(len(grouped[panel]) + 0.9 for panel, _ in column)
                                 for column in COLUMNS))
    fig = plt.figure(figsize=(WIDTH_INCHES, height))
    for column, (plot_left, plot_right, label_left) in zip(
            COLUMNS, ((0.216, 0.446, 0.017), (0.717, 0.947, 0.518))):
        cursor = height - top_space
        for panel, title in column:
            group = grouped[panel]
            panel_height = row_height * (len(group) + 0.9)
            cursor -= panel_height
            ax = fig.add_axes((plot_left, cursor / height, plot_right - plot_left, panel_height / height))
            heading_x = (label_left - plot_left) / (plot_right - plot_left)
            draw_panel(ax, f"{panel}  {title}", group, heading_x)
            cursor -= gap

    fig.text(0.5, 0.06 / height, "Paired difference in masked MAE (comparison − reference)",
             ha="center", va="bottom", fontsize=SIZE_LABEL, color=INK)
    legend = [
        Patch(facecolor=BAND, edgecolor="none", label="±0.01 practical margin"),
        Line2D([], [], color=BLUE, lw=1.2, marker="o", ms=4.4, mfc=BLUE,
               label="95% CI wholly outside the margin"),
        Line2D([], [], color=GREY, lw=1.2, marker="o", ms=4.4, mfc="white",
               label="95% CI reaches the margin"),
    ]
    fig.legend(handles=legend, loc="upper center", ncol=3, frameon=False, fontsize=SIZE_TICK,
               bbox_to_anchor=(0.5, 1 - 0.03 / height), handlelength=1.8, columnspacing=1.6)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output_dir / "fig.pdf")
    fig.savefig(args.output_dir / "fig.png", dpi=3000.01 / WIDTH_INCHES)
    fig.savefig(args.output_dir / "preview.png", dpi=145)
    plt.close(fig)
    print(f"Rendered {len(rows)} MAE contrasts in {len(grouped)} panels to {args.output_dir}")


if __name__ == "__main__":
    main()
