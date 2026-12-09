"""Verify the staged repository manifest (standard library only)."""
from pathlib import Path
import hashlib

ROOT = Path(__file__).resolve().parents[1]

def main():
    count = 0
    failures = []
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        path = (ROOT / relative).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            failures.append(relative + " (missing or invalid path)")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            failures.append(relative + " (hash mismatch)")
        count += 1
    if failures:
        raise SystemExit("Integrity check failed:\n" + "\n".join(failures))
    print(f"PASS: {count} staged files matched SHA-256 manifest.")

if __name__ == "__main__":
    main()
