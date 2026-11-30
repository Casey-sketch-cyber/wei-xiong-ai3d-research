"""Apply or verify the PeerJ table emphasis rules from docs/paper/TABLE_EMPHASIS.md."""

import argparse
import csv
from decimal import Decimal
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
MAE = Decimal("0.01")
LPIPS = Decimal("0.02")
TEXTBF = r"\textbf{"
NUMBER = r"(?:\\ensuremath\{[+-]\}|[+-]?)\d+(?:\.\d+)?"
INTERVAL = re.compile(rf"(?P<estimate>{NUMBER}) \[(?P<low>{NUMBER}), (?P<high>{NUMBER})\]")
S2_MAE = re.compile(
    r"(?m)^  & (?P<n>\d+|\\\(\d+\+\d+\\\))\n"
    r"  & (?P<point>\\\((?P<estimate>[+-]\d+\.\d+)\\\))"
    r"\\newline \{\\footnotesize \\\(\[(?P<low>-?\d+\.\d+),\\,(?P<high>-?\d+\.\d+)\]\\\)\}"
)
NOTES = {
    "1": r"Bold marks the lowest value per metric within each collection. Overall paired LaMa--MAT MAE and LPIPS intervals lie within their practical margins (Table~\ref{table:2}).",
    "2": r"Bold marks differences whose 95\% CI lies wholly outside the practical margin (\(\pm 0.01\) MAE or \(\pm 0.02\) LPIPS).",
    "3": r"Bold marks MAE changes whose 95\% CI lies wholly outside the practical margin (\(\pm 0.01\)).",
    "4": r"Bold marks the lowest errors and the luminance bias closest to zero within each protocol block. Paired MAE differences are bold when their 95\% CIs lie wholly outside \(\pm 0.01\).",
    "5": "Bold marks overall availability with the safety checker enabled.",
    "6": "LaMa has the lowest masked MAE in every row.",
    "7": r"All SDXL intervals lie above \(+0.01\) MAE. The PowerPaint v1 interval for Cleveland watercolor on paper crosses that margin. All other PowerPaint v1 intervals lie above it. All MAT intervals lie within \(\pm 0.01\) MAE.",
    "S2": r"Bold marks paired MAE differences whose 95\% CI lies wholly outside \(\pm 0.01\), matching the filled points in Figure S1.",
}


def unwrap_bold(source):
    """Remove bold wrappers while preserving their nested TeX arguments."""
    pieces = []
    while (start := source.find(TEXTBF)) != -1:
        pieces.append(source[:start])
        depth = 1
        stop = start + len(TEXTBF)
        while stop < len(source) and depth:
            char = source[stop]
            if char in "{}" and source[stop - 1] != "\\":
                depth += 1 if char == "{" else -1
            stop += 1
        if depth:
            raise ValueError("Unbalanced bold argument")
        content = source[start + len(TEXTBF):stop - 1].removeprefix(r"\boldmath")
        pieces.append(unwrap_bold(content))
        source = source[stop:]
    pieces.append(source)
    return "".join(pieces)


def bold(value):
    math_weight = r"\boldmath" if r"\(" in value or r"\ensuremath" in value else ""
    return TEXTBF + math_weight + value + "}"


def decimal(value):
    return Decimal(value.replace(r"\ensuremath{-}", "-").replace(r"\ensuremath{+}", "+"))


def outside(low, high, margin):
    return low > margin or high < -margin


def interval(cell):
    parsed = INTERVAL.match(cell)
    if parsed is None:
        raise ValueError(f"Expected a point estimate and interval: {cell}")
    return parsed


def note(source, table_id):
    if NOTES[table_id] in source:
        return source
    if table_id == "S2":
        anchor = "MAE uses normalized RGB"
        if source.count(anchor) != 1:
            raise ValueError("Cannot locate Table S2 reading note")
        return source.replace(anchor, NOTES[table_id] + " " + anchor)
    anchor = r"}\label{table:" + table_id + "}"
    if source.count(anchor) != 1:
        raise ValueError(f"Cannot locate caption end for Table {table_id}")
    return source.replace(anchor, " " + NOTES[table_id] + anchor)


def minima(rows, groups, columns, absolute=()):
    winners = {}
    for group in groups:
        for col in columns:
            values = {i: decimal(rows[i][col]) for i in group}
            if col in absolute:
                values = {i: abs(value) for i, value in values.items()}
            best = min(values.values())
            for i, value in values.items():
                if value == best:
                    winners[i, col] = rows[i][col]
    return winners


def row_groups(rows):
    groups = {}
    for i, row in enumerate(rows):
        groups.setdefault(row[0], []).append(i)
    return groups.values()


def add_interval_highlights(rows, highlights, columns):
    for i, row in enumerate(rows):
        for col, margin in columns.items():
            if row[col] == "—":
                continue
            parsed = interval(row[col])
            if outside(decimal(parsed["low"]), decimal(parsed["high"]), margin):
                highlights[i, col] = parsed["estimate"]


