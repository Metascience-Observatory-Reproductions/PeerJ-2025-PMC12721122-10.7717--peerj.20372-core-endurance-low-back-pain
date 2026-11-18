# Reproducing data in "Core muscle endurance and psychosocial factors affecting functional mobility in chronic low back pain: cross-sectional results" with a random number generator

**Summary**

- All **1,632 numeric cells** of the paper's supplementary `Raw_Data` sheet (12 columns × 136 rows) equal the output of one NumPy program: `np.random.seed(42)`, then one `np.random.normal(mean, sd, 136)` call per column in sheet order, rounded to 2 decimals.
- Each (mean, sd) pair is the "Mean ± SD" the paper prints in Table 1. The sheet's own means and SDs are not those numbers (0 of 12 means and 1 of 12 SDs agree at 2 decimals), so Table 1 holds the generator's parameters, not the sheet's statistics.
- The paper presents the sheet as raw measurements of 136 adults and does not say the values were simulated.
- Printed correlations and subgroup counts do not follow from the sheet: none of the six endurance–mobility correlations is negative (printed −0.35 to −0.50), and the high-risk groups hold 47 and 93 participants where Table 4 prints 50 and 45.

## Paper

Reddy R. S., Alshahrani M. S., Alnakhli H. H., Alkhamis B. A., Koura G. M., Mukherjee D., Alqhtani R. S., Alyazedi F. M., Al Mukhid A. F., Alhudiry S. A. M. "Core muscle endurance and psychosocial factors affecting functional mobility in chronic low back pain: cross-sectional results." *PeerJ* 13, e20372 (2025). DOI: [10.7717/peerj.20372](https://doi.org/10.7717/peerj.20372). [Europe PMC](https://europepmc.org/article/PMC/PMC12721122).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

Supplemental Information 1, "Raw Data with Metadata" (`peerj-13-20372-s001.xlsx`), has three sheets. `Raw_Data` holds 136 rows and 13 columns (Gender plus the 12 numeric columns of Table 1); `Metadata` and `README` describe them. They are transcribed unchanged into the two CSV files listed under Files.

What the paper says the values are:

- Abstract (Methods): "A cross-sectional study was conducted on 136 adults; core muscle endurance was measured by plank, side-bridge, and back extensor tests."
- Methods, Participants: "Participants were recruited via direct provider referrals and informational posters in the outpatient department."
- Data Availability: "The raw measurements are available in the Supplementary File."
- Table 1, "Demographic and clinical characteristics of participants (n = 136)", prints "Mean ± SD" for the twelve variables.
- The `README` sheet of the supplementary file: "This dataset provides anonymized data for 136 participants".

The article says nowhere that any value was simulated or illustrative; the only randomness mentioned is the "random 15% subsample" for inter-rater reliability.

## Finding

```python
import numpy as np

np.random.seed(42)
N = 136
age   = np.random.normal(45.32, 10.54, N)   # sheet column Age
bmi   = np.random.normal(26.78, 3.45, N)    # BMI
dur   = np.random.normal(24.31, 8.67, N)    # Duration_Pain_Months
vas   = np.random.normal(5.45, 2.34, N)     # VAS
odi   = np.random.normal(35.21, 12.56, N)   # ODI
pcs   = np.random.normal(21.45, 6.32, N)    # PCS
fabq  = np.random.normal(23.12, 7.48, N)    # FABQ
plank = np.random.normal(47.89, 15.67, N)   # Plank_Endurance_s
side  = np.random.normal(35.23, 12.45, N)   # Side_Bridge_Endurance_s
back  = np.random.normal(70.15, 18.34, N)   # Back_Extensor_Endurance_s
tug   = np.random.normal(8.32, 1.67, N)     # TUG_s
tst   = np.random.normal(11.45, 2.12, N)    # 5TSTS_s
# the sheet holds np.round(x, 2); Gender is not a draw
columns = {"Age": age, "BMI": bmi, "Duration_Pain_Months": dur, "VAS": vas, "ODI": odi,
           "PCS": pcs, "FABQ": fabq, "Plank_Endurance_s": plank,
           "Side_Bridge_Endurance_s": side, "Back_Extensor_Endurance_s": back,
           "TUG_s": tug, "5TSTS_s": tst}
for name, x in columns.items():
    print(name, np.round(x, 2)[:3])
```

- Twelve consecutive blocks of 136 normal draws, with no gap and no skipped draws; the `Gender` column sits between Age and BMI in the sheet but takes nothing from the stream.
- Every (mean, sd) is a Table 1 "Mean ± SD", for example Age 45.32 ± 10.54 and TUG 8.32 ± 1.67.
- The draws are unbounded, so values fall outside the ranges the paper states (observation 3). Row `i` of the sheet is draw `i` of each block.
- The paper does not say that any value was simulated.

`python replay.py` regenerates the 12 columns and prints, as its last line:

```
1632 of 1632 cells reproduced at 2 decimals (np.random.seed(42), 12 consecutive np.random.normal(mean, sd, 136) calls).
```

## Published vs generated values

Published (sheet) and generated (rounded to 2 decimals as printed) for the first three rows and the last row of each column. All 136 rows, with the exact generated values and the differences, are in `compare.csv`.

<table>
<tr><th rowspan="2">Column</th><th rowspan="2">stream positions</th><th rowspan="2"><code>normal(mean, sd, 136)</code></th><th colspan="2">sheet row 2</th><th colspan="2">sheet row 3</th><th colspan="2">sheet row 4</th><th colspan="2">sheet row 137</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Age</td><td>0–135</td><td>45.32, 10.54</td><td>50.56</td><td>50.56</td><td>43.86</td><td>43.86</td><td>52.15</td><td>52.15</td><td>61.66</td><td>61.66</td></tr>
<tr><td>BMI</td><td>136–271</td><td>26.78, 3.45</td><td>24.08</td><td>24.08</td><td>25.67</td><td>25.67</td><td>29.59</td><td>29.59</td><td>21.83</td><td>21.83</td></tr>
<tr><td>Duration_Pain_Months</td><td>272–407</td><td>24.31, 8.67</td><td>34.39</td><td>34.39</td><td>24.40</td><td>24.40</td><td>15.80</td><td>15.80</td><td>23.08</td><td>23.08</td></tr>
<tr><td>VAS</td><td>408–543</td><td>5.45, 2.34</td><td>5.73</td><td>5.73</td><td>6.65</td><td>6.65</td><td>7.12</td><td>7.12</td><td>8.82</td><td>8.82</td></tr>
<tr><td>ODI</td><td>544–679</td><td>35.21, 12.56</td><td>4.17</td><td>4.17</td><td>25.20</td><td>25.20</td><td>42.46</td><td>42.46</td><td>51.18</td><td>51.18</td></tr>
<tr><td>PCS</td><td>680–815</td><td>21.45, 6.32</td><td>26.01</td><td>26.01</td><td>14.31</td><td>14.31</td><td>18.14</td><td>18.14</td><td>12.06</td><td>12.06</td></tr>
<tr><td>FABQ</td><td>816–951</td><td>23.12, 7.48</td><td>25.12</td><td>25.12</td><td>29.77</td><td>29.77</td><td>23.74</td><td>23.74</td><td>25.75</td><td>25.75</td></tr>
<tr><td>Plank_Endurance_s</td><td>952–1087</td><td>47.89, 15.67</td><td>28.28</td><td>28.28</td><td>70.51</td><td>70.51</td><td>46.60</td><td>46.60</td><td>51.63</td><td>51.63</td></tr>
<tr><td>Side_Bridge_Endurance_s</td><td>1088–1223</td><td>35.23, 12.45</td><td>32.00</td><td>32.00</td><td>32.79</td><td>32.79</td><td>34.34</td><td>34.34</td><td>40.38</td><td>40.38</td></tr>
<tr><td>Back_Extensor_Endurance_s</td><td>1224–1359</td><td>70.15, 18.34</td><td>66.75</td><td>66.75</td><td>67.77</td><td>67.77</td><td>70.95</td><td>70.95</td><td>73.51</td><td>73.51</td></tr>
<tr><td>TUG_s</td><td>1360–1495</td><td>8.32, 1.67</td><td>8.29</td><td>8.29</td><td>9.29</td><td>9.29</td><td>8.52</td><td>8.52</td><td>11.67</td><td>11.67</td></tr>
<tr><td>5TSTS_s</td><td>1496–1631</td><td>11.45, 2.12</td><td>15.82</td><td>15.82</td><td>14.01</td><td>14.01</td><td>13.62</td><td>13.62</td><td>9.66</td><td>9.66</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 holds the parameters, not the statistics.** The sheet's own mean and SD (n−1) differ from Table 1 in 0 of 12 means and 11 of 12 SDs at two decimals. Example: Age 44.53 ± 9.98 vs printed 45.32 ± 10.54.
2. **Gender is not a draw.** Rows 2–66 are all `Male` (65) and rows 67–137 all `Female` (71), the counts printed in Table 1 (47.79% / 52.21%). A sorted order is one of about 10^39.7 equally likely orders. No `choice`, `randint`, `binomial` or uniform draw from seed 42 (at the stream start or after the 1,632 normals) gives 65 males.
3. **Values outside the stated ranges.** Age: 4 outside 18–65 (17.71 to 71.28). BMI: 3 outside 18–35 (15.6 to 40.07). VAS: 3 above 10 (up to 12.65). One Side-Bridge time is −0.83 s. The Methods give age 18–65 and BMI 18–35 as inclusion criteria; the Metadata sheet gives VAS as "0–10".
4. **Correlations.** The Results print r = −0.35 to −0.50 between the three endurance times and TUG/5TSTS. In the sheet all six are positive (+0.005 to +0.190; only side-bridge vs TUG has p < 0.05, r = +0.190).
5. **Regression.** With the three endurance times entered together (the paper does not say how "core endurance" is formed), the sheet's adjusted R² for TUG is 0.037, 0.024 and −0.003 over the three steps; Table 2 prints 0.32, 0.45 and 0.52.
6. **Table 4.** The sheet gives 47 participants with PCS ≥ 24 (printed 50) and 93 with FABQ ≥ 20 (printed 45). PCS-high TUG is 8.73 in the sheet, 9.45 printed; the high/low differences are not significant (TUG: PCS t = 0.42, p = 0.67; FABQ t = −0.08, p = 0.93). From Table 4's own printed means, SDs and Ns the t-values would be 7.01, 6.07, 9.30 and 7.88; printed 5.43, 4.78, 6.12 and 5.90.
7. **Text versus Table 4.** The Results give the low-PCS group as "11.11 ± 2.01" (TUG) and "13.88 ± 3.43" (5TSTS); Table 4 and the Abstract print 7.89 ± 1.21 and 10.34 ± 1.85.
8. **Table 3.** Each printed t equals β/SE, but the printed p-values do not follow from those t (t = 4.00 with n = 136 gives p ≈ 0.0001; printed 0.007).
9. **Independent columns.** Of the 66 column pairs the largest |r| is 0.237 and 5 have p < 0.05 (about 3.3 expected if independent).
10. **Metadata sheet.** It lists an `ID` variable absent from `Raw_Data` and codes Gender "0 = Female, 1 = Male"; Table 3 codes "Male = 0, Female = 1".

## Not explained

- **Gender** (136 cells): no generator output found (observation 2); its 65/71 split equals Table 1's counts.
- **Tables 2–4 and the six Results correlations** do not follow from the sheet (observations 4–8), and the screen found no generator match in the article's four tables (the screen's run record: 0 hits). Where their numbers come from is not known.
- **Order of writing.** It is not known whether Table 1 or the sheet came first.
- **R.** The Methods name "SPSS (version 24) and R software (version 4.2)". R's `rnorm` uses a different algorithm, so the stream is not R's; no `replay.R` is provided.

