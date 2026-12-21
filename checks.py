"""Consistency checks on Supplementary Table S1 that need no random-number generator.

Compares the file with the article's Table 1, its Methods definitions, Figure 2 and the AUC range
given in the Results. The printed article values below are typed from the article XML
(Table 1, the Methods, the Figure 2 and Figure 3 descriptions and the Results text).
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "supplementary_table_s1.csv", newline="")))
fail = np.array([r["Outcome"] == "1" for r in rows])


def col(c):
    return np.array([float(r[c]) for r in rows])


def yes(c):
    return np.array([r[c] in ("1", "Y") for r in rows])


n_obs = 0


def obs(title):
    global n_obs
    n_obs += 1
    print(f"\n{n_obs}. {title}")


# Article Table 1: (mean, SD) successful, (mean, SD) failed, printed P
TABLE1_CONT = {
    "Maternal_Age_yrs": ("Maternal Age (years)", 30.62, 6.57, 30.53, 6.71, "0.939"),
    "Gestational_Age_wks": ("Gestational Age (weeks)", 7.54, 1.85, 7.42, 1.94, "0.714"),
    "PCOS_Duration_yrs": ("PCOS disease course(years)", 4.25, 1.56, 4.12, 1.51, "0.628"),
    "Testosterone_ng_mL": ("T(ng/mL)", 31.03, 11.54, 58.75, 12.33, "0.000"),
    "Fasting_Insulin_uIU_mL": ("FINS (μIU/mL)", 8.59, 2.16, 12.01, 2.81, "0.000"),
    "Fasting_Glucose_mmol_L": ("FPG (mmol/L)", 5.38, 0.36, 5.87, 0.75, "0.000"),
    "Total_Cholesterol_mmol_L": ("TC (mmol/L)", 5.21, 0.41, 5.27, 0.43, "0.407"),
    "Triglycerides_mmol_L": ("TG (mmol/L)", 1.37, 0.28, 1.41, 0.31, "0.428"),
    "D_dimer_mg_L": ("D-D (mg/L)", 0.14, 0.04, 0.15, 0.05, "0.187"),
    "Factor_VIII_percent": ("fVIII (%)", 72.25, 9.43, 76.81, 8.62, "0.005"),
}
# Article Table 1 counts: successful, failed, printed P
TABLE1_COUNT = {
    "Primipara": ("Primipara", 75, 43, "0.121"),
    "Folic_Acid_Use": ("Folic acid supplement", 68, 32, "0.624"),
    "Insulin_Resistance_flag": ("IR (n)", 14, 28, "0.000"),
    "Obesity_flag": ("Obesity ≥25", 33, 30, "0.002"),
    "SAS_ge_40_flag": ("SAS ≥40", 37, 34, "0.000"),
}

obs("Group sizes")
print(f"   successful (Outcome 0): {(~fail).sum()}, failed (Outcome 1): {fail.sum()}; Table 1: 100 and 50")

obs("Table 1 continuous rows recomputed from the file (mean ± SD, Welch and Student t-test P)")
print(f"   {'Table 1 row':28s} {'printed succ.':>15s} {'file succ.':>15s} {'printed fail.':>15s} {'file fail.':>15s}  P printed / Student / Welch")
for c, (name, ms, ss, mf, sf, p) in TABLE1_CONT.items():
    x = col(c)
    a, b = x[~fail], x[fail]
    ps = stats.ttest_ind(a, b).pvalue
    pw = stats.ttest_ind(a, b, equal_var=False).pvalue
    print(f"   {name:28s} {ms:7.2f} ± {ss:5.2f} {a.mean():7.2f} ± {a.std(ddof=1):5.2f} "
          f"{mf:7.2f} ± {sf:5.2f} {b.mean():7.2f} ± {b.std(ddof=1):5.2f}  {p} / {ps:.3f} / {pw:.3f}")
print("   For the matched columns, the printed means and SDs are the generator's parameters (replay.py);")
print("   the file's own sample means and SDs differ from them by sampling variation.")
n_exact = 0
for c, (name, ms, ss, mf, sf, p) in TABLE1_CONT.items():
    x = col(c)
    for v, ref in ((x[~fail].mean(), ms), (x[~fail].std(ddof=1), ss), (x[fail].mean(), mf), (x[fail].std(ddof=1), sf)):
        n_exact += round(v, 2) == ref
print(f"   Printed mean or SD equal to the file's value at 2 decimals: {n_exact} of {4 * len(TABLE1_CONT)}")

obs("Table 1 P values recomputed from the printed means and SDs alone (n = 100 and 50)")
for c, (name, ms, ss, mf, sf, p) in TABLE1_CONT.items():
    ps = stats.ttest_ind_from_stats(ms, ss, 100, mf, sf, 50).pvalue
    pw = stats.ttest_ind_from_stats(ms, ss, 100, mf, sf, 50, equal_var=False).pvalue
    print(f"   {name:28s} printed P {p}   Student {ps:.3f}   Welch {pw:.3f}")

obs("SAS score: Table 1 gives only counts <40 / ≥40; file's SAS mean ± SD by group")
x = col("SAS_score")
print(f"   successful {x[~fail].mean():.2f} ± {x[~fail].std(ddof=1):.2f}, failed {x[fail].mean():.2f} ± {x[fail].std(ddof=1):.2f}")

obs("Table 1 count rows: file flag columns, and the same flag computed from the file's own values")
pairs = {"Insulin_Resistance_flag": ("HOMA_IR", 2.77, "HOMA-IR ≥ 2.77 (Methods definition)"),
         "Obesity_flag": ("BMI_kg_m2", 25.0, "BMI ≥ 25 (Methods definition)"),
         "SAS_ge_40_flag": ("SAS_score", 40.0, "SAS ≥ 40")}
for c, (name, ks, kf, p) in TABLE1_COUNT.items():
    f = yes(c)
    s, t = f[~fail].sum(), f[fail].sum()
    tab = np.array([[s, 100 - s], [t, 50 - t]])
    py = stats.chi2_contingency(tab, correction=True)[1]
    pn = stats.chi2_contingency(tab, correction=False)[1]
    print(f"   {name:22s} Table 1 {ks:3d} / {kf:2d}   file column {s:3d} / {t:2d}   P printed {p}, chi2 Yates {py:.3f}, no correction {pn:.3f}")
    if c in pairs:
        src, thr, label = pairs[c]
        v = col(src) >= thr
        agree = (v == f).sum()
        print(f"   {'':22s} {label}: {v[~fail].sum()} / {v[fail].sum()}; agrees with the flag column in {agree} of 150 rows")

obs("Obesity and SAS flags are the highest values in each group, not the threshold")
for c, src, thr in (("Obesity_flag", "BMI_kg_m2", 25), ("SAS_ge_40_flag", "SAS_score", 40)):
    f, x = yes(c), col(src)
    for g, m in (("successful", ~fail), ("failed", fail)):
        print(f"   {c} {g}: lowest {src} flagged Y {x[m & f].min()}, highest flagged N {x[m & ~f].max()} (threshold {thr})")

obs("Insulin_Resistance_flag against HOMA-IR in the file")
h, f = col("HOMA_IR"), yes("Insulin_Resistance_flag")
print(f"   HOMA-IR of rows flagged Y: {h[f].min()} to {h[f].max()}; rows flagged N: {h[~f].min()} to {h[~f].max()}")
print(f"   Rows flagged Y with HOMA-IR < 2.77: {(f & (h < 2.77)).sum()}; flagged N with HOMA-IR ≥ 2.77: {(~f & (h >= 2.77)).sum()}")

obs("HOMA-IR = FINS × FPG / 22.5 from the printed FINS and FPG")
calc = col("Fasting_Insulin_uIU_mL") * col("Fasting_Glucose_mmol_L") / 22.5
d = np.abs(np.round(calc, 2) - h)
print(f"   equal at 2 decimals in {(d < 1e-9).sum()} of 150 rows; the others differ by {sorted(set(float(v) for v in np.round(d[d > 1e-9], 2)))}")
print("   (replay.py reproduces all 150 from the unrounded generated FINS and FPG)")

obs("Values held at a bound")
for c, lo, hi in (("Maternal_Age_yrs", 18, None), ("Gestational_Age_wks", 4, 12), ("BMI_kg_m2", 16, None),
                  ("PCOS_Duration_yrs", 0.5, None), ("D_dimer_mg_L", 0.05, None)):
    x = col(c)
    n_lo = (x == lo).sum()
    n_hi = (x == hi).sum() if hi is not None else 0
    print(f"   {c}: {n_lo} rows equal to the minimum {lo}" + (f", {n_hi} equal to the maximum {hi}" if hi else "")
          + f"; next lowest value {np.sort(x[x > lo])[0]}")

obs("Logistic regression of Outcome on testosterone, fasting insulin and fasting glucose (Figure 2)")
X = np.c_[np.ones(150), col("Testosterone_ng_mL"), col("Fasting_Insulin_uIU_mL"), col("Fasting_Glucose_mmol_L")]
y = fail.astype(float)
beta = np.zeros(4)
for _ in range(100):
    p = 1 / (1 + np.exp(-X @ beta))
    W = p * (1 - p)
    step = np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (y - p))
    beta += step
    if np.abs(step).max() < 1e-12:
        break
p = 1 / (1 + np.exp(-X @ beta))
cov = np.linalg.inv(X.T @ (X * (p * (1 - p))[:, None]))
se = np.sqrt(np.diag(cov))
fig2 = {"Testosterone": (1.235, "1.148–1.328", "0.001", 39.93),
        "Fasting insulin": (1.780, "1.458–2.173", "0.001", 9.63),
        "Fasting glucose": (5.854, "2.660–12.884", "0.031", 5.54)}
for j, (name, (orp, cip, pp, mp)) in enumerate(fig2.items(), start=1):
    o = np.exp(beta[j])
    lo, hi = np.exp(beta[j] - 1.959964 * se[j]), np.exp(beta[j] + 1.959964 * se[j])
    pv = 2 * stats.norm.sf(abs(beta[j] / se[j]))
    print(f"   {name:16s} Figure 2: OR {orp} ({cip}), P {pp}, mean {mp}   file: OR {o:.3f} ({lo:.3f}–{hi:.3f}), P {pv:.2g}, mean {X[:, j].mean():.2f}")

obs("AUC of each predictor and of the three-predictor model (Results: 'AUC ranging from 0.635 to 0.955')")


def auc(score):
    return stats.mannwhitneyu(score[fail], score[~fail]).statistic / (fail.sum() * (~fail).sum())


for name, s in (("Testosterone", X[:, 1]), ("Fasting insulin", X[:, 2]), ("Fasting glucose", X[:, 3]), ("Model", X @ beta)):
    print(f"   {name:16s} AUC {auc(s):.3f}")

obs("Testosterone scale")
t = col("Testosterone_ng_mL")
print(f"   File testosterone ranges {t.min()} to {t.max()} ng/mL; the Figure 3 nomogram description gives 'Testosterone in ng/mL (0.1 to 1.5)'")

print(f"\n{n_obs} observations.")
