# GitHub and Zenodo release checklist

The proposed release is **`v1.0.0`**. Both metadata files use version `1.0.0` and the author name Parth Sangani. Before publication, confirm attribution and authority to publish the software under the included MIT licence. The dataset terms are recorded separately in [DATA_LICENSE.md](DATA_LICENSE.md).

1. Run `python scripts/verify_release.py`. Commit the contents of this folder, including `.zenodo.json`, `.gitignore` and `CITATION.cff`, to the intended GitHub repository. The enclosing delivery folder and its `release-assets` directory are outside the repository.
2. Connect and enable the intended repository in Zenodo **before** publishing the GitHub release. When both metadata files exist, Zenodo uses `.zenodo.json` for ingest. [Enable a repository](https://help.zenodo.org/docs/vcs/enable-repository/) · [Zenodo metadata](https://help.zenodo.org/docs/vcs/describe-software/zenodo-json/)
3. Create and publish the GitHub release from the verified commit using tag `v1.0.0`. Use [RELEASE_NOTES.md](RELEASE_NOTES.md) for the release description. Attach the separately supplied canonical Kaggle results ZIP as a GitHub release asset if you want to distribute the complete checkpoint bundle. The tagged repository already contains the portable verification evidence. Check the DOI record's actual file list before relying on it to distribute additional assets.
4. Open the archived Zenodo record and confirm the title, author, software licence, version and record files. Open and record the **version-specific DOI** for the thesis and submission. [Archive a GitHub release](https://help.zenodo.org/docs/vcs/archive-software/vcs-upload/)
5. Submit the verification conversation link, GitHub release link and Zenodo version DOI as requested by the professor.

This delivery is staged locally. GitHub publication and DOI registration occur during release.
