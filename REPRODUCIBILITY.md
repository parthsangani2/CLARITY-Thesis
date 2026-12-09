# Reproducibility guide

## 1. Recorded experiment

Successful saved Kaggle notebook: `CLARITY_Final`, version 1, CPU (no accelerator), executed 9 December 2026 UTC. The archived interactive-run environment records Python 3.13.18, Linux x86_64, four logical CPUs and a one-thread numerical configuration. Numerical dependencies are pinned in `requirements.txt`; the recorded ARFF parser is `sklearn.externals._arff` 2.4.0. These pins describe the recorded run, not a complete transitive lockfile. Jupyter tools were not version-pinned in that record.

## 2. Kaggle (preferred)

1. Import `clarity-final.ipynb` into a new notebook rather than overwriting the verified version.
2. Attach the exact `HMEQ_original.arff` as an input dataset you are authorized to use. The code recursively searches `/kaggle/input` for the expected filename and SHA-256; it can also fetch the original OpenML data when internet access is available.
3. Select CPU/no accelerator. Use the recorded dependency versions where possible. If the Kaggle image differs, record the new versions and compare the results; do not describe an untested environment as identical.
4. Use a clean session without old checkpoints. Execute every cell in order. The configuration must load 5,960 records with the pinned SHA-256. A successful execution ends with `Internal consistency checks passed.` and the archive path.
5. Save a version using Save & Run All, verify its successful status, and download the generated `/kaggle/working/CLARITY_results.zip` and executed notebook for the new run.

## 3. Local Linux or Windows Subsystem for Linux (WSL)

The notebook imports the Unix `resource` module, so native Windows is not a supported unchanged-code route. Use Linux/WSL with Python 3.13 where possible. From a writable copy of the repository, in a bash shell:

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-notebook.txt
python -m pip check
python -m ipykernel install --user --name clarity-phase4 --display-name "CLARITY Phase 4"
python scripts/verify_integrity.py
python scripts/download_data.py
jupyter nbconvert --to notebook --execute \
  --ExecutePreprocessor.kernel_name=clarity-phase4 \
  --ExecutePreprocessor.timeout=-1 \
  --output clarity-reproduced.ipynb clarity-final.ipynb
```

The optional downloader requires internet access; an already verified local ARFF can be used instead. The exact Python patch version and numerical pins may not be available on every platform or index. If installation fails, use Kaggle or a compatible environment and record the differences. No local clean-install or full retraining was performed in Step 33. If the bundled sklearn ARFF parser is unavailable, the notebook also supports `liac-arff==2.5.0`; installing it is an environment change and must be recorded. Avoid installing it unnecessarily if the recorded parser is available.

## 4. Outputs, checkpoints and safety

Local execution writes `CLARITY_results/` and `CLARITY_results.zip` in the working directory; on Kaggle it uses `/kaggle/working`. The dedicated generated-results directory is removed at initialization and recreated. Back it up before rerunning. The output archive includes data, figures, tables, audit files, individual predictions and trained pickle models. It is not automatically suitable for publication.

Checkpoint files are under `CLARITY_checkpoints/`. The notebook enables resume by default and uses a manually assigned source fingerprint, dataset hash, settings and versions for its checkpoint identity. For a clean replication, start in a fresh directory/session or move the checkpoint directory aside. If editing the experimental source, invalidate old checkpoints or set `RESUME=False` in a separate working copy. Never load checkpoint or model pickle files received from an untrusted source. Preserve the verified notebook unchanged.

## 5. Verification of a reproduced run

- Check the SHA-256 and dataset counts against `DATA.md`.
- Confirm all five seeds (42, 7, 21, 84, 123), 1,000 bootstrap draws, 100 random queue repetitions and 20 timing repetitions in the generated configuration.
- Check for 14 `Figure_*.pdf` files, 14 `Table_*.csv` files, four supplementary tables and no notebook error outputs.
- Inspect `audit/verification_checks.csv` for the recorded 1,765 PASS entries (45 model, 440 stress, 1,280 deterministic queue records).
- Compare principal metrics and the generated summary with `results/RESULTS_SUMMARY.md` and the archived CSVs. Investigate discrepancies, report differences in software and environment, and allow for floating-point variation. Runtime and resource measurements are descriptive and may differ between runs.

The manifest verifies the **staged files**, not the scientific validity of the experiments. To verify it, run `python scripts/verify_integrity.py` from the repository root. The helper uses only the Python standard library. Regenerate the manifest after intentional edits; do not rewrite it merely to suppress a mismatch.

## Documentation references

- Jupyter nbconvert execution: https://nbconvert.readthedocs.io/en/latest/execute_api.html
- Citation File Format 1.2.0: https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md
- GitHub repository licensing: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
