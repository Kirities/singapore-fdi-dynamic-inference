"""Check the evidence package and optionally execute the numerical test suite."""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", ".venv", ".private", "__pycache__", ".pytest_cache"}

def public_files():
    return sorted(p for p in ROOT.rglob("*") if p.is_file() and not EXCLUDED.intersection(p.relative_to(ROOT).parts))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-tests", action="store_true")
    args = parser.parse_args()
    failures, checks = [], {}
    files = public_files()
    md = [p for p in files if p.suffix == ".md"]
    local_links = 0
    for p in md:
        text = p.read_text(encoding="utf-8")
        without_math = re.sub(r"\\\(.*?\\\)|\$\$.*?\$\$", "", text, flags=re.DOTALL)
        for target in re.findall(r"!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)", without_math):
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            local_links += 1
            destination = (p.parent / unquote(target.split("#")[0])).resolve()
            if not destination.is_relative_to(ROOT) or not destination.exists():
                failures.append(f"Broken or out-of-project link: {p.relative_to(ROOT)} -> {target}")
        if "See full table" in text or "见完整结果表" in text:
            failures.append(f"Unfilled summary cell: {p.relative_to(ROOT)}")
    checks["local_markdown_links"] = local_links
    english = {p.name for p in (ROOT / "docs/en").glob("*.md")}
    chinese = {p.name for p in (ROOT / "docs/zh-CN").glob("*.md")}
    if english != chinese or len(english) != 7:
        failures.append("English and Chinese document sets differ")
    checks["paired_detailed_documents"] = len(english)
    figures = list((ROOT / "results/figures").glob("*.png"))
    for p in figures:
        if not p.with_suffix(".svg").exists():
            failures.append(f"Missing SVG pair for {p.name}")
    if len(figures) != 9:
        failures.append("Expected nine delivered figures")
    checks["figure_pairs"] = len(figures)
    run = json.loads((ROOT / "results/metadata/run.json").read_text(encoding="utf-8"))
    for name, expected in run["input_sha256"].items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            failures.append(f"Input fingerprint differs: {name}")
    checks["input_fingerprints"] = len(run["input_sha256"])
    for filename, column, count in [("replication_audit.csv", "within_rounding_tolerance", 19 if run["education_executed"] else 10),
                                    ("ar_replication_audit.csv", "within_numerical_tolerance", 24)]:
        with (ROOT / "results/tables" / filename).open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        if len(rows) != count or not all(r[column] == "True" for r in rows):
            failures.append(f"Failed numerical audit: {filename}")
        checks[filename] = len(rows)
    with (ROOT / "results/tables/credit_predictions.csv").open(encoding="utf8") as f:
        predictions = list(csv.DictReader(f))
    keys = {(r["timing"], int(r["year"])) for r in predictions}
    expected_keys = {(t, y) for t in ("current", "lagged") for y in range(2001, 2021)}
    if keys != expected_keys or len(predictions) != len(expected_keys):
        failures.append("Incomplete credit evaluation panel")
    for row in predictions:
        a, b = (float(row["actual"]) - float(row[k]) for k in ("restricted", "extended"))
        if not (abs(a*a - b*b - float(row["squared_gain"])) < 1e-5 and
                abs(abs(a) - abs(b) - float(row["absolute_gain"])) < 1e-6):
            failures.append(f"Credit loss mismatch in {row['year']} ({row['timing']})")
    checks["credit_evaluations"] = len(predictions)
    for number in ["0.689946", "0.0772", "0.1698", "7.6898", "1.9699", "0.0790", "0.7361", "0.0194", "5.9833", "0.032586"]:
        for language in ["en", "zh-CN"]:
            combined = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "docs" / language).glob("*.md"))
            if number not in combined:
                failures.append(f"Key numeric result absent from {language}: {number}")
    checks["bilingual_key_numbers"] = 10
    # If Git is initialised, additionally check the actual proposed upload boundary.
    if (ROOT / ".git").exists():
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, text=True, capture_output=True, check=True).stdout.splitlines()
        for name in tracked:
            if EXCLUDED.intersection(Path(name).parts) or Path(name).suffix.lower() == ".pdf":
                failures.append(f"Protected input in tracked files: {name}")
        checks["tracked_files"] = len(tracked)
    test_record = {"executed": False}
    if args.run_tests:
        completed = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, text=True, capture_output=True)
        test_record = {"executed": True, "exit_code": completed.returncode,
                       "output": (completed.stdout + completed.stderr).strip()}
        if completed.returncode:
            failures.append("Numerical test suite failed")
    result = {"status": "passed" if not failures else "failed", "verification_time_utc": datetime.now(timezone.utc).isoformat(),
              "checks": checks, "tests": test_record, "failures": failures,
              "scope": "Automated local consistency and numerical checks; not upstream data validation or peer review"}
    (ROOT / "results/metadata/validation.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if failures:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
