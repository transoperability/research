"""Read-only verification of the archived external-stream consumption metadata."""
import json
from pathlib import Path

P = Path(__file__).resolve().parent


def main():
    consumed = json.loads((P / "CONSUMPTION_v03.json").read_text())
    deps = json.loads((P / "DEPENDENCIES.json").read_text())
    if consumed.get("status") != "PASS":
        raise ValueError("CONSUMPTION_v03.json status is not PASS")
    results = consumed.get("results", [])
    if len(results) != 4 or not all(r.get("returncode") == 0 for r in results):
        raise ValueError("Expected 4 passing stream consumption records")
    cert_inputs = {row["file"]: row for row in deps.get("certificate_inputs", {}).values()}
    for row in results:
        key = Path(row["file"]).name
        if key not in cert_inputs:
            raise ValueError(f"Missing dependency entry for {key}")
        if cert_inputs[key]["sha256"] != row["sha256"]:
            raise ValueError(f"SHA-256 mismatch for {key}")
    print(f"PASS: verified {len(results)} archived external stream consumption records (read-only)")


if __name__ == "__main__":
    main()