def style_main(source, table_id):
    before, _, rest = source.partition("\\midrule\n")
    body, _, after = rest.partition("\\bottomrule\n")
    if not body or not after:
        raise ValueError(f"Cannot locate data rows of Table {table_id}")
    rows = []
    for line in body.splitlines():
        if line == r"\midrule":
            continue
        if not line.endswith(r" \\"):
            raise ValueError(f"Invalid row in Table {table_id}: {line}")
        rows.append(unwrap_bold(line[:-3]).split(" & "))
    highlights = {}
    rules = set()
    if table_id == "1":
        highlights = minima(rows, row_groups(rows), range(2, 7))
    elif table_id == "2":
        add_interval_highlights(rows, highlights, {3: MAE, 4: LPIPS})
    elif table_id == "3":
        add_interval_highlights(rows, highlights, {3: MAE, 4: MAE})
        rules = {i for i, row in enumerate(rows) if row[0] == "Overall paired works"}
    elif table_id == "4":
        highlights = minima(rows, row_groups(rows), (2, 3, 4), absolute=(4,))
        add_interval_highlights(rows, highlights, {5: MAE})
    elif table_id == "5":
        for i, row in enumerate(rows):
            if i > 0 and not row[0].startswith("—"):
                rules.add(i)
            if row[0].endswith("(safety checker on)"):
                highlights[i, 2] = row[2]
    elif table_id == "6":
        for row in rows:
            lama, *others = (decimal(cell) for cell in row[3:7])
            if lama >= min(others):
                raise ValueError("Table 6 note requires LaMa to be the sole minimum in every row")
    elif table_id == "7":
        exceptions = []
        for row in rows:
            mat, paint, sdxl = (interval(cell) for cell in row[2:5])
            if not -MAE <= decimal(mat["low"]) <= decimal(mat["high"]) <= MAE:
                raise ValueError("Table 7 MAT interval outside the practical margin")
            if not decimal(sdxl["low"]) > MAE:
                raise ValueError("Table 7 SDXL interval does not clear the practical margin")
            if decimal(paint["low"]) <= MAE:
                if not decimal(paint["low"]) < MAE < decimal(paint["high"]):
                    raise ValueError("Table 7 PowerPaint exception does not cross the margin")
                exceptions.append(tuple(row[:2]))
        if exceptions != [("Cleveland", "Watercolor on paper")]:
            raise ValueError(f"Unexpected Table 7 PowerPaint exceptions: {exceptions}")

    log = []
    styled = []
    for i, row in enumerate(rows):
        if i in rules:
            styled.append(r"\midrule")
        for col, cell in enumerate(row):
            if (i, col) in highlights:
                point = highlights[i, col]
                if not cell.startswith(point):
                    raise ValueError(f"Emphasis is not at the start of a numeric cell: {cell}")
                log.append(f"row {i + 1}, col {col + 1} | {row[0]} | {point}")
                row[col] = bold(point) + cell[len(point):]
        styled.append(" & ".join(row) + r" \\")
    result = before + "\\midrule\n" + "\n".join(styled) + "\n\\bottomrule\n" + after
    return note(result, table_id), log


def style_s2(source, csv_file):
    before, _, rest = source.partition("\\endfoot\n")
    body, _, after = rest.partition("\\end{longtable}\n")
    if not body or not after:
        raise ValueError("Cannot locate Table S2 data rows")
    # Panel headers are structural rows, so only unwrap ordinary data rows.
    body = "".join(line if line.startswith(r"\multicolumn") else unwrap_bold(line)
                   for line in body.splitlines(keepends=True))
    with csv_file.open(encoding="utf-8", newline="") as stream:
        mae_rows = [row for row in csv.DictReader(stream) if row["metric"] == "mae"]
    matches = list(S2_MAE.finditer(body))
    if len(matches) != len(mae_rows):
        raise ValueError("Table S2 MAE row count differs from CSV")
    log = []
    chunks = []
    offset = 0
    for matched, row in zip(matches, mae_rows):
        n = sum(map(int, re.findall(r"\d+", matched["n"])))
        compare = (str(n), matched["estimate"], matched["low"], matched["high"])
        if compare != tuple(row[key] for key in ("n_works", "estimate", "ci_low", "ci_high")):
            raise ValueError(f"Table S2 and CSV disagree for {row['comparison_id']}")
        beyond = outside(decimal(row["ci_low"]), decimal(row["ci_high"]), MAE)
        filled = beyond and row["figure_s1"] == "yes"
        if beyond != filled:
            raise ValueError(f"An interval outside the margin is absent from Figure S1: {row['comparison_id']}")
        if filled:
            chunks.extend([body[offset:matched.start("point")], bold(matched["point"])])
            offset = matched.end("point")
            log.append(f"{row['table_panel']} | {row['comparison_id']} | {row['estimate']}")
    chunks.append(body[offset:])
    result = before + "\\endfoot\n" + "".join(chunks) + "\\end{longtable}\n" + after
    return note(result, "S2"), log


def normalize(source, table_id):
    cleaned = unwrap_bold(source).replace(" " + NOTES[table_id], "").replace(NOTES[table_id] + " ", "")
    return re.sub(r"(?m)^\\midrule\n", "", cleaned)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="apply expected emphasis; default checks")
    parser.add_argument("--baseline-dir", type=Path, help="compare text against these original TeX tables")
    args = parser.parse_args()
    results = []
    for table_id in (*map(str, range(1, 8)), "S2"):
        path = HERE / f"Table{table_id}.tex"
        source = path.read_text(encoding="utf-8")
        if table_id == "S2":
            expected, log = style_s2(source, HERE.parent / "figdata/protocol_effects.csv")
        else:
            expected, log = style_main(source, table_id)
        baseline = (args.baseline_dir / path.name).read_text(encoding="utf-8") if args.baseline_dir else source
        if normalize(expected, table_id) != normalize(baseline, table_id):
            raise ValueError(f"Text, rows or values changed in {path.name}")
        if not args.apply and expected != source:
            raise ValueError(f"Unexpected emphasis in {path.name}")
        results.append((path, expected, log))
    for path, expected, log in results:
        if args.apply and path.read_text(encoding="utf-8") != expected:
            path.write_text(expected, encoding="utf-8", newline="\n")
        print(f"{path.stem}: {len(log)} highlighted data cells")
        for entry in log:
            print("  " + entry)


if __name__ == "__main__":
    main()
