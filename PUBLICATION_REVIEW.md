# Dataset rights and publication review

**Review date:** 9 December 2026. **Decision:** private repository staging only; public release and Zenodo deposit not yet cleared.

## Evidence

- Exact source: [OpenML HMEQ_Data, ID 43337, version 2](https://www.openml.org/d/43337). The [dataset API record](https://www.openml.org/api/v1/json/data/43337) retrieved through web research reports public visibility, active status, CC0: Public Domain, file ID 22102162 and MD5 `4bf8f0e280258bfcb084b7a0806bb87c`. The web copy is indexed, not a fresh download of the ARFF.
- The archived ARFF in the private results ZIP was hashed locally: SHA-256 `760f6a54019189ed83e8909b4ccf008736b700ff2925589d8475eca4c6965e58`; MD5 matches the published record. Its 13 field names contain no direct name, address or borrower ID fields; this is not proof of anonymization.
- [CC0 1.0 deed](https://creativecommons.org/publicdomain/zero/1.0/) permits redistribution of rights validly waived by the rights holder, but does not clear others' privacy rights or warrant ownership.
- [SAS HMEQ documentation](https://support.sas.com/documentation/cdl/en/stathpug/68163/HTML/default/stathpug_hpsplit_examples04.htm) describes the 5,960-record HMEQ teaching dataset. The [Credit Risk Analytics companion site](https://www.creditriskanalytics.net/datasets-private2.html) also distributes HMEQ and requests a book reference. These corroborate the teaching context, not a complete chain of title for the OpenML copy. No upstream grant of unrestricted redistribution or independent confirmation of the uploader's authority was established.

Suggested academic attribution: OpenML, HMEQ_Data, version 2, dataset ID 43337. Also acknowledge B. Baesens, D. Roesch and H. Scheule (2016), *Credit Risk Analytics: Measurement Techniques, Applications and Examples in SAS*, Wiley, as a related HMEQ teaching source; do not imply this is proven original ownership.

## File-level review and release decision

The staging archive contains the executed notebook, 14 figures, 14 main CSV tables, four supplementary CSV tables, aggregate audit records, and documentation/helpers. CSV column headings and notebook display/plot source were inspected. Raw ARFF, row-level predictions, split manifests, trained model/checkpoint files, full results ZIP, university documents and the proposed MIT license remain outside this upload-only archive. No raw-data or individual-prediction file is included. This is a conservative screening, not a comprehensive privacy audit.

Two reliability audit CSVs contain small nonempty bins: `reliability_bin_counts.csv` has a minimum positive count of 3; `subgroup_reliability_bins.csv` has a minimum positive count of 1. Published plots can reveal small-bin summaries too (including Figures 05 and 10 and corresponding notebook outputs). Review these for disclosure risk before public distribution; consider suppression or coarsening with supervisor approval, consistently across tables, figures, and notebook outputs. Do not silently alter the original evidence. The notebook metadata retains a private Kaggle input reference; the data-access audit retains a private input path. Review/redact these in a separate public copy if publication is approved. The original notebook is preserved unchanged.

## Gates before a public release or DOI

1. Confirm with the supervisor/university that sharing this research code, derived outputs and related metadata is permitted, including applicable ethics/data-protection requirements.
2. Confirm the software rights holder and approve the proposed MIT license or another suitable license. No license grant is effective yet.
3. Keep the third-party ARFF and all row-level artifacts private unless rights and privacy are separately cleared. Reproduction should use the documented source and checksum rather than redistributing the dataset.
4. Review small-bin disclosure and private metadata; create a separately documented public copy if needed, retaining the original executed notebook privately.
5. Approve the actual public repository contents before creating a release and Zenodo DOI. Do not include the full results ZIP or student-ID documents in the release.

The review does not certify legal compliance, confirm anonymization, or assert university approval. No new dataset download, dependency installation, model retraining, publication, release or DOI was performed.
