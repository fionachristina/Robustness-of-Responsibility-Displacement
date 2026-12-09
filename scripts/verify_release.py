"""Verify the checked-in notebook and aggregate release artifacts."""

import argparse
import csv
import hashlib
import io
import json
from math import isclose
from pathlib import Path
import re
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_snapshot():
    version = (ROOT / "VERSION").read_text().strip()
    require(bool(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version)), "Invalid version.")
    snapshot = ROOT / f"results/v{version}"
    citation = (ROOT / "CITATION.cff").read_text()
    require(f"version: {version}\n" in citation, "Citation version disagrees with VERSION.")
    manifest = json.loads((snapshot / "manifest.json").read_text())
    require(manifest["version"] == version, "Results manifest version disagrees with VERSION.")
    checked = {}
    for entry in manifest["files"]:
        path = ROOT / entry["path"]
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        require(digest == entry["sha256"], f"Incorrect hash for {entry['path']}.")
        checked[path] = entry
    notebook = ROOT / "notebooks/Project16_Robustness_Kaggle.ipynb"
    source_manifest = ROOT / "data/source_manifest.csv"
    results = [path for path in checked if path.parent.parent == snapshot]
    require(len(checked) == 32 and notebook in checked and source_manifest in checked,
            "The release must include the executed notebook, the source manifest, and 30 result files.")
    expected = {"figures": ".pdf", "artwork": ".eps", "tables": ".csv"}
    for kind, suffix in expected.items():
        paths = sorted((snapshot / kind).glob(f"*{suffix}"))
        require(len(paths) == 10 and all(path in checked for path in paths), f"Invalid {kind} inventory.")
    require(len(results) == 30, "Result manifest does not describe 30 files.")

    checked_notebook = json.loads(notebook.read_text())
    outputs = []
    config = ""
    for index, cell in enumerate(checked_notebook["cells"], start=1):
        if cell["cell_type"] == "code":
            source = "".join(cell["source"])
            compile(source, f"{notebook.name}:cell{index}", "exec")
            if "PINNED = {" in source:
                config = source
            require(cell["execution_count"] is not None, f"Cell {index} has no execution record.")
            outputs.extend(cell["outputs"])
    require(config, "The notebook dependency pins are missing.")
    pins = dict(line.split("==",1) for line in (ROOT / "requirements.txt").read_text().splitlines() if line)
    for name in ("numpy","pandas","scipy","matplotlib","statsmodels","pyreadstat","threadpoolctl"):
        require(f'"{name}":"{pins[name]}"' in config, f"Notebook and lock mismatch for {name}.")
    require(all(output["output_type"] != "error" for output in outputs), "Notebook has an error output.")
    require(sum("image/png" in output.get("data", {}) for output in outputs) == 10,
            "Notebook must display 10 figures.")
    require(sum("text/html" in output.get("data", {}) for output in outputs) == 11,
            "Notebook must display 10 tables and one archive link.")

    with source_manifest.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    require([int(row["Analysis cases"]) for row in records] == [276, 256], "Unexpected study sample sizes.")
    for row in records:
        require(bool(re.fullmatch(r"[a-f0-9]{64}", row["SHA-256"])), "Invalid source checksum.")
    return snapshot


def compare_csvs(reference, reproduced, filename):
    expected = list(csv.reader(io.StringIO(reference)))
    obtained = list(csv.reader(io.StringIO(reproduced)))
    require(expected and obtained and expected[0] == obtained[0] and len(expected) == len(obtained),
            f"Table shape or header differs in {filename}.")
    for row_number, (left, right) in enumerate(zip(expected[1:], obtained[1:]), start=2):
        require(len(left) == len(right), f"Table width differs in {filename}:{row_number}.")
        for a,b in zip(left,right):
            if a == b:
                continue
            try:
                consistent = isclose(float(a), float(b), rel_tol=1e-5, abs_tol=1e-6)
            except ValueError:
                consistent = False
            require(consistent, f"Table value differs in {filename}:{row_number}: {a!r} vs {b!r}.")


def verify_regeneration(snapshot, archive_path):
    with ZipFile(archive_path) as archive:
        members = archive.namelist()
        require(len(members) == 33 and archive.testzip() is None, "Invalid reproduction archive.")
        for path in sorted((snapshot / "tables").glob("T*.csv")):
            reproduced = archive.read(f"Project16_Results/{path.name}").decode()
            compare_csvs(path.read_text(encoding="utf-8"), reproduced, path.name)
        for directory, prefix, header in (
            ("figures","Project16_Results/","%PDF-"),
            ("artwork","Project16_Results/Journal_Artwork_EPS/","%!PS-Adobe-"),
        ):
            for path in (snapshot / directory).iterdir():
                require(archive.read(prefix + path.name).startswith(header.encode()),
                        f"Invalid regenerated artwork: {path.name}.")
    print("All 10 regenerated tables agree with the release within numerical tolerance.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", type=Path, help="Compare a regenerated results ZIP to the release.")
    args = parser.parse_args()
    snapshot = verify_snapshot()
    if args.compare:
        verify_regeneration(snapshot, args.compare)
    print(f"Verified {snapshot.name}: 10 displayed figures, 10 displayed tables, and 10 EPS alternatives.")


if __name__ == "__main__":
    main()
