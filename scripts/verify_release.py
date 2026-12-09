"""Verify the frozen Kaggle artifacts without executing notebook or model code."""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
from pathlib import Path
import zipfile


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
PREFIX = "CLARITY_Phase3/"
MANIFEST_NAME = PREFIX + "release_manifest.json"
NOTEBOOKS = ROOT / "notebooks"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def source_text(cell):
    return "".join(cell["source"])


def code_cells(path):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    return [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]


def source_fingerprint(cells):
    source_cell = next(cell for cell in cells if "SOURCE_STAGES = (" in source_text(cell))
    tree = ast.parse(source_text(source_cell))
    assignment = next(
        node for node in tree.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "SOURCE_STAGES" for target in node.targets)
    )
    stages = ast.literal_eval(assignment.value)
    text = json.dumps(stages, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def verify_notebooks(manifest):
    clean = code_cells(NOTEBOOKS / "CLARITY_Thesis_Kaggle.ipynb")
    executed = code_cells(NOTEBOOKS / "CLARITY_Thesis_Kaggle_executed.ipynb")
    require(
        [source_text(cell).strip() for cell in clean] == [source_text(cell).strip() for cell in executed],
        "The clean and executed notebook sources differ.",
    )
    require(
        source_fingerprint(executed) == manifest["configuration"]["source_sha256"],
        "Notebook executable source hash differs from the canonical run.",
    )
    require(all(cell["execution_count"] is not None for cell in executed), "Some code cells were not executed.")
    outputs = [output for cell in executed for output in cell["outputs"]]
    require(not any(output["output_type"] == "error" for output in outputs), "Notebook has an error output.")
    images = sum("image/png" in output.get("data", {}) for output in outputs)
    require(images == 14, f"Expected 14 displayed figures, got {images}.")
    messages = "\n".join("".join(output["text"]) for output in outputs if output["output_type"] == "stream")
    run_line = f'Run ID: {manifest["run_id"]} | Execution ID: {manifest["execution_id"]}'
    require(run_line in messages, "Executed notebook run or execution ID differs.")
    require(
        f'Verified 14 PDFs and 14 CSVs | Execution {manifest["execution_id"]}' in messages,
        "Expected final output verification message is missing.",
    )


def verify_portable_files(manifest):
    files = manifest["files"]
    portable = {name for name in files if not name.endswith((".joblib", ".joblib.sha256"))}
    base = RESULTS / PREFIX
    present = {path.relative_to(RESULTS).as_posix() for path in base.rglob("*") if path.is_file()}
    require(present == portable | {MANIFEST_NAME}, "The portable file inventory differs from the canonical manifest.")
    for name in portable:
        path = RESULTS / name
        expected = files[name]
        require(path.stat().st_size == expected["bytes"] and sha256(path) == expected["sha256"],
                f"Integrity check failed for {name}.")
    data_file = base / "checkpoints" / "HMEQ_Data.arff"
    require(sha256(data_file) == manifest["configuration"]["data_sha256"], "Input data hash differs.")
    require((ROOT / "requirements.txt").read_bytes() == (base / "audit" / "requirements.txt").read_bytes(),
            "Repository requirements differ from the Kaggle record.")
    for i in range(1, 15):
        figure = base / "figures" / f"Figure_{i:02}.pdf"
        with figure.open("rb") as handle:
            require(handle.read(5) == b"%PDF-", f"Invalid PDF header in {figure.name}.")
        with (base / "tables" / f"Table_{i:02}.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        require(rows and all(row["execution_id"] == manifest["execution_id"] for row in rows),
                f"Table {i} is empty or belongs to a different execution.")
    return len(portable)


def verify_archive(path, manifest):
    expected_archive_hash = (RESULTS / "canonical-archive.sha256").read_text().split()[0]
    require(sha256(path) == expected_archive_hash, "Original archive SHA-256 differs.")
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)), "Duplicate paths in archive.")
        require(set(names) == set(manifest["files"]) | {MANIFEST_NAME}, "Archive member list differs.")
        require(archive.read(MANIFEST_NAME) == (RESULTS / MANIFEST_NAME).read_bytes(), "Archive manifest differs.")
        for name, metadata in manifest["files"].items():
            require(archive.getinfo(name).file_size == metadata["bytes"], f"Archive member size differs for {name}.")
            with archive.open(name) as stream:
                checksum = hashlib.file_digest(stream, "sha256").hexdigest()
            require(checksum == metadata["sha256"], f"Archive member checksum differs for {name}.")
    return len(manifest["files"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Path to the complete canonical Kaggle ZIP")
    args = parser.parse_args()
    manifest = json.loads((RESULTS / MANIFEST_NAME).read_text(encoding="utf-8"))
    try:
        verify_notebooks(manifest)
        files = verify_portable_files(manifest)
        print(f"PASS: execution {manifest['execution_id']}, two matching notebooks, "
              f"14 PDF figures, 14 CSV tables and {files} portable files.")
        if args.archive is not None:
            checked = verify_archive(args.archive, manifest)
            print(f"PASS: canonical ZIP and {checked} manifest-listed archive members.")
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as error:
        parser.exit(1, f"FAIL: {error}\n")


if __name__ == "__main__":
    main()
