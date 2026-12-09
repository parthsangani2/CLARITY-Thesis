# CLARITY

[![DOI](https://zenodo.org/badge/github/1489268163.svg)](https://doi.org/10.5281/zenodo.25025810)

CLARITY is the reproducibility package for the master's thesis *Uncertainty Calibrated Credit Risk Scoring with Missing Data Robustness and Human Review Prioritization*, by Parth Sangani.

The experiments compare logistic regression and random forest on HMEQ. The seven research questions cover baseline performance, missing indicators, sigmoid calibration, missing-data stress, reliability across missingness groups, review prioritization at a fixed budget, and the trade-off between review workload, residual error and computation.

The canonical Kaggle execution is **`20261209t202423z-23b3cd90`**. The clean and executed notebooks have the same executable source. The main analysis uses seed 42. Four additional splits assess sensitivity to splitting, and 1,000 paired test-set bootstrap resamples quantify uncertainty conditional on the fitted models.

| Repository path | Contents |
| --- | --- |
| [notebooks/CLARITY_Thesis_Kaggle.ipynb](notebooks/CLARITY_Thesis_Kaggle.ipynb) | Clean, rerunnable version |
| [notebooks/CLARITY_Thesis_Kaggle_executed.ipynb](notebooks/CLARITY_Thesis_Kaggle_executed.ipynb) | Original, matching Kaggle execution with displayed figures and tables |
| [results/CLARITY_Phase3/figures](results/CLARITY_Phase3/figures) | All 14 figure PDFs |
| [results/CLARITY_Phase3/tables](results/CLARITY_Phase3/tables) | All 14 CSV tables |
| [results/CLARITY_Phase3/audit](results/CLARITY_Phase3/audit) | Metrics, predictions, partitions, masks, review queues, timing replicates and validation |
| [results/CLARITY_Phase3/checkpoints](results/CLARITY_Phase3/checkpoints) | Input ARFF and run metadata |
| [results/CLARITY_Phase3/release_manifest.json](results/CLARITY_Phase3/release_manifest.json) | Unmodified Kaggle manifest, including hashes for the complete original ZIP |
| [requirements.txt](requirements.txt) | Package versions used for the Kaggle execution |
| [REPRODUCIBILITY.md](REPRODUCIBILITY.md) | Run and verification instructions |
| [RELEASE.md](RELEASE.md) | GitHub and Zenodo release checklist |

## Verify the archived results

From the repository root, run the standard-library verifier with Python 3.11 or later.

```sh
python scripts/verify_release.py
```

It verifies the committed payload against the original Kaggle manifest and matches the notebook source, run identity, and displayed figure count. The separately supplied original Kaggle ZIP contains the resumable checkpoints and serialized models. Verify it by passing its path.

```sh
python scripts/verify_release.py --archive ../release-assets/CLARITY_Thesis_Results_20261209t202423z-23b3cd90.zip
```

## Run the experiment

Import the clean notebook into Kaggle, select CPU, and run all cells in order. You can use the bundled ARFF as an attached input. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for the environment and checkpoint settings. A new execution gets its own ID. Figure 14 and Table 14 describe the host that ran that execution.

## Citation and scope

The citation metadata is in [CITATION.cff](CITATION.cff) and [.zenodo.json](.zenodo.json). The versioned DOI will be assigned when the release is archived. See [LICENSE](LICENSE) and [DATA_LICENSE.md](DATA_LICENSE.md) for software and dataset terms.

This repository contains the verified master's thesis experiment. The additional journal experiments are maintained separately.
