#!/usr/bin/env python3
"""InvoiceSnap CLI: photo -> VisionPsy2 extraction -> checked ledger row."""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys

import backends
from validate import ledger_row, parse_model_answer, validate


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--image", required=True)
    ap.add_argument("--backend", choices=["mock", "transformers"], default="mock")
    ap.add_argument("--model", default="qvac/VisionPsy2-850M")
    args = ap.parse_args()

    if args.backend == "mock":
        raw = backends.mock_answer(args.image)
        print("[backend=mock — pipeline proof only, NOT a model result]")
    else:
        raw = backends.transformers_answer(args.image, args.model)
        print(f"[backend=transformers model={args.model}]")
    print("--- raw answer ---")
    print(raw)

    data = parse_model_answer(raw)
    problems = validate(data)
    print("--- extracted ---")
    print(json.dumps(data, indent=2, ensure_ascii=False))
    if problems:
        print("--- EXCEPTIONS (needs human correction) ---")
        for p in problems:
            print(f"  ! {p}")
        return 2
    row = ledger_row(data)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(row))
    writer.writeheader()
    writer.writerow(row)
    print("--- ledger row (checks passed, difference 0.00) ---")
    print(buf.getvalue().strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
