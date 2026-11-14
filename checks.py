"""Consistency checks on the supplementary 'Raw_Data' sheet and the paper's printed statistics.
None of them needs a random number generator, except check 2 (which tests whether the
'Gender' column could be a generator output).  Run: python checks.py
"""

import csv
import math
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
with open(HERE / "PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain.csv", newline="") as f:
    T = list(csv.DictReader(f))
N = len(T)
COLS = ["Age", "BMI", "Duration_Pain_Months", "VAS", "ODI", "PCS", "FABQ",
        "Plank_Endurance_s", "Side_Bridge_Endurance_s", "Back_Extensor_Endurance_s", "TUG_s", "5TSTS_s"]
A = {c: np.array([float(r[c]) for r in T]) for c in COLS}
sex = [r["Gender"] for r in T]

# Table 1 "Mean ± SD", as printed
TABLE1 = {"Age": (45.32, 10.54), "BMI": (26.78, 3.45), "Duration_Pain_Months": (24.31, 8.67),
          "VAS": (5.45, 2.34), "ODI": (35.21, 12.56), "PCS": (21.45, 6.32), "FABQ": (23.12, 7.48),
          "Plank_Endurance_s": (47.89, 15.67), "Side_Bridge_Endurance_s": (35.23, 12.45),
          "Back_Extensor_Endurance_s": (70.15, 18.34), "TUG_s": (8.32, 1.67), "5TSTS_s": (11.45, 2.12)}


def head(n, title):
    print(f"\n{n}. {title}")


# 1 -------------------------------------------------------------------------
head(1, "Table 1 mean ± SD versus the sheet's own mean and SD (n = 136, SD with n-1)")
m_ok = s_ok = 0
for c in COLS:
    pm, ps = TABLE1[c]
    sm, ss = A[c].mean(), A[c].std(ddof=1)
    m_ok += round(sm, 2) == pm
    s_ok += round(ss, 2) == ps
    print(f"   {c:26s} printed {pm:6.2f} ± {ps:5.2f}   sheet {sm:7.3f} ± {ss:6.3f}")
print(f"   sheet mean equals printed mean (2 decimals): {m_ok} of 12; SD: {s_ok} of 12")
print("   The printed values are the generator's parameters (replay.py), not the sheet's statistics.")

# 2 -------------------------------------------------------------------------
head(2, "Gender column")
n_m = sex.count("Male")
first_f = sex.index("Female")
print(f"   Male {n_m}, Female {sex.count('Female')} (Table 1: 65 (47.79%) / 71 (52.21%): "
      f"{100*n_m/N:.2f}% / {100*(N-n_m)/N:.2f}%)")
print(f"   rows 1-{first_f} are all Male, rows {first_f+1}-{N} are all Female: "
      f"sorted = {sex == ['Male']*n_m + ['Female']*(N-n_m)}")
log10_orders = (math.lgamma(N + 1) - math.lgamma(n_m + 1) - math.lgamma(N - n_m + 1)) / math.log(10)
print(f"   one specific sorted order out of C(136,{n_m}) = 10^{log10_orders:.1f} equally likely random orders")
for skip, label in [(0, "stream start"), (12 * N, "after the 12 normal blocks (position 1632)")]:
    res = {}
    def fresh():
        rs = np.random.RandomState(42)
        if skip:
            rs.standard_normal(skip)
        return rs
    res["choice"] = int((fresh().choice(["Male", "Female"], N) == "Male").sum())
    res["choice(p=65/136)"] = int((fresh().choice(["Male", "Female"], N, p=[65 / N, 71 / N]) == "Male").sum())
    res["randint(0,2)==1"] = int(fresh().randint(0, 2, N).sum())
    res["binomial(1,0.5)"] = int(fresh().binomial(1, 0.5, N).sum())
    res["random_sample<0.4779"] = int((fresh().random_sample(N) < 0.4779).sum())
    print(f"   seed 42, {label}: Male counts {res} (none is 65, none is sorted)")
print("   Gender is therefore not reproduced by any of the draws tried; it matches Table 1's counts only.")

# 3 -------------------------------------------------------------------------
head(3, "Values outside the ranges the paper or the sheet's Metadata state")
rng = {"Age": (18, 65, "inclusion criterion and Metadata 'Years (18–65)'"),
       "BMI": (18, 35, "inclusion criterion 'BMI of 18 to 35 kg/m2'"),
       "VAS": (0, 10, "'VAS (0–10 cm)'"), "ODI": (0, 100, "'0–100%'"),
       "PCS": (0, 52, "'0–52'"), "FABQ": (0, 96, "'0–96'")}
for c, (lo, hi, why) in rng.items():
    bad = [(i + 2, float(A[c][i])) for i in range(N) if not lo <= A[c][i] <= hi]
    print(f"   {c}: {len(bad)} outside [{lo}, {hi}] ({why})" + (f": sheet rows/values {bad}" if bad else ""))
