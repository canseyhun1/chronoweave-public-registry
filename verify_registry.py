#!/usr/bin/env python3
"""Verify ChronoWeave registry record hashes and append-only hash chain."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "registry.json"
GENESIS = "CHRONOWEAVE-EXP002-GENESIS"

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def main() -> int:
    raw = REGISTRY.read_bytes()
    data = json.loads(raw.decode("utf-8"))
    records = data.get("records")
    if not isinstance(records, list):
        raise SystemExit("ERROR: records must be a list")
    if data.get("record_count") != len(records):
        raise SystemExit("ERROR: record_count does not match records length")
    ordered = sorted(records, key=lambda r: r.get("sequence", -1))
    previous = GENESIS
    issues = []
    for expected_sequence, record in enumerate(ordered, start=1):
        rid = record.get("record_id", f"sequence-{expected_sequence}")
        if record.get("sequence") != expected_sequence:
            issues.append(f"{rid}: expected sequence {expected_sequence}, got {record.get('sequence')}")
        if record.get("previous_record_hash") != previous:
            issues.append(f"{rid}: previous_record_hash mismatch")
        body = {k: v for k, v in record.items() if k != "record_hash"}
        # Must match the browser prototype's insertion-order JSON.stringify output.
        payload = json.dumps(body, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        calculated = sha256(payload)
        if record.get("record_hash") != calculated:
            issues.append(f"{rid}: record_hash mismatch (calculated {calculated})")
        previous = record.get("record_hash", "")
        print(f"{rid}: {'PASS' if not any(rid in x for x in issues) else 'FAIL'}")
    print(f"Registry file SHA-256: {sha256(raw)}")
    if issues:
        print("REGISTRY CHECK: FAIL")
        for item in issues:
            print(" - " + item)
        return 1
    print(f"REGISTRY CHECK: PASS ({len(ordered)} records)")
    print("Interpretation: hashes and chain are internally consistent; this does not prove historical truth or independent consensus.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
