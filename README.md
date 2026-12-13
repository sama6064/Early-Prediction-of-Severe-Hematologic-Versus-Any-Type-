# Early prediction of severe hematologic toxicity after the first AE reporting period (CALGB 40603)

Code for *Early Prediction of Severe Hematologic Versus Any-Type Toxicity After the First Adverse-Event Reporting Period of Neoadjuvant Chemotherapy: A Landmark Analysis of CALGB 40603 Trial Data*.

The landmark is the end of each patient's first adverse-event (AE) reporting period (median day 46, IQR 43-50, counted from registration). Adverse events are recorded per reporting period with the worst grade in that period, so a calendar-day landmark cannot be built from these data.

| File | Content |
|---|---|
| `RAQEEB_Toxicity_Landmark_v3.ipynb` | Every result in the paper, in the order of the paper, from one run with fixed seeds. Saved with outputs. |
| `make_figures.py` | Draws Fig. 1 and Fig. 2 of the paper from the notebook's saved results. |
| `results/` | Outputs of the notebook (aggregate tables only, no patient-level data). `key_numbers.csv` lists the main numbers quoted in the paper. |
| `supplementary/` | TRIPOD+AI checklist (Additional file 1) and predictor definitions with missingness and means by outcome (Additional file 2). |
| `requirements.txt` | Package versions used. |

## Notebook sections

| Section | Paper |
|---|---|
| 1-3 | Methods: data, features, landmark cohort and outcome |
| 4 | Evaluation tools: nested cross-validation, bootstrap, calibration |
| 5 | RQ1: primary model and comparison of learners (learner-comparison table; all paired tests in `results/learner_tests.csv`) |
| 6 | RQ2: comparison with what the clinician already knows (clinician-comparison table) |
| 7 | Calibration, risk groups and decision curves (Fig. 2) |
| 8 | Final model |
| 9 | Sensitivity analyses (including patients with no later AE report and events by treatment phase) and sample size |
| 10 | RQ3: specific outcomes versus any grade >=3 AE (specific-outcomes table) |
| 11 | Subgroups and permutation importance |
| 12 | Key numbers |

## Data

Not included. The trial data are available to registered researchers from [Project Data Sphere](https://www.projectdatasphere.org) (CALGB 40603, Alliance). Place the two files in `data/`:

```
data/treated2.csv
data/aeclean.csv
```

## Run

```
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute RAQEEB_Toxicity_Landmark_v3.ipynb
python make_figures.py
```

The full run takes about an hour. Setting the environment variable `RAQEEB_FAST=1` runs a reduced version for a quick check; its numbers are not those of the paper.
