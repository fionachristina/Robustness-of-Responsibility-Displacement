"""Run the release notebook headlessly and save its displayed outputs."""

import argparse
import base64
import csv
import hashlib
import io
import os
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def verify_data(directory):
    with (ROOT / "data/source_manifest.csv").open(newline="", encoding="utf-8") as manifest:
        for study in csv.DictReader(manifest):
            names = (study["Author filename"], f"study{study['Study']}.sav")
            candidates = [directory / name for name in names]
            source = next((path for path in candidates if path.is_file()), None)
            if source is None:
                raise ValueError(f"Study {study['Study']} is missing in {directory}.")
            if hashlib.sha256(source.read_bytes()).hexdigest() != study["SHA-256"]:
                raise ValueError(f"SHA-256 mismatch for {source.name}.")


def execute_notebook(source, target):
    import nbformat
    from IPython.core.interactiveshell import InteractiveShell
    from IPython.utils.capture import capture_output
    from matplotlib.figure import Figure

    notebook = nbformat.read(source, as_version=4)
    shell = InteractiveShell.instance()

    def figure_png(figure):
        buffer = io.BytesIO()
        figure.savefig(buffer, format="png", dpi=145, bbox_inches="tight")
        return base64.b64encode(buffer.getvalue()).decode("ascii")

    shell.display_formatter.formatters["image/png"].for_type(Figure, figure_png)
    for index, cell in enumerate(notebook.cells, start=1):
        if cell.cell_type != "code":
            continue
        print(f"Cell {index} | {cell.source.splitlines()[0]}", flush=True)
        with capture_output() as captured:
            result = shell.run_cell(cell.source, store_history=True, silent=False)
        if not result.success:
            error = result.error_before_exec or result.error_in_exec
            raise RuntimeError(f"Notebook cell {index} failed.\n{captured.stdout}\n{captured.stderr}") from error
        cell.execution_count = result.execution_count
        cell.outputs = [
            nbformat.v4.new_output("stream", name=name, text=value)
            for name, value in (("stdout", captured.stdout), ("stderr", captured.stderr))
            if value
        ]
        for output in captured.outputs:
            cell.outputs.append(
                nbformat.v4.new_output("display_data", data=output.data, metadata=output.metadata)
            )
    nbformat.validate(notebook)
    nbformat.write(notebook, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--data-dir", type=Path, help="Directory holding the two authorized SPSS files.")
    source.add_argument("--download", action="store_true", help="Download and verify the source files from OSF.")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "runs/v3.0.0")
    args = parser.parse_args()
    output_dir = args.output_dir.resolve()
    notebook = ROOT / "notebooks/Project16_Robustness_Kaggle.ipynb"
    if args.download:
        os.environ.pop("PROJECT16_DATA_DIR", None)
    else:
        directory = (args.data_dir or ROOT / "data/raw").resolve()
        try:
            verify_data(directory)
        except ValueError as error:
            parser.error(f"{error} Use --download to obtain source files directly from OSF.")
        os.environ["PROJECT16_DATA_DIR"] = str(directory)
    os.environ.setdefault("MPLBACKEND", "Agg")
    os.environ.pop("PROJECT16_MODEL_DRAWS", None)
    output_dir.mkdir(parents=True, exist_ok=True)

    # A clean working directory keeps run outputs independent of older results.
    with tempfile.TemporaryDirectory(prefix="project16-run-", dir=output_dir) as temporary:
        temporary = Path(temporary)
        initial_dir = Path.cwd()
        try:
            os.chdir(temporary)
            execute_notebook(notebook, temporary / "Executed_Project16.ipynb")
        finally:
            os.chdir(initial_dir)
        for name in ("Executed_Project16.ipynb", "Project16_Figures_and_Tables.zip"):
            (temporary / name).replace(output_dir / name)
    print(f"Notebook and results archive saved in {output_dir}")


if __name__ == "__main__":
    main()
