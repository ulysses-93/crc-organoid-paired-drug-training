"""Reproduce the primary comparisons and extensions from the distributed files."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import pandas as pd


ROOT = Path(__file__).resolve().parent
PRIMARY = ROOT / "Oslo_STRATEGIC_primary.zip"
MANNHEIM = ROOT / "Additional_file_2_Mannheim.zip"
PAIRED = ROOT / "Additional_file_3_Paired_models.zip"
SENSITIVITY = ROOT / "Additional_file_5_Lapatinib_analysis.zip"
PREFIX = "CRC_organoid_source_data_and_code"


def run(script, *args):
    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    subprocess.run([sys.executable, str(script), *map(str, args)], check=True, env=env)


def unpack(archive, folder):
    with ZipFile(archive) as z:
        z.extractall(folder)


def compare(archive, member, output):
    with ZipFile(archive) as z, z.open(member) as stream:
        expected = pd.read_csv(stream)
    actual = pd.read_csv(output)
    pd.testing.assert_frame_equal(actual, expected, check_dtype=False, check_exact=False,
                                  atol=1e-12, rtol=1e-12)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New or empty directory for results")
    parser.add_argument("--full-v6", type=Path,
                        help="Optional original inner CRC_organoid_source_data_and_code_v6.zip for an end-to-end five-series analysis")
    args = parser.parse_args()
    out = args.output.resolve()
    if out.exists() and any(out.iterdir()):
        parser.error("Please specify an empty output directory.")
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="paired_training_") as tmp:
        work = Path(tmp)
        unpack(PRIMARY, work)
        primary = work / PREFIX
        run(primary / "code/transfer.py")
        run(primary / "code/observed_covariation.py")
        dst = out / "Oslo_STRATEGIC"
        dst.mkdir()
        for name in ["primary", "matrix", "all_metrics", "predictions", "observed_covariation"]:
            result = primary / "results" / (name + ".csv")
            compare(PRIMARY, f"{PREFIX}/results/{name}.csv", result)
            (dst / result.name).write_bytes(result.read_bytes())

        mannheim = work / "mannheim"
        unpack(MANNHEIM, mannheim)
        dst = out / "Mannheim"
        run(mannheim / "analysis/test_mannheim.py", PRIMARY, "--out", dst)
        for path in dst.glob("*.csv"):
            compare(MANNHEIM, f"analysis/{path.name}", path)

        paired = work / "paired"
        unpack(PAIRED, paired)
        run(paired / "verify_paired.py")
        dst = out / "additional_series"
        dst.mkdir()
        for name in ["paired_metrics.csv", "paired_predictions.csv"]:
            (dst / name).write_bytes((paired / name).read_bytes())
        if args.full_v6:
            source_result = dst / "original_endpoint_scale"
            run(paired / "paired_supplement.py", args.full_v6.resolve(), "--out", source_result)
            compare(PAIRED, "paired_metrics.csv", source_result / "paired_metrics.csv")
            absolute = pd.read_csv(source_result / "paired_predictions.csv")
            absolute["sensitivity_rank"] = absolute.groupby(["cohort", "drug"])["sensitivity"].transform(
                lambda col: col.round(12).rank(method="average"))
            expected = pd.read_csv(paired / "paired_predictions.csv")
            pd.testing.assert_frame_equal(absolute[expected.columns], expected, check_dtype=False,
                                          check_exact=False, atol=1e-12, rtol=1e-12)

        sensitivity = work / "sensitivity"
        unpack(SENSITIVITY, sensitivity)
        for section, script in [("influence", "leave_one_donor_out.py"),
                                ("controls", "compare_controls.py"),
                                ("training", "training_jackknife.py")]:
            dst = out / section
            run(sensitivity / section / script, PRIMARY, MANNHEIM, dst)
            for path in dst.glob("*.csv"):
                compare(SENSITIVITY, f"{section}/{path.name}", path)
    print(f"Primary comparisons and extensions verified. Results are in {out}.")


if __name__ == "__main__":
    main()
