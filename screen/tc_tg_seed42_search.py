"""Search the seed-42 NumPy stream for Total_Cholesterol_mmol_L and Triglycerides_mmol_L.

A column made as mean + SD * draw (or a + b * other columns + c * draw) from a stretch of the stream
correlates (or fits) almost perfectly with that stretch. This prints the best value found for each
search; a match would give |r| or R^2 close to 1.

A. Per group (rows 1-100, rows 101-150): correlation with seed-42 standard normals at stream
   positions 0-19,999 (counted from the seed).
B. From the state after replay.py's draws (1,500 normals and six shuffles), skipping 0 or 1
   32-bit words: per-group correlation with the next 6,000 normals and the next 6,000 uniforms.
C. Same state: all 150 rows regressed on the twelve other numeric columns (and Outcome) plus a
   150-long stretch of normals or uniforms, start positions 0-2,999.
Run from the repository root:  python screen/tc_tg_seed42_search.py
"""

import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(ROOT / "supplementary_table_s1.csv", newline="")))
fail = np.array([r["Outcome"] == "1" for r in rows])
TARGETS = ["Total_Cholesterol_mmol_L", "Triglycerides_mmol_L"]
OTHER = ["Maternal_Age_yrs", "Gestational_Age_wks", "BMI_kg_m2", "PCOS_Duration_yrs", "Testosterone_ng_mL",
         "Fasting_Insulin_uIU_mL", "Fasting_Glucose_mmol_L", "D_dimer_mg_L", "Factor_VIII_percent",
         "SAS_score", "HOMA_IR", "Outcome"]


def col(c):
    return np.array([float(r[c]) for r in rows])


TOP = []


def best_corr(y, z):
    n = len(y)
    yc = (y - y.mean()) / y.std()
    best = (0, 0.0)
    for off in range(len(z) - n):
        w = z[off:off + n]
        r = float(np.mean(yc * (w - w.mean())) / w.std())
        if abs(r) > abs(best[1]):
            best = (off, r)
    TOP.append(abs(best[1]))
    return best


def state_after_replay():
    rs = np.random.RandomState(42)
    rs.standard_normal(1000)
    rs.standard_normal(500)
    for k_s, k_f in ((75, 43), (68, 32), (14, 28)):
        rs.permutation(np.array([1] * k_s + [0] * (100 - k_s)))
        rs.permutation(np.array([1] * k_f + [0] * (50 - k_f)))
    return rs.get_state()


print("A. seed-42 normals from the seed, positions 0-19,999")
z = np.random.RandomState(42).standard_normal(20000)
for c in TARGETS:
    y = col(c)
    for name, m in (("rows 1-100", ~fail), ("rows 101-150", fail)):
        off, r = best_corr(y[m], z)
        print(f"   {c:26s} {name:13s} best |r| {abs(r):.3f} at position {off}")

st = state_after_replay()
X = np.c_[np.ones(150), np.column_stack([col(c) for c in OTHER])]
for skip in (0, 1):
    streams = {}
    for kind in ("normal", "uniform"):
        rs = np.random.RandomState()
        rs.set_state(st)
        if skip:
            rs.randint(0, 2 ** 32, size=skip, dtype=np.uint64)
        streams[kind] = rs.standard_normal(6000) if kind == "normal" else rs.random_sample(6000)
    print(f"B. after replay.py's draws, {skip} word(s) skipped: per-group correlation, positions 0-5,999")
    for kind, s in streams.items():
        for c in TARGETS:
            y = col(c)
            for name, m in (("rows 1-100", ~fail), ("rows 101-150", fail)):
                off, r = best_corr(y[m], s)
                print(f"   {kind:8s} {c:26s} {name:13s} best |r| {abs(r):.3f} at position {off}")
    print(f"C. after replay.py's draws, {skip} word(s) skipped: other columns + one draw per row, start 0-2,999")
    for kind, s in streams.items():
        for c in TARGETS:
            y = col(c)
            best = (0, 0.0)
            for off in range(3000):
                A = np.c_[X, s[off:off + 150]]
                b = np.linalg.lstsq(A, y, rcond=None)[0]
                r2 = 1 - np.var(y - A @ b) / np.var(y)
                if r2 > best[1]:
                    best = (off, r2)
            TOP.append(best[1])
            print(f"   {kind:8s} {c:26s} best R^2 {best[1]:.3f} at start {best[0]}")
print(f"Largest |r| or R^2 over all searches: {max(TOP):.3f}"
      + (" (no recipe found for either column)" if max(TOP) < 0.9 else " (inspect this hit)"))
