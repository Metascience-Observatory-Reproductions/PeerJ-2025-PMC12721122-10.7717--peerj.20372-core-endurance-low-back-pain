"""Regenerate the twelve numeric columns of the supplementary 'Raw_Data' sheet of
Reddy et al., PeerJ 2025 (10.7717/peerj.20372) with NumPy's legacy generator.

Recipe: np.random.seed(42), then one np.random.normal(mean, sd, 136) call per column, in the
order of the sheet's columns (the 'Gender' column is skipped, it is not a generator output).
The (mean, sd) pairs are the "Mean ± SD" values printed in the paper's Table 1.

Writes compare.csv (published, generated, diff per column) and exits non-zero unless every
published cell equals the generated value at its printed precision (2 decimals).
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain.csv"

SEED = 42
N = 136
DECIMALS = 2
# column -> (mean, sd), in sheet order; values as printed in Table 1
PARAMS = [
    ("Age", 45.32, 10.54),
    ("BMI", 26.78, 3.45),
    ("Duration_Pain_Months", 24.31, 8.67),
    ("VAS", 5.45, 2.34),
    ("ODI", 35.21, 12.56),
    ("PCS", 21.45, 6.32),
    ("FABQ", 23.12, 7.48),
    ("Plank_Endurance_s", 47.89, 15.67),
    ("Side_Bridge_Endurance_s", 35.23, 12.45),
    ("Back_Extensor_Endurance_s", 70.15, 18.34),
    ("TUG_s", 8.32, 1.67),
    ("5TSTS_s", 11.45, 2.12),
]
TOL = 0.5 * 10 ** (-DECIMALS) + 1e-9   # half the printed rounding step


def main():
    with open(DATA, newline="") as f:
        table = list(csv.DictReader(f))
    assert len(table) == N, len(table)

    np.random.seed(SEED)
    generated = {}
    for col, mean, sd in PARAMS:
        generated[col] = np.random.normal(mean, sd, N)

    out_cols = ["row", "Gender"]
    for col, _, _ in PARAMS:
        out_cols += [f"{col}_published", f"{col}_generated", f"{col}_diff"]
    out_rows = []
    n_ok = n_all = 0
    for i, rec in enumerate(table):
        line = {"row": i + 2, "Gender": rec["Gender"]}   # row = spreadsheet row number
        for col, _, _ in PARAMS:
            pub = float(rec[col])
            gen = float(generated[col][i])
            d = pub - gen
            line[f"{col}_published"] = repr(pub)
            line[f"{col}_generated"] = repr(gen)
            line[f"{col}_diff"] = "0" if pub == gen else f"{d:.2e}"
            n_all += 1
            n_ok += abs(d) <= TOL
        out_rows.append(line)

    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=out_cols)
        w.writeheader()
        w.writerows(out_rows)

    for col, mean, sd in PARAMS:
        pub = np.array([float(r[col]) for r in table])
        k = int((np.abs(pub - generated[col]) <= TOL).sum())
        print(f"{col}: {k} of {N} cells reproduced (normal({mean}, {sd}))")
    print(f"{n_ok} of {n_all} cells reproduced at {DECIMALS} decimals "
          f"(np.random.seed({SEED}), 12 consecutive np.random.normal(mean, sd, {N}) calls).")
    return 0 if n_ok == n_all else 1


if __name__ == "__main__":
    sys.exit(main())
