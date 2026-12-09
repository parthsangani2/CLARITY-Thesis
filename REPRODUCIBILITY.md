# Reproducibility

## Canonical environment and input

- Kaggle CPU, Intel Xeon at 2.20 GHz, four logical CPUs available, 31.35 GiB RAM, one worker thread.
- Python 3.13.18 and the direct dependency versions in [requirements.txt](requirements.txt).
- HMEQ_Data v2, OpenML 43337. The exact ARFF is at `results/CLARITY_Phase3/checkpoints/HMEQ_Data.arff`.
- Canonical execution `20261209t202423z-23b3cd90`. The ID and SHA-256 values are recorded in the [original manifest](results/CLARITY_Phase3/release_manifest.json).

## Fresh run on Kaggle

1. Import [the clean notebook](notebooks/CLARITY_Thesis_Kaggle.ipynb) and select CPU.
2. With internet access, the notebook can retrieve the exact OpenML ARFF. For an offline session, attach the bundled ARFF as a Kaggle input and set `DATA_PATH` to its actual mounted path. The notebook can also find a matching attached ARFF by checksum when `DATA_PATH` is unset. The code checks the installed scikit-learn version and requires 1.8.0. An offline environment that needs the pinned version can use the notebook's `WHEELHOUSE` setting and compatible predownloaded wheels.
3. Leave `RUN_ID` and `RESUME_ARCHIVE` unset. Run all cells in order. Each execution prints its execution ID and produces one final results ZIP under the configured output root.
4. Save the executed notebook and download the final ZIP. Match the notebook's execution ID to the ZIP basename and the manifest before citing its tables or timing measurements.

## Run locally

Create a virtual environment using a compatible Python 3.13 installation and install `requirements.txt`. Use a Jupyter installation that can select this environment as its kernel. Open the clean notebook, set `DATA_PATH` to the absolute path of the bundled ARFF, and choose a writable `OUTPUT_ROOT`. Run all cells. Compare predictive and review results numerically. PDF rendering and timing can vary with platform, libraries and hardware. Kaggle measurements are the canonical thesis timings.

## Resume

In the same working directory, set `RUN_ID` to the run you want to resume. In a new session, attach a trusted progress or results ZIP from your own run and set `RESUME_ARCHIVE`. Use the same code, Python and package versions. The notebook checks source, configuration and checkpoint hashes, and recomputes missing or damaged checkpoints. Each execution publishes a distinct export even when it reuses checkpoints.

The Git snapshot provides portable CSV evidence and a clean rerun. Use the complete original results ZIP for a checkpoint restore. The verifier reads only ZIP member bytes and never loads serialized model objects.

## Verify the release

Run `python scripts/verify_release.py` from the repository root. Add `--archive /path/to/CLARITY_Thesis_Results_20261209t202423z-23b3cd90.zip` to verify every member of the original ZIP. Inspect the bundled [validation record](results/CLARITY_Phase3/audit/output_validation.json) for the run's experimental checks.

Releases used for the thesis should keep a matched notebook, manifest, figures, tables and timing report. Cross-machine reruns should reproduce the scientific results within numerical tolerance. RQ7 timings belong to the measured host and run.
