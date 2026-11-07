"""Retrieve the documented AER CollegeDistance mirror; keep source observations local."""
import hashlib
import json
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
URL = "https://vincentarelbundock.github.io/Rdatasets/csv/AER/CollegeDistance.csv"

def main():
    destination = ROOT / ".private" / "CollegeDistance.csv"
    destination.parent.mkdir(exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "singapore-fdi-dynamic-inference/1.0"})
    with urllib.request.urlopen(req, timeout=45) as response:
        payload = response.read()
    destination.write_bytes(payload)
    info = {"url": URL, "sha256": hashlib.sha256(payload).hexdigest(), "bytes": len(payload),
            "primary_documentation": "https://cran.r-project.org/web/packages/AER/AER.pdf"}
    (destination.parent / "education_download.json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(info, indent=2))

if __name__ == "__main__":
    main()
