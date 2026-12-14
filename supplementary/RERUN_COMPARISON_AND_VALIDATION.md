# Reproducibility and validation report

## Full rerun of the original notebook
- Completed successfully; all 18 result CSVs were byte-identical to the saved originals.
- Text outputs of the notebook were identical in 24 of 26 code cells; the other 2 differed only in column padding (no numbers).

## Full run of the final notebook in a clean environment
- Environment created from `requirements.txt`: Python 3.13.18, pandas 2.3.3, scikit-learn 1.9.1, imbalanced-learn 0.14.2, numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2.
- The notebook completed successfully. The 18 primary result CSVs were byte-identical to the originals, so the primary analysis is unchanged.
- New files only: `results/grade0_sensitivity.csv` and `results/grade0_sensitivity_flow.csv`.
- Grade 0 sensitivity analysis (Grade 0 counted as a valid AE report, Grade -1 not): n 340, events 134, AUC 0.735 (95% CI 0.681 to 0.785), sensitivity 0.659, specificity 0.699. The landmark changed for 4 patients (all in the at-risk cohort); median landmark day 46 (IQR 43-50); same patients as the primary cohort.
- Mean doxorubicin doses in the 285 at-risk patients who completed treatment: 3.93.

## Requirements installation test
- `requirements.txt` was installed with `pip install -r requirements.txt` in a clean virtual environment (Python 3.13.18): the installation succeeded and `pip check` reported no broken requirements.
- Installed versions: scikit-learn 1.9.1, imbalanced-learn 0.14.2, pandas 2.3.3, numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2, jupyter 1.1.1 (ipykernel 7.4.0, nbconvert 7.18.0, notebook 7.6.6).
- Data preparation gave identical cohorts and features under pandas 2.3.3 and pandas 3.0.5; the full analysis was run with pandas 2.3.3.
