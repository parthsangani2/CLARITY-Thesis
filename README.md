# CLARITY

**Uncertainty Calibrated Credit Risk Scoring with Missing Data Robustness and Human Review Prioritization**

Master’s thesis research, Idea 6.3 — Parth Sangani, University of Europe for Applied Sciences. Supervisor: Prof. Raja Hashim Ali.

**Status:** Phase 4, iteration 2 (release candidate); successful Kaggle `CLARITY_Final`, version 1. This is a private staged research artifact, not a deployed lending system, published article or public release. The planned release tag is `v1.0.0`; repository URL, release date and DOI are pending.

## Research design

CLARITY evaluates logistic regression (LR) and random forest (RF), with and without missingness indicators, before and after sigmoid probability calibration. A constant baseline provides context. HMEQ contains 5,960 historical granted-loan records, 12 inputs and a binary BAD target (1,189 positive, 4,771 negative). The five stratified 60/20/20 training/calibration/test splits use seeds 42, 7, 21, 84 and 123; seed 42 is primary. Preprocessing and three-fold Brier-based tuning are confined to training data; sigmoid calibration uses a separate calibration set. Controlled additional missingness, missingness subgroups and simulated error-review queues are evaluated on held-out data.

| Question | Outputs |
|---|---|
| RQ1 — Model comparison | Tables 01–02; Figures 01–02 |
| RQ2 — Missingness indicators | Tables 03–04; Figures 03–04 |
| RQ3 — Sigmoid calibration | Tables 05–06; Figures 05–06 |
| RQ4 — Additional missingness and DEBTINC outage | Tables 07–08; Figures 07–08 |
| RQ5 — Missingness subgroup reliability | Tables 09–10; Figures 09–10 |
| RQ6 — Error capture at a fixed review budget | Tables 11–12; Figures 11–12 |
| RQ7 — Workload, remaining errors and computing cost | Tables 13–14; Figures 13–14 |

Four supplementary tables report exploratory Phase 4 diagnostics. They were motivated by earlier results and are not independent confirmatory evidence.

## Selected findings

Primary seed 42, from the archived [generated summary](results/RESULTS_SUMMARY.md): plain RF ROC-AUC 0.9358 versus plain LR 0.7706; adding missingness indicators to LR improved AUC by 0.1285 and reduced Brier score by 0.0386. Calibration effects were mixed. Under 30% added random masking, raw LR with indicators lost 0.1913 AUC on average across three masks, illustrating vulnerability to changed missingness. The borderline rule for raw LR with indicators captured 36.8% of classification errors using a 10% review budget (random selection approximately 10%). This is a retrospective prioritization metric, not an observed human correction rate.

## Repository contents

- `clarity-final.ipynb` — original executed notebook, including outputs; preserved unchanged.
- `requirements.txt` — exact direct numerical-library versions recorded by the experiment.
- `requirements-notebook.txt` — additional Jupyter execution dependencies, not part of the recorded environment lock.
- `REPRODUCIBILITY.md` — Kaggle and Linux/WSL instructions, input verification, outputs and checkpoint safety.
- `DATA.md` — dataset identifier, checksum, data access and redistribution status.
- `CITATION.cff` — provisional software citation metadata; DOI to be added after archiving.
- `PUBLICATION_REVIEW.md` — dataset rights, privacy screening and remaining public-release gates.
- `LICENSE_STATUS.md` — code licensing decision pending rights-holder approval.
- `results/` — 14 PDF figures, 14 main CSV tables, four supplementary CSV tables, selected audit records and generated summary.
- `scripts/` — optional download and checksum verification helpers; not used in the original experiments.
- `SHA256SUMS.txt` — SHA-256 manifest of the staged repository, excluding the manifest itself.

The full original results ZIP, raw data, individual predictions, trained models, full split evidence and university documents are kept outside the proposed repository. The curated results come from the interactive run; the executed notebook is from the subsequent successful saved version. The generated numerical summaries match, but runtime measurements are run-specific and the saved-version ZIP has not been separately byte-compared.

## Quick start

Use Kaggle with CPU execution and the original HMEQ ARFF attached, or follow [the reproduction guide](REPRODUCIBILITY.md) for a Linux environment. The notebook verifies the input SHA-256 and writes generated results into a dedicated `CLARITY_results/` directory plus `CLARITY_results.zip`. Do not run untrusted pickle files or reuse unrelated checkpoints.

## Limitations and responsible use

The study uses one historical dataset of granted loans, with unknown natural missingness mechanisms and no feature-availability timestamps. Predictive associations do not establish causal relationships or guarantee that features would be available before a lending decision. No prospective validation, protected-group fairness evaluation or actual reviewer study was conducted. The experiments use a simulated decision threshold rather than a real underwriting policy. Results should not be used to approve or deny credit.

## Citation and licensing

See [CITATION.cff](CITATION.cff) for the provisional software citation. The versioned DOI and repository URL will be added when available. Credit the HMEQ source separately (see [DATA.md](DATA.md)). No open-source license is granted by this staging package; see [LICENSE_STATUS.md](LICENSE_STATUS.md). See [PUBLICATION_REVIEW.md](PUBLICATION_REVIEW.md) for Step 34 findings. Private staging only; public release and DOI are pending approval.
