# Reproducing data in "Predictors of miscarriage in polycystic ovary syndrome patients with threatened abortion: development and validation of a nomogram model" with a random number generator

**Summary**

- Supplementary Table S1 lists 150 patients. Sixteen of its eighteen data columns are reproduced
  exactly, all **2,400 cells**, by one short NumPy program seeded with `np.random.seed(42)`.
- The ten continuous columns are `np.random.normal(mean, SD, n)` draws, in column order, first
  for the 100 patients of the successful group and then for the 50 of the failed group. For
  eight of them the mean and SD are those printed for that group in the article's Table 1; for BMI
  and SAS score, Table 1 prints only counts. Five yes/no columns are
  shuffles or rankings that give exactly Table 1's counts. HOMA-IR is computed from the generated
  insulin and glucose.
- The paper presents the file as "Detailed individual-level data used for model development"
  (Results), for patients "consecutively enrolled" at Wenzhou People's Hospital (Methods).
- Table 1 does not describe the file: its P values follow from its own means and SDs, the file's
  cholesterol means are 0.7–1.0 mmol/L and its triglyceride means 0.2–0.3 mmol/L lower than printed, and
  its insulin-resistance flag does not follow the HOMA-IR ≥ 2.77 definition in the Methods.

**Paper.** Luhang Ma, Qingdiao Zhou. "Predictors of miscarriage in polycystic ovary syndrome
patients with threatened abortion: development and validation of a nomogram model." *Frontiers in
Endocrinology* 16: 1689878, published 9 January 2026.
[doi:10.3389/fendo.2025.1689878](https://doi.org/10.3389/fendo.2025.1689878) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12827140).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.3389/fendo.2025.1689878](https://doi.org/10.3389/fendo.2025.1689878) and download its
   Supplementary Material file `Table1.docx` (also on
   [Europe PMC](https://europepmc.org/article/PMC/PMC12827140), "Supplementary materials"). The file
   holds one Word table titled "Supplementary Table S1", 150 patient rows (ID 001–150) and 20
   columns. `supplementary_table_s1.csv` in this repository is a transcription of that whole table,
   with its own column names, so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Endocrinology-2026-PMC12827140-10.3389--fendo.2025.1689878-pcos-miscarriage-nomogram.git
   cd Frontiers-in-Endocrinology-2026-PMC12827140-10.3389--fendo.2025.1689878-pcos-miscarriage-nomogram
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (what `np.random.seed` and `np.random.normal`
   use), whose stream has not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Table S1, 150 rows; NumPy RandomState(42)
     Maternal_Age_yrs           150 of 150
     Gestational_Age_wks        150 of 150
     BMI_kg_m2                  150 of 150
     PCOS_Duration_yrs          150 of 150
     Testosterone_ng_mL         150 of 150
     Fasting_Insulin_uIU_mL     150 of 150
     Fasting_Glucose_mmol_L     150 of 150
     Factor_VIII_percent        150 of 150
     SAS_score                  150 of 150
     D_dimer_mg_L               150 of 150
     HOMA_IR                    150 of 150
     Primipara                  150 of 150
     Folic_Acid_Use             150 of 150
     Insulin_Resistance_flag    150 of 150
     Obesity_flag               150 of 150
     SAS_ge_40_flag             150 of 150
     (12 continuous cells are draws outside the column's bounds, printed at the bound)
   2400 of 2400 compared cells reproduced.
   ```
   Success is the last line `2400 of 2400 compared cells reproduced.` and exit status 0. The script
   writes `compare.csv`, with the published value, the generated value and their difference for
   every compared cell.
5. **Check it by hand, without this repository's code.** In a plain Python session:
   ```python
   import numpy as np
   rs = np.random.RandomState(42)
   age = rs.normal(30.62, 6.57, 100)    # Maternal_Age_yrs, successful group
   ga = rs.normal(7.54, 1.85, 100)      # Gestational_Age_wks, successful group
   print(np.round(age[:4], 2))
   print(np.round(ga[:4], 2))
   ```
   prints
   ```
   [33.88 29.71 34.88 40.63]
   [4.92 6.76 6.91 6.06]
   ```
   These are the published `Maternal_Age_yrs` of patients 001, 002, 003 and 004 (33.88, 29.71,
   34.88, 40.63) and their `Gestational_Age_wks` (4.92, 6.76, 6.91, 6.06). 30.62 ± 6.57 and
   7.54 ± 1.85 are the successful group's maternal age and gestational age in Table 1.

## Dataset

Table S1 is titled, in the file, "Supplementary Table S1. Raw de-identified dataset including
baseline demographic, clinical, laboratory, and psychological parameters for all 150
participants." Its note reads "Continuous variables are presented as raw observed values at
enrollment." The columns are `ID`, `Outcome` (0 for the 100 successful, 1 for the 50 failed
pregnancies), ten continuous measurements, `HOMA_IR`, `Total_Cholesterol_mmol_L`,
`Triglycerides_mmol_L` and five yes/no columns.

What the article says about these values:

- Results: "Detailed individual-level data used for model development are provided in
  Supplementary Table S1, which lists all collected variables for each participant (de-identified)."
- Methods, Study design and participants: "This retrospective cohort study was conducted at
  Wenzhou People’s Hospital from May 2020 to June 2023." and "A total of 150 PCOS patients
  diagnosed with threatened abortion were consecutively enrolled."
- Methods, Data collection: "Trained research nurses collected data using standardized electronic
  case report forms." Laboratory values were measured "in the hospital’s CAP-accredited core
  laboratory".
- Data availability statement: "The original contributions presented in the study are included in
  the article/Supplementary Material."

The only random procedures the article names are "bootstrap resampling with 1000 repetitions" for
internal validation and, in a sensitivity analysis, "multiple imputation (20 iterations) for missing
data <5%". It does not say that any values were simulated.

## Finding

This program writes Table S1, every column except cholesterol and triglycerides, exactly as
published:

```python
import numpy as np

np.random.seed(42)

# Successful pregnancy maintenance group, 100 patients (draws 0-999)
age_s = np.random.normal(30.62, 6.57, 100)
ga_s = np.random.normal(7.54, 1.85, 100)
bmi_s = np.random.normal(24.1, 3.2, 100)
pcos_s = np.random.normal(4.25, 1.56, 100)
t_s = np.random.normal(31.03, 11.54, 100)
fins_s = np.random.normal(8.59, 2.16, 100)
fpg_s = np.random.normal(5.38, 0.36, 100)
fviii_s = np.random.normal(72.25, 9.43, 100)
sas_s = np.random.normal(34, 6, 100)
dd_s = np.random.normal(0.14, 0.04, 100)

# Failed pregnancy maintenance group, 50 patients (draws 1000-1499)
age_f = np.random.normal(30.53, 6.71, 50)
ga_f = np.random.normal(7.42, 1.94, 50)
bmi_f = np.random.normal(25.8, 3.5, 50)
pcos_f = np.random.normal(4.12, 1.51, 50)
t_f = np.random.normal(58.75, 12.33, 50)
fins_f = np.random.normal(12.01, 2.81, 50)
fpg_f = np.random.normal(5.87, 0.75, 50)
fviii_f = np.random.normal(76.81, 8.62, 50)
sas_f = np.random.normal(46, 7, 50)
dd_f = np.random.normal(0.15, 0.05, 50)

# Join the groups (rows 001-100 successful, 101-150 failed) and hold values at their bounds
outcome = np.array([0] * 100 + [1] * 50)
age = np.maximum(np.concatenate([age_s, age_f]), 18)
ga = np.clip(np.concatenate([ga_s, ga_f]), 4, 12)
bmi = np.maximum(np.concatenate([bmi_s, bmi_f]), 16)
pcos = np.maximum(np.concatenate([pcos_s, pcos_f]), 0.5)
t = np.concatenate([t_s, t_f])
fins = np.concatenate([fins_s, fins_f])
fpg = np.concatenate([fpg_s, fpg_f])
fviii = np.concatenate([fviii_s, fviii_f])
sas = np.concatenate([sas_s, sas_f])
dd = np.maximum(np.concatenate([dd_s, dd_f]), 0.05)

# Yes/no columns: the Table 1 count of "yes" in each group, shuffled
primipara = np.concatenate([np.random.permutation([1] * 75 + [0] * 25),
                            np.random.permutation([1] * 43 + [0] * 7)])
folic = np.concatenate([np.random.permutation(["Y"] * 68 + ["N"] * 32),
                        np.random.permutation(["Y"] * 32 + ["N"] * 18)])
ir_flag = np.concatenate([np.random.permutation(["Y"] * 14 + ["N"] * 86),
                          np.random.permutation(["Y"] * 28 + ["N"] * 22)])

# HOMA-IR from the unrounded insulin and glucose
homa = fins * fpg / 22.5

# Obesity flag: the 33 (successful) and 30 (failed) highest BMIs are "Y"
obesity = np.array(["N"] * 150)
obesity[np.argsort(-bmi[:100])[:33]] = "Y"
obesity[100 + np.argsort(-bmi[100:])[:30]] = "Y"

# SAS >= 40 flag: the 37 (successful) and 34 (failed) highest SAS scores are "Y"
sas_flag = np.array(["N"] * 150)
sas_flag[np.argsort(-sas[:100])[:37]] = "Y"
sas_flag[100 + np.argsort(-sas[100:])[:34]] = "Y"

# Write the table, rounded as printed (cholesterol and triglycerides are not reproduced)
print("ID,Outcome,Maternal_Age_yrs,Gestational_Age_wks,BMI_kg_m2,Primipara,PCOS_Duration_yrs,"
      "Folic_Acid_Use,Testosterone_ng_mL,Fasting_Insulin_uIU_mL,Fasting_Glucose_mmol_L,HOMA_IR,"
      "D_dimer_mg_L,Factor_VIII_percent,SAS_score,Insulin_Resistance_flag,Obesity_flag,SAS_ge_40_flag")
for i in range(150):
    print(f"{i + 1:03d},{outcome[i]},{age[i]:.2f},{ga[i]:.2f},{bmi[i]:.2f},{primipara[i]},"
          f"{pcos[i]:.2f},{folic[i]},{t[i]:.2f},{fins[i]:.2f},{fpg[i]:.3f},{homa[i]:.2f},"
          f"{dd[i]:.3f},{fviii[i]:.2f},{sas[i]:.1f},{ir_flag[i]},{obesity[i]},{sas_flag[i]}")
```

- **Distributions.** Each continuous column is a normal draw. For eight of the ten, the mean and SD
  are those printed in Table 1 for that group, for example testosterone 31.03 ± 11.54 and
  58.75 ± 12.33 ng/mL. Table 1 reports BMI only as counts below and above 25, and SAS score only as
  counts below and above 40; the draws use 24.1 ± 3.2 and 25.8 ± 3.5 (BMI) and 34 ± 6 and 46 ± 7
  (SAS). Values
  are printed to 2 decimals (glucose and D-dimer 3, SAS 1).
- **Bounds.** 12 draws fall outside a bound and are printed at it: maternal age 18 (3 cells),
  gestational age 4 and 12 weeks (5), BMI 16 (2), PCOS duration 0.5 years (1), D-dimer 0.05 mg/L
  (1). `compare.csv` lists each with its draw (column `held_at_bound`).
- **Stream positions.** One normal stream, draws 0–1499, in the column order above: ten blocks of
  100 for the successful group, then ten blocks of 50 for the failed group. The six shuffles
  follow directly, in the file's column order.
- **Yes/no columns.** `Primipara`, `Folic_Acid_Use` and `Insulin_Resistance_flag` are shuffled
  lists with exactly Table 1's counts (75/43, 68/32, 14/28). `Obesity_flag` and `SAS_ge_40_flag`
  take no draws: they mark the 33/30 highest BMIs and the 37/34 highest SAS scores of each group,
  which are Table 1's counts for "≥25" and "≥40".
- **Derived column.** `HOMA_IR` is `FINS × FPG / 22.5` from the unrounded generated values; with the
  printed values, 2 of 150 rows differ by 0.01.
- The paper does not say that the values were simulated.

To run it and check it against the paper, see "How to reproduce".

## Published vs generated values

First and last rows of each group, and two rows held at a bound (038: age draw 17.74; 102: BMI
draw 15.66). Built from `compare.csv`, which has every cell of all 16 columns.

<table>
<tr><th rowspan="2">ID</th><th rowspan="2">Outcome</th><th colspan="2"><code>Maternal_Age_yrs</code></th><th colspan="2"><code>Gestational_Age_wks</code></th><th colspan="2"><code>BMI_kg_m2</code></th><th colspan="2"><code>Testosterone_ng_mL</code></th><th colspan="2"><code>Fasting_Insulin_uIU_mL</code></th><th colspan="2"><code>Fasting_Glucose_mmol_L</code></th><th colspan="2"><code>HOMA_IR</code></th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>001</td><td>0</td><td>33.88</td><td>33.88</td><td>4.92</td><td>4.92</td><td>25.24</td><td>25.24</td><td>12.63</td><td>12.63</td><td>10.59</td><td>10.59</td><td>5.653</td><td>5.653</td><td>2.66</td><td>2.66</td></tr>
<tr><td>002</td><td>0</td><td>29.71</td><td>29.71</td><td>6.76</td><td>6.76</td><td>25.89</td><td>25.89</td><td>24.11</td><td>24.11</td><td>12.71</td><td>12.71</td><td>5.048</td><td>5.048</td><td>2.85</td><td>2.85</td></tr>
<tr><td>003</td><td>0</td><td>34.88</td><td>34.88</td><td>6.91</td><td>6.91</td><td>27.57</td><td>27.57</td><td>31.09</td><td>31.09</td><td>5.57</td><td>5.57</td><td>5.693</td><td>5.693</td><td>1.41</td><td>1.41</td></tr>
<tr><td>038</td><td>0</td><td>18</td><td>18.00</td><td>6.94</td><td>6.94</td><td>24.7</td><td>24.70</td><td>15.1</td><td>15.10</td><td>7.76</td><td>7.76</td><td>5.406</td><td>5.406</td><td>1.86</td><td>1.86</td></tr>
<tr><td>099</td><td>0</td><td>30.65</td><td>30.65</td><td>7.65</td><td>7.65</td><td>26.7</td><td>26.70</td><td>20.93</td><td>20.93</td><td>7.63</td><td>7.63</td><td>5.713</td><td>5.713</td><td>1.94</td><td>1.94</td></tr>
<tr><td>100</td><td>0</td><td>29.08</td><td>29.08</td><td>5.43</td><td>5.43</td><td>26.11</td><td>26.11</td><td>15.07</td><td>15.07</td><td>9.4</td><td>9.40</td><td>5.313</td><td>5.313</td><td>2.22</td><td>2.22</td></tr>
<tr><td>101</td><td>1</td><td>39.92</td><td>39.92</td><td>6.21</td><td>6.21</td><td>29.29</td><td>29.29</td><td>60.29</td><td>60.29</td><td>12.94</td><td>12.94</td><td>5.369</td><td>5.369</td><td>3.09</td><td>3.09</td></tr>
<tr><td>102</td><td>1</td><td>36.73</td><td>36.73</td><td>8.19</td><td>8.19</td><td>16</td><td>16.00</td><td>53.46</td><td>53.46</td><td>14.35</td><td>14.35</td><td>6.614</td><td>6.614</td><td>4.22</td><td>4.22</td></tr>
<tr><td>103</td><td>1</td><td>30.93</td><td>30.93</td><td>8.38</td><td>8.38</td><td>33.11</td><td>33.11</td><td>60.26</td><td>60.26</td><td>6.41</td><td>6.41</td><td>5.739</td><td>5.739</td><td>1.63</td><td>1.63</td></tr>
<tr><td>149</td><td>1</td><td>40.44</td><td>40.44</td><td>9.2</td><td>9.20</td><td>31.38</td><td>31.38</td><td>61.63</td><td>61.63</td><td>12.76</td><td>12.76</td><td>4.845</td><td>4.845</td><td>2.75</td><td>2.75</td></tr>
<tr><td>150</td><td>1</td><td>39.79</td><td>39.79</td><td>8.09</td><td>8.09</td><td>22.84</td><td>22.84</td><td>39.57</td><td>39.57</td><td>12.91</td><td>12.91</td><td>5.701</td><td>5.701</td><td>3.27</td><td>3.27</td></tr>
</table>

## Supporting observations

`python checks.py` recomputes the paper's statistics from the file, without any generator:

1. **Group sizes** are 100 and 50, as in Table 1.
2. **Table 1's means and SDs are not the file's.** For the eight matched continuous rows, the
   printed means and SDs are the generator's parameters; the file's own values differ by sampling
   variation (maternal age 29.99 ± 5.84 and 32.73 ± 6.39 in the file, 30.62 ± 6.57 and
   30.53 ± 6.71 printed). Of the 40 printed means and SDs (ten rows), 4 equal the file's value at
   2 decimals. Cholesterol: file 4.22 ± 0.38 and 4.54 ± 0.49 mmol/L, printed 5.21 ± 0.41 and
   5.27 ± 0.43. Triglycerides: file 1.09 ± 0.26 and 1.22 ± 0.28, printed 1.37 ± 0.28 and 1.41 ± 0.31.
   Computed from the file, maternal age gives P = 0.010 (printed 0.939), PCOS duration 0.190
   (0.628), TC < 0.001 (0.407), TG 0.006 (0.428), D-dimer 0.003 (0.187).
3. **Table 1's P values follow from its printed means and SDs.** A Student t-test from the printed
   means, SDs and n = 100 and 50 gives every printed P to within 0.001 (age 0.938 against 0.939,
   TC 0.407, TG 0.428, D-D 0.187, fVIII 0.005).
4. **SAS score** in the file is 35.37 ± 5.62 and 47.68 ± 6.47; Table 1 gives only counts.
5. **Counts.** The five yes/no columns give exactly Table 1's counts, and their uncorrected χ² P
   values equal the printed ones (0.121, 0.624, 0.002). With the paper's definitions applied to the
   file's own values the counts differ: HOMA-IR ≥ 2.77 (the Methods' insulin resistance) 4 and 33
   against 14 and 28 flagged; BMI ≥ 25 45 and 37 against 33 and 30; SAS ≥ 40 25 and 44 against 37
   and 34.
6. **Obesity and SAS flags are rankings, not thresholds.** Every "Y" has a higher value than every
   "N" of its group, but BMI is cut at 25.89–25.93 and 25.85–26.24, not 25; SAS at 37.0 and
   44.2–44.3, not 40.
7. **Insulin_Resistance_flag** "Y" rows have HOMA-IR from 0.76 to 4.57; 24 of them are below 2.77,
   and 19 "N" rows are at or above it.
8. **HOMA-IR** equals FINS × FPG / 22.5 from the printed FINS and FPG in 148 of 150 rows; the
   other 2 differ by 0.01.
9. **Values held at a bound**: 3 ages equal 18 (next lowest 18.05), 3 gestational ages equal 4 and
   2 equal 12 weeks, 2 BMIs equal 16 (next lowest 17.62), one PCOS duration 0.5, one D-dimer 0.05.
10. **Figure 2 (forest plot).** Its description gives means 39.93, 9.63 and 5.54 for testosterone,
    fasting insulin and fasting glucose, equal to the file's means over all 150 rows. A logistic
    regression of `Outcome` on these three columns of the file gives ORs 1.413, 3.994 and 11.605,
    against 1.235, 1.780 and 5.854 printed.
11. **AUC.** The Results give "an AUC ranging from 0.635 to 0.955". From the file: testosterone
    0.959, fasting insulin 0.865, fasting glucose 0.737, three-predictor model 0.994.
12. **Testosterone scale.** The file's testosterone runs from 4.47 to 90.56 ng/mL; the Figure 3
    nomogram description gives "Testosterone in ng/mL (0.1 to 1.5)".

## Figures

The file's values are not plotted directly in any figure. Figures 2–6 show a forest plot, a
nomogram, ROC, calibration and decision curves derived from a model fitted to the data, so there is
no figure overlay; observations 10–12 compare the numbers these figures report with the file.

## Not explained

- **`Total_Cholesterol_mmol_L` and `Triglycerides_mmol_L`** (300 cells) are not reproduced.
  `screen/tc_tg_seed42_search.py` (output in `screen/tc_tg_seed42_search.txt`) finds no fit: by
  group, they do not correlate with the seed-42 normal stream at positions 0–19,999, nor with the
  first 6,000 normals or uniforms after the six shuffles (largest |r| 0.652); over all 150 rows,
  the other columns plus one stretch of draws explain at most R² = 0.270 of either column.
  `rngdetect screen` of each of the four group columns against its main index (34,246 streams from
  1,105 seeds) finds no match (`screen/out_*`); a `--deep` screen of the successful-group TC column
  stopped at its 600 s limit with no match (`screen/deep_*`), and deep screens of the other three
  were not completed. Their means differ from Table 1 (observation 2).
- `ID` and `Outcome` are row numbers and group labels and need no generator.

## Open checks

- Whether an earlier version of this work (a thesis, preprint or registration of project 2024Y2693)
  exists; none was searched for beyond the article itself.
- The recipe for cholesterol and triglycerides.
- The source of Figure 2's odds ratios and the AUC range given in the Results, which do not follow
  from the file (observations 10 and 11).

## Technical notes

- `np.random.seed(42)` followed by `np.random.normal` is the same stream as
  `np.random.RandomState(42).normal`; `replay.py` uses the latter. Every block has an even length,
  so no cached second normal of the polar method carries across blocks.
- `np.random.permutation` consumes a variable number of 32-bit words; the six shuffles reproduce
  only when drawn in the order shown, right after draw 1499.
- The screen's kit (see "Generator details") reseeds for each of its 20 blocks and claims 1,488
  cells; the 12 it leaves out are the cells held at a bound.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table1.docx [table 1], column 'PCOS_Durat | `np.random.seed(42)`, then `np.random.normal(4.25, 1.56, 400)` | — | 300–399 | 100 of 100 |
| F1B2 | Table1.docx [table 1], column 'Testostero | `np.random.seed(42)`, then `np.random.normal(31.03, 11.54, 500)` | — | 400–499 | 100 of 100 |
| F1B3 | Table1.docx [table 1], column 'Fasting_In | `np.random.seed(42)`, then `np.random.normal(8.59, 2.16, 600)` | — | 500–599 | 100 of 100 |
| F1B4 | Table1.docx [table 1], column 'Fasting_Gl | `np.random.seed(42)`, then `np.random.normal(5.38, 0.36, 700)` | — | 600–699 | 100 of 100 |
| F1B5 | Table1.docx [table 1], column 'Factor_VII | `np.random.seed(42)`, then `np.random.normal(72.25, 9.43, 800)` | — | 700–799 | 100 of 100 |
| F1B6 | Table1.docx [table 1], column 'SAS_score' | `np.random.seed(42)`, then `np.random.normal(34, 6, 900)` | — | 800–899 | 100 of 100 |
| F1B7 | Table1.docx [table 1], column 'BMI_kg_m2' | `np.random.seed(42)`, then `np.random.normal(24.1, 3.2, 300)` | — | 200–299 | 99 of 99 |
| F1B8 | Table1.docx [table 1], column 'D_dimer_mg | `np.random.seed(42)`, then `np.random.normal(0.14, 0.04, 1000)` | — | 900–999 | 99 of 99 |
| F1B9 | Table1.docx [table 1], column 'Maternal_A | `np.random.seed(42)`, then `np.random.normal(30.62, 6.57, 100)` | — | 0–99 | 97 of 97 |
| F1B10 | Table1.docx [table 1], column 'Gestationa | `np.random.seed(42)`, then `np.random.normal(7.54, 1.85, 200)` | — | 100–199 | 97 of 97 |
| F1B11 | Table1.docx [table 1], column 'Maternal_A | `np.random.seed(42)`, then `np.random.normal(30.53, 6.71, 1050)` | — | 1000–1049 | 50 of 50 |
| F1B12 | Table1.docx [table 1], column 'Testostero | `np.random.seed(42)`, then `np.random.normal(58.75, 12.33, 1250)` | — | 1200–1249 | 50 of 50 |
| F1B13 | Table1.docx [table 1], column 'Fasting_In | `np.random.seed(42)`, then `np.random.normal(12.01, 2.81, 1300)` | — | 1250–1299 | 50 of 50 |
| F1B14 | Table1.docx [table 1], column 'Fasting_Gl | `np.random.seed(42)`, then `np.random.normal(5.87, 0.75, 1350)` | — | 1300–1349 | 50 of 50 |
| F1B15 | Table1.docx [table 1], column 'D_dimer_mg | `np.random.seed(42)`, then `np.random.normal(0.15, 0.05, 1500)` | — | 1450–1499 | 50 of 50 |
| F1B16 | Table1.docx [table 1], column 'Factor_VII | `np.random.seed(42)`, then `np.random.normal(76.81, 8.62, 1400)` | — | 1350–1399 | 50 of 50 |
| F1B17 | Table1.docx [table 1], column 'SAS_score' | `np.random.seed(42)`, then `np.random.normal(46, 7, 1450)` | — | 1400–1449 | 50 of 50 |
| F1B18 | Table1.docx [table 1], column 'BMI_kg_m2' | `np.random.seed(42)`, then `np.random.normal(25.8, 3.5, 1150)` | — | 1100–1149 | 49 of 49 |
| F1B19 | Table1.docx [table 1], column 'PCOS_Durat | `np.random.seed(42)`, then `np.random.normal(4.12, 1.51, 1200)` | — | 1150–1199 | 49 of 49 |
| F1B20 | Table1.docx [table 1], column 'Gestationa | `np.random.seed(42)`, then `np.random.normal(7.42, 1.94, 1100)` | — | 1050–1099 | 48 of 48 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `supplementary_table_s1.csv` | Table S1 transcribed from `Table1.docx` (150 rows, 20 columns) |
| `replay.py` | regenerates 16 columns and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and diff for every compared cell; `held_at_bound` notes |
| `checks.py` | Table 1, Figure 2 and AUC recomputed from the file |
| `screen/` | the cholesterol and triglyceride columns by group, `rngdetect screen` output, and the seed-42 search with its output |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was received for this work and/or its publication. The project titled “Risk factor analysis and prediction of early miscarriage in patients with PCOS and construction of column line diagrams” (Project Number: 2024Y2693) is commissioned by Wenzhou Municipal Bureau of Science and Technology and led by Luhang Ma."
