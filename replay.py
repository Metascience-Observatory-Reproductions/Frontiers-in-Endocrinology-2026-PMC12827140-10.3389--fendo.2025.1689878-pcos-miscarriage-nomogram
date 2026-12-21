"""Regenerate Supplementary Table S1 of Ma & Zhou (Front. Endocrinol. 2025, doi 10.3389/fendo.2025.1689878)
from NumPy's legacy RandomState seeded with 42, and compare every cell with the published file.

Reads  supplementary_table_s1.csv  (transcription of the supplementary file Table1.docx)
Writes compare.csv                 (published, generated and diff for every compared cell)
Exits 1 if any compared cell differs from the published value at its printed precision.

Not compared: Total_Cholesterol_mmol_L and Triglycerides_mmol_L (no generator recipe found;
see README, "Not explained").
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# Order in which the program draws the ten continuous columns, with the mean and SD of each
# group (successful n=100 first, then failed n=50). The means and SDs are the ones printed in the
# article's Table 1. Lower and upper bounds: values outside are printed at the bound.
CONTINUOUS = [
    # column                    mean_s  sd_s   mean_f  sd_f   low    high   decimals
    ("Maternal_Age_yrs",        30.62,  6.57,  30.53,  6.71,  18.0,  None,  2),
    ("Gestational_Age_wks",     7.54,   1.85,  7.42,   1.94,  4.0,   12.0,  2),
    ("BMI_kg_m2",               24.1,   3.2,   25.8,   3.5,   16.0,  None,  2),
    ("PCOS_Duration_yrs",       4.25,   1.56,  4.12,   1.51,  0.5,   None,  2),
    ("Testosterone_ng_mL",      31.03,  11.54, 58.75,  12.33, None,  None,  2),
    ("Fasting_Insulin_uIU_mL",  8.59,   2.16,  12.01,  2.81,  None,  None,  2),
    ("Fasting_Glucose_mmol_L",  5.38,   0.36,  5.87,   0.75,  None,  None,  3),
    ("Factor_VIII_percent",     72.25,  9.43,  76.81,  8.62,  None,  None,  2),
    ("SAS_score",               34.0,   6.0,   46.0,   7.0,   None,  None,  1),
    ("D_dimer_mg_L",            0.14,   0.04,  0.15,   0.05,  0.05,  None,  3),
]
# Shuffled yes/no columns: number of "yes" in the successful and failed group (Table 1 counts).
SHUFFLED = [("Primipara", "1", "0", 75, 43),
            ("Folic_Acid_Use", "Y", "N", 68, 32),
            ("Insulin_Resistance_flag", "Y", "N", 14, 28)]
# Rank flags: the k highest values of a column in each group are "Y" (Table 1 counts).
RANKED = [("Obesity_flag", "BMI_kg_m2", 33, 30),
          ("SAS_ge_40_flag", "SAS_score", 37, 34)]
GROUPS = [("successful", 100), ("failed", 50)]


def generate():
    rs = np.random.RandomState(42)
    raw, out = {}, {}
    # Draws 0-999: successful group, ten columns of 100; draws 1000-1499: failed group, 50 each.
    for g, (_, n) in enumerate(GROUPS):
        for col, ms, ss, mf, sf, lo, hi, _ in CONTINUOUS:
            mean, sd = (ms, ss) if g == 0 else (mf, sf)
            raw.setdefault(col, []).append(rs.normal(mean, sd, n))
    for col, *_, lo, hi, _ in CONTINUOUS:
        raw[col] = np.concatenate(raw[col])
        v = raw[col].copy()
        if lo is not None:
            v = np.maximum(v, lo)
        if hi is not None:
            v = np.minimum(v, hi)
        out[col] = v
    # Shuffles, in column order, successful then failed group.
    for col, yes, no, k_s, k_f in SHUFFLED:
        parts = []
        for (_, n), k in zip(GROUPS, (k_s, k_f)):
            parts.append(rs.permutation(np.array([yes] * k + [no] * (n - k))))
        out[col] = np.concatenate(parts)
    # HOMA-IR from the unrounded insulin and glucose.
    out["HOMA_IR"] = out["Fasting_Insulin_uIU_mL"] * out["Fasting_Glucose_mmol_L"] / 22.5
    # Rank flags within each group.
    for col, src, k_s, k_f in RANKED:
        flag = np.array(["N"] * 150, dtype=object)
        start = 0
        for (_, n), k in zip(GROUPS, (k_s, k_f)):
            vals = out[src][start:start + n]
            top = np.argsort(-vals, kind="stable")[:k]
            flag[start + top] = "Y"
            start += n
        out[col] = flag
    return raw, out


def main():
    with open(HERE / "supplementary_table_s1.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 150
    raw, gen = generate()
    decimals = {c[0]: c[7] for c in CONTINUOUS}
    decimals["HOMA_IR"] = 2
    bounds = {c[0]: (c[5], c[6]) for c in CONTINUOUS}
    numeric = [c[0] for c in CONTINUOUS] + ["HOMA_IR"]
    categorical = [c[0] for c in SHUFFLED] + [c[0] for c in RANKED]

    header = ["row", "ID", "Outcome"]
    for c in numeric + categorical:
        header += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
    header.append("held_at_bound")
    out_rows, n_ok, n_all, n_bound, bad = [], 0, 0, 0, []
    per_col = {c: 0 for c in numeric + categorical}
    for i, r in enumerate(rows):
        rec = [i + 1, r["ID"], r["Outcome"]]
        notes = []
        for c in numeric:
            pub = float(r[c])
            g = float(gen[c][i])
            ok = abs(pub - g) <= 0.5 * 10 ** -decimals[c] + 1e-9
            d = pub - g
            rec += [r[c], repr(g), "0" if d == 0 else f"{d:.2e}"]
            if c in bounds and raw[c][i] != gen[c][i]:
                notes.append(f"{c}: draw {float(raw[c][i])!r} printed at bound {float(gen[c][i])!r}")
                n_bound += 1
            n_all += 1
            n_ok += ok
            per_col[c] += ok
            if not ok:
                bad.append((i + 1, c, r[c], g))
        for c in categorical:
            ok = r[c] == gen[c][i]
            rec += [r[c], gen[c][i], ""]
            n_all += 1
            n_ok += ok
            per_col[c] += ok
            if not ok:
                bad.append((i + 1, c, r[c], gen[c][i]))
        rec.append("; ".join(notes))
        out_rows.append(rec)
    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(out_rows)

    print("Supplementary Table S1, 150 rows; NumPy RandomState(42)")
    for c in numeric + categorical:
        print(f"  {c:26s} {per_col[c]:3d} of 150")
    print(f"  ({n_bound} continuous cells are draws outside the column's bounds, printed at the bound)")
    for b in bad[:20]:
        print("  MISMATCH row %s %s: published %s, generated %r" % b)
    print(f"{n_ok} of {n_all} compared cells reproduced.")
    sys.exit(0 if n_ok == n_all else 1)


if __name__ == "__main__":
    main()
