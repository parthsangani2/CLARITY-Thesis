# Data access and provenance

Dataset: HMEQ_Data, OpenML ID **43337**, version **2**. Source record: https://www.openml.org/d/43337

Original ARFF download recorded in the experiment metadata: https://openml.org/data/v1/download/22102162/HMEQ_Data.arff

| Property | Recorded value |
|---|---|
| Rows | 5,960 |
| Input variables | 12 |
| BAD = 0 | 4,771 |
| BAD = 1 | 1,189 |
| Duplicate rows beyond first | 0 |
| Missing target | 0 |
| SHA-256 | `760f6a54019189ed83e8909b4ccf008736b700ff2925589d8475eca4c6965e58` |
| MD5 | `4bf8f0e280258bfcb084b7a0806bb87c` |

The recorded OpenML metadata lists `CC0: Public Domain`. The indexed OpenML API record was cross-checked in Step 34 and the archived ARFF matches its MD5. Upstream redistribution authority and privacy clearance remain unconfirmed; see [PUBLICATION_REVIEW.md](PUBLICATION_REVIEW.md). The code license does not apply to third-party data. The raw ARFF and row-level artifacts are excluded from this private staging repository as a precaution.

## Obtain the input

Run `python scripts/download_data.py` from the repository root, or retrieve the original ARFF from OpenML and save it as `data/HMEQ_original.arff`. Use only the exact byte-matching file, not a converted CSV or Parquet file. The helper validates the SHA-256 before saving. The notebook also validates the dataset and checks the target counts.

If the original file cannot be downloaded, use the matching file from the locally preserved experimental archive if you are authorized to use it. Do not silently substitute another dataset or bypass the checksum. The notebook can also fetch OpenML metadata and its referenced ARFF when no matching local file is detected and internet access is enabled.

## Recorded evidence

See `results/audit/openml_metadata.json`, `data_access.json`, `data_dictionary.csv`, `arff_parser.json` and `configuration.json` in the same folder. The source path in the archived audit is the original private Kaggle input path; it is not a public download link. The dataset represents historical granted loans, not current applicants or an externally validated lending population.