for c in COLS[7:]:
    k = [(i + 2, float(A[c][i])) for i in range(N) if A[c][i] <= 0]
    if k:
        print(f"   {c}: {len(k)} value(s) <= 0 (hold time in seconds): sheet rows/values {k}")

# 4 -------------------------------------------------------------------------
head(4, "Table 4 subgroups recomputed from the sheet (high risk: PCS >= 24, FABQ >= 20)")
PRINTED = {("PCS", True): (50, 9.45, 1.32, 12.45, 2.12), ("PCS", False): (86, 7.89, 1.21, 10.34, 1.85),
           ("FABQ", True): (45, 9.78, 1.40, 12.87, 2.34), ("FABQ", False): (91, 7.65, 1.18, 10.12, 1.67)}
for c, thr in [("PCS", 24), ("FABQ", 20)]:
    hi = A[c] >= thr
    for flag, mask in [(True, hi), (False, ~hi)]:
        pn, ptug, ptugsd, p5, p5sd = PRINTED[(c, flag)]
        tug, s5 = A["TUG_s"][mask], A["5TSTS_s"][mask]
        print(f"   {c} {'high' if flag else 'low ':4s}: sheet N={mask.sum():3d} TUG {tug.mean():.2f} ± {tug.std(ddof=1):.2f}, "
              f"5TSTS {s5.mean():.2f} ± {s5.std(ddof=1):.2f} | printed N={pn} TUG {ptug} ± {ptugsd}, 5TSTS {p5} ± {p5sd}")
    for out, lab in [("TUG_s", "TUG"), ("5TSTS_s", "5TSTS")]:
        t, p = stats.ttest_ind(A[out][hi], A[out][~hi])
        print(f"   {c} high vs low, {lab}: sheet t = {t:.2f}, p = {p:.3f}")
print("   printed t: PCS 5.43 (TUG) / 4.78 (5TSTS); FABQ 6.12 / 5.90")

# 5 -------------------------------------------------------------------------
head(5, "Correlations (Results: 'back extensor ... TUG (r = -0.50) ... 5TSTS (r = -0.43)'; plank -0.42/-0.38, side-bridge -0.40/-0.35)")
PR = {("Plank_Endurance_s", "TUG_s"): -0.42, ("Side_Bridge_Endurance_s", "TUG_s"): -0.40,
      ("Back_Extensor_Endurance_s", "TUG_s"): -0.50, ("Plank_Endurance_s", "5TSTS_s"): -0.38,
      ("Side_Bridge_Endurance_s", "5TSTS_s"): -0.35, ("Back_Extensor_Endurance_s", "5TSTS_s"): -0.43}
for (e, o), pr in PR.items():
    r, p = stats.pearsonr(A[e], A[o])
    print(f"   {e:26s} vs {o:8s}: printed {pr:+.2f}, sheet r = {r:+.3f} (p = {p:.3f})")
print(f"   sheet: {sum(stats.pearsonr(A[e], A[o])[0] < 0 for e, o in PR)} of 6 correlations are negative; "
      f"largest |r| = {max(abs(stats.pearsonr(A[e], A[o])[0]) for e, o in PR):.3f}")

# 6 -------------------------------------------------------------------------
head(6, "Hierarchical regression (Table 2: adjusted R2 0.32, 0.45, 0.52), outcome TUG or 5TSTS; sheet columns, "
        "'core endurance' = the three endurance times entered together")
def adj_r2(y, X):
    X = np.column_stack([np.ones(len(y))] + X)
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    res = y - X @ beta
    r2 = 1 - (res @ res) / ((y - y.mean()) @ (y - y.mean()))
    k = X.shape[1] - 1
    return 1 - (1 - r2) * (len(y) - 1) / (len(y) - k - 1)
E3 = [A["Plank_Endurance_s"], A["Side_Bridge_Endurance_s"], A["Back_Extensor_Endurance_s"]]
for out in ["TUG_s", "5TSTS_s"]:
    y = A[out]
    s1 = adj_r2(y, E3)
    s2 = adj_r2(y, E3 + [A["PCS"], A["FABQ"]])
    s3 = adj_r2(y, E3 + [A["PCS"], A["FABQ"]] + [e * A["PCS"] for e in E3] + [e * A["FABQ"] for e in E3])
    print(f"   {out:8s}: adjusted R2 step 1 = {s1:.3f}, step 2 = {s2:.3f}, step 3 = {s3:.3f}")

# 7 -------------------------------------------------------------------------
head(7, "Dependence between the twelve numeric columns")
pairs = [(a, b) for a, b in combinations(COLS, 2)]
rs_ = [(abs(stats.pearsonr(A[a], A[b])[0]), stats.pearsonr(A[a], A[b])[1], a, b) for a, b in pairs]
rs_.sort(reverse=True)
print(f"   {len(pairs)} column pairs; largest |r| = {rs_[0][0]:.3f} ({rs_[0][2]} vs {rs_[0][3]}); "
      f"pairs with p < 0.05: {sum(p < 0.05 for _, p, _, _ in rs_)} (about {0.05*len(pairs):.1f} expected for independent columns)")