## Open checks

- No earlier version (thesis, preprint, conference paper) of this work was located; none was searched for beyond the paper folder's own files.
- Whether the authors hold participant-level records that differ from the supplementary sheet.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## Technical notes

- Generator: NumPy's legacy `RandomState` Mersenne Twister, `normal` (the polar rejection method, which makes normals in pairs). `np.random.normal(m, s, n)` equals `m + s * RandomState(42).standard_normal(n)`. 136 is even, so no half-pair carries over; the 12 calls occupy stream positions 0–135, …, 1496–1631.
- Printed values equal `np.round(draw, 2)` in all 1,632 cells (largest |published − generated| 0.0049998, observation 12). Fifteen cells are stored as integers in the sheet (e.g. `32` for 32.00).

## Related reproductions

Same author group (Reddy R. S. and co-authors; King Khalid University is named in each paper's XML). Each repository reproduces that paper's supplementary data from a seeded NumPy normal stream with (mean, sd) pairs printed in its tables.

- [repository](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11829552-10.1186--s13018-025-05572-y-ra-cervical-proprioception): Alkhamis et al., J Orthop Surg Res 2025, rheumatoid arthritis proprioception; shared authors Alkhamis, Koura, Reddy; seed 0.
- [repository](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC11907991-10.1186--s13018-025-05683-6-hypermobility-lumbar-proprioception): ALMohiza & Reddy, J Orthop Surg Res 2025, hypermobility; shared authors Reddy; seed 0.
- [repository](https://github.com/Metascience-Observatory-Reproductions/J-Orthop-Surg-Res-2025-PMC12254988-10.1186--s13018-025-06054-x-acl-physical-therapy): Alqahtani et al., J Orthop Surg Res 2025, ACL physical therapy; shared authors Alnakhli, Alyazedi, Reddy; seed 42.
- [repository](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2024-PMC10871501-10.1371--journal.pone.0298625-hip-oa-raw-data): Alkhamis et al., PLOS ONE 2024, hip osteoarthritis; shared authors Alkhamis, Alshahrani, Koura, Mukherjee, Reddy; seed 0.
- [repository](https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC12161550-10.1371--journal.pone.0323457-cervicocephalic-kinesthesia): Anand et al., PLOS One 2025, cervicocephalic kinesthesia; shared authors Koura, Mukherjee, Reddy; seed 42.
- [repository](https://github.com/Metascience-Observatory-Reproductions/Front-Bioeng-Biotechnol-2025-PMC12457825-10.3389--fbioe.2025.1622679-fibromyalgia-proprioception): Kandakurti et al., Front Bioeng Biotechnol 2025, fibromyalgia; shared authors Alkhamis, Alnakhli, Alyazedi, Koura, Mukherjee, Reddy; seed 42.
- [repository](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Medicine-2026-PMC13066311-10.3389--fmed.2026.1760680-tka-asymmetry-raw-data): Koura et al., Front Med 2026, knee arthroplasty; shared authors Koura, Reddy; seed 42.
- [repository](https://github.com/Metascience-Observatory-Reproductions/Front-Aging-Neurosci-2025-PMC12230001-10.3389--fnagi.2025.1615399-t2dm-proprioception-sway): Kardm et al., Front Aging Neurosci 2025, type 2 diabetes; shared authors Alkhamis, Alnakhli, Reddy; seed 42.
- [repository](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Neurology-2025-PMC12133549-10.3389--fneur.2025.1601778-tdcs-parkinsonism): Reddy et al., Front Neurol 2025, tDCS in Parkinsonism; shared authors Reddy; seed 42.
- [repository](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Pediatrics-2025-PMC12198138-10.3389--fped.2025.1595125-scoliosis-balance): Koura et al., Front Pediatr 2025, adolescent scoliosis; shared authors Koura, Reddy; seed 42.
- [repository](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychiatry-2025-PMC12170642-10.3389--fpsyt.2025.1610894-falls-balance-cognition): Alkhamis et al., Front Psychiatry 2025, falls and cognition; shared authors Alkhamis, Alshahrani, Alnakhli, Koura, Mukherjee, Alyazedi, Reddy; seed 42.
- [repository](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2024-PMC11416960-10.3389--fpubh.2024.1415882-physiotherapy-older-adults): Reddy et al., Front Public Health 2024, physiotherapy in older adults; shared authors Alkhamis, Alnakhli, Alshahrani, Koura, Mukherjee, Reddy; seed 0.
- [repository](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Public-Health-2025-PMC11782224-10.3389--fpubh.2025.1497079-clbp-posture-demographics): Alshahrani et al., Front Public Health 2025, chronic low back pain and posture (the same condition); shared authors Reddy; seed 42.
- Related flagged paper (no reproduction repo yet): Alhefzi et al., Front Bioeng Biotechnol 2026, gait asymmetry after ACL reconstruction (10.3389/fbioe.2026.1762965); shared authors Alkhamis, Alyazedi, Koura, Mukherjee, Reddy.
- Related flagged paper (no reproduction repo yet): Raizah et al., Front Med 2026, rotator cuff repair (10.3389/fmed.2026.1743180); shared authors Alkhamis, Alshahrani, Alyazedi, Koura, Mukherjee, Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis et al., Front Med 2026, knee osteoarthritis frailty (10.3389/fmed.2026.1772639); shared authors Alkhamis, Reddy.
- Related flagged paper (no reproduction repo yet): Alshahrani & Reddy, Front Aging Neurosci 2025, pain and balance in aging (10.3389/fnagi.2025.1656854); shared authors Alshahrani, Reddy.
- Related flagged paper (no reproduction repo yet): Kardm et al., Front Public Health 2026, pediatric musculoskeletal pain (10.3389/fpubh.2026.1689311); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Reddy et al., PeerJ 2024, shoulder weakness in type 2 diabetes (10.7717/peerj.17630); shared authors Alkhamis, Alnakhli, Alqhtani, Alshahrani, Koura, Mukherjee, Reddy.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-13-20372-s001.xlsx [Raw_Data], column 'Age' | `np.random.seed(42)`, then `np.random.normal(45.32, 10.54, 136)` | — | 0–135 | 136 of 136 |
| F1B2 | peerj-13-20372-s001.xlsx [Raw_Data], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(26.78, 3.45, 272)` | — | 136–271 | 136 of 136 |
| F1B3 | peerj-13-20372-s001.xlsx [Raw_Data], column 'Duration_Pain_Months' | `np.random.seed(42)`, then `np.random.normal(24.31, 8.67, 408)` | — | 272–407 | 136 of 136 |
| F1B4 | peerj-13-20372-s001.xlsx [Raw_Data], column 'VAS' | `np.random.seed(42)`, then `np.random.normal(5.45, 2.34, 544)` | — | 408–543 | 136 of 136 |
| F1B5 | peerj-13-20372-s001.xlsx [Raw_Data], column 'ODI' | `np.random.seed(42)`, then `np.random.normal(35.21, 12.56, 680)` | — | 544–679 | 136 of 136 |
| F1B6 | peerj-13-20372-s001.xlsx [Raw_Data], column 'PCS' | `np.random.seed(42)`, then `np.random.normal(21.45, 6.32, 816)` | — | 680–815 | 136 of 136 |
| F1B7 | peerj-13-20372-s001.xlsx [Raw_Data], column 'FABQ' | `np.random.seed(42)`, then `np.random.normal(23.12, 7.48, 952)` | — | 816–951 | 136 of 136 |
| F1B8 | peerj-13-20372-s001.xlsx [Raw_Data], column 'Plank_Endurance_s' | `np.random.seed(42)`, then `np.random.normal(47.89, 15.67, 1088)` | — | 952–1087 | 136 of 136 |
| F1B9 | peerj-13-20372-s001.xlsx [Raw_Data], column 'Side_Bridge_Endurance_s' | `np.random.seed(42)`, then `np.random.normal(35.23, 12.45, 1224)` | — | 1088–1223 | 136 of 136 |
| F1B10 | peerj-13-20372-s001.xlsx [Raw_Data], column 'Back_Extensor_Endurance_s' | `np.random.seed(42)`, then `np.random.normal(70.15, 18.34, 1360)` | — | 1224–1359 | 136 of 136 |
| F1B11 | peerj-13-20372-s001.xlsx [Raw_Data], column 'TUG_s' | `np.random.seed(42)`, then `np.random.normal(8.32, 1.67, 1496)` | — | 1360–1495 | 136 of 136 |
| F1B12 | peerj-13-20372-s001.xlsx [Raw_Data], column '5TSTS_s' | `np.random.seed(42)`, then `np.random.normal(11.45, 2.12, 1632)` | — | 1496–1631 | 136 of 136 |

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
| `PeerJ-2025-PMC12721122-10.7717--peerj.20372-core-endurance-low-back-pain.csv` | the `Raw_Data` sheet, transcribed unchanged |
| `supplementary_metadata_sheet.csv` | the `Metadata` sheet, transcribed |
| `replay.py` | regenerates the 12 numeric columns with NumPy, compares every cell, writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | published, exact generated value and difference per numeric cell |
| `checks.py` | the supporting observations above (needs NumPy and SciPy) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The Deanship of Research and Graduate Studies at King Khalid University funded this work through large group research under grant number RGP. 2/22/46. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
