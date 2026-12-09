"""Fetch the pinned HMEQ ARFF; do not overwrite a mismatching local file."""
from pathlib import Path
import hashlib
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "data" / "HMEQ_original.arff"
URL = "https://openml.org/data/v1/download/22102162/HMEQ_Data.arff"
EXPECTED = "760f6a54019189ed83e8909b4ccf008736b700ff2925589d8475eca4c6965e58"

def main():
    if DEST.exists():
        if hashlib.sha256(DEST.read_bytes()).hexdigest() != EXPECTED:
            raise SystemExit("Existing ARFF has a different hash; move it aside and investigate.")
        print(f"PASS: existing verified file: {DEST}")
        return
    with urllib.request.urlopen(URL, timeout=90) as response:
        raw = response.read(10_000_001)
    if len(raw) > 10_000_000 or hashlib.sha256(raw).hexdigest() != EXPECTED:
        raise SystemExit("Downloaded bytes do not match the pinned ARFF. Nothing saved.")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    temp = DEST.with_suffix(".arff.tmp")
    temp.write_bytes(raw)
    temp.replace(DEST)
    print(f"PASS: verified and saved {DEST}")

if __name__ == "__main__":
    main()