print("   e.g. PCS vs ODI, FABQ vs ODI, age vs BMI: "
      + ", ".join(f"{stats.pearsonr(A[a], A[b])[0]:+.2f}" for a, b in [("PCS", "ODI"), ("FABQ", "ODI"), ("Age", "BMI")]))

# 8 -------------------------------------------------------------------------
head(8, "Printed Table 3 statistics: t = beta/SE, then the two-sided p for that t (df = 136 - 6 - 1 = 129)")
T3 = [("Core endurance", -0.42, 0.08, -5.25, 0.001), ("PCS", 0.35, 0.09, 3.89, 0.002), ("FABQ", 0.28, 0.07, 4.00, 0.007),
      ("Age", 0.12, 0.05, 2.40, 0.034), ("BMI", 0.15, 0.06, 2.50, 0.021), ("Gender", -0.05, 0.04, -1.25, 0.186)]
for nm, b, se, t, p in T3:
    print(f"   {nm:15s} beta/SE = {b/se:+.2f} (printed t {t:+.2f}); p from printed t = {2*stats.t.sf(abs(t), 129):.4f} (printed p {p})")

# 9 -------------------------------------------------------------------------
head(9, "Table 4's t-values recomputed from its own printed means, SDs and Ns (pooled-variance t-test)")
for lab, hi, lo, pt in [("PCS TUG", (50, 9.45, 1.32), (86, 7.89, 1.21), 5.43),
                        ("PCS 5TSTS", (50, 12.45, 2.12), (86, 10.34, 1.85), 4.78),
                        ("FABQ TUG", (45, 9.78, 1.40), (91, 7.65, 1.18), 6.12),
                        ("FABQ 5TSTS", (45, 12.87, 2.34), (91, 10.12, 1.67), 5.90)]:
    t = stats.ttest_ind_from_stats(hi[1], hi[2], hi[0], lo[1], lo[2], lo[0]).statistic
    print(f"   {lab:10s}: t from printed summaries = {t:.2f} (printed {pt})")
print("   Results text for the low-PCS group: 'mean TUG (s): 9.45 ± 1.32 vs. 11.11 ± 2.01' and "
      "'5TSTS: 12.45 ± 2.12 vs. 13.88 ± 3.43'; Table 4 and the Abstract print 7.89 ± 1.21 and 10.34 ± 1.85.")

# 10 ------------------------------------------------------------------------
head(10, "Sheet 'Metadata' (supplementary_metadata_sheet.csv) versus the 'Raw_Data' sheet")
with open(HERE / "supplementary_metadata_sheet.csv", newline="") as f:
    meta = list(csv.DictReader(f))
names = [m["Variable_Name"] for m in meta]
print(f"   variables listed in Metadata: {len(names)}; columns in Raw_Data: {len(T[0])}; "
      f"listed but absent from Raw_Data: {[n for n in names if n not in T[0]]}")
g = next(m for m in meta if m["Variable_Name"] == "Gender")
print(f"   Metadata Gender: '{g['Units/Scale_Range']}', '{g['Coding_Convention']}'; Raw_Data holds the text values "
      f"{sorted(set(sex))}; Table 3 codes 'Gender (Male = 0, Female = 1)'")
print(f"   cells equal to 'NA' (the README sheet's missing-value code): {sum(v == 'NA' for r in T for v in r.values())}")

# 11 ------------------------------------------------------------------------
head(11, "Printing")
dec = {c: max(len(r[c].split(".")[1]) if "." in r[c] else 0 for r in T) for c in COLS}
print(f"   maximum decimals per column: {sorted(set(dec.values()))}; all cells equal round(value, 2): "
      f"{all(abs(float(r[c]) - round(float(r[c]), 2)) < 1e-12 for r in T for c in COLS)}")
print(f"   integer-valued cells (e.g. 32 printed without decimals): {sum(float(r[c]).is_integer() for r in T for c in COLS)}")

# 12 ------------------------------------------------------------------------
head(12, "Agreement of published and generated values (compare.csv, written by replay.py)")
cmp_path = HERE / "compare.csv"
if cmp_path.exists():
    with open(cmp_path, newline="") as f:
        cmp_rows = list(csv.DictReader(f))
    diffs = [abs(float(r[c + "_published"]) - float(r[c + "_generated"])) for r in cmp_rows for c in COLS]
    exact = sum(round(float(r[c + "_generated"]), 2) == float(r[c + "_published"]) for r in cmp_rows for c in COLS)
    print(f"   {len(diffs)} cells; largest |published - generated| = {max(diffs):.7f}; "
          f"round(generated, 2) == published in {exact} of {len(diffs)}")
else:
    print("   run replay.py first to write compare.csv")
