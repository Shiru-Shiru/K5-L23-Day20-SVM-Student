#!/usr/bin/env python3
"""Compare annotator XML against team-gold XML and recommend Release / Hold / Rework."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from iaa_video import compare_pair


def evaluate_qc_sheet(
    qc_csv: Path,
    samples: int,
    pending_cases: int,
) -> tuple[str, list[str]]:
    """Apply Section 7 decision rules to qc2_sheet.csv."""
    reasons: list[str] = []
    if samples < 60:
        return "HOLD (CHECK MORE SAMPLES)", [f"Sample count {samples} < 60"]

    nang_non_qcd25 = 0
    qcd25_missing_source = 0
    chinh = 0
    nhe = 0

    if qc_csv.exists():
        with qc_csv.open("r", encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                code = (row.get("code") or "").strip().upper()
                sev = (row.get("severity") or "").strip().lower()
                if not code:
                    continue
                if sev in ("nang", "nặng", "critical", "major_critical"):
                    if code == "QCD-25":
                        qcd25_missing_source += 1
                    else:
                        nang_non_qcd25 += 1
                elif sev in ("chinh", "chính", "major"):
                    chinh += 1
                elif sev in ("nhe", "nhẹ", "minor"):
                    nhe += 1

    chinh_pct = (chinh / samples) * 100.0 if samples > 0 else 0.0
    reasons.append(
        f"Samples={samples}, nang={nang_non_qcd25}, QCD-25={qcd25_missing_source}, "
        f"chinh={chinh} ({chinh_pct:.2f}%), nhe={nhe}"
    )

    if nang_non_qcd25 >= 1:
        return "Rework", reasons + ["Co >= 1 loi nang"]
    if chinh_pct > 5.0:
        return "Rework", reasons + [f"Loi chinh {chinh_pct:.2f}% > 5%"]
    if qcd25_missing_source >= 1 or pending_cases > 0:
        return "Hold", reasons + ["Thieu thong tin nguon (QCD-25) hoac con ca cho coach duyet"]
    return "Release", reasons


def main() -> int:
    parser = argparse.ArgumentParser(description="Compare annotator XML vs team-gold and evaluate Release/Hold/Rework.")
    parser.add_argument("--gold", required=True, help="Team-gold CVAT video 1.1 XML")
    parser.add_argument("--ann", required=True, help="Annotator CVAT video 1.1 XML")
    parser.add_argument("--qc-csv", default="submissions/qc2_sheet.csv", help="Path to qc2_sheet.csv")
    parser.add_argument("--samples", type=int, default=60, help="Number of QC-checked labels (default 60)")
    parser.add_argument("--pending-cases", type=int, default=0, help="Unresolved edge cases waiting for coach")
    args = parser.parse_args()

    res = compare_pair(Path(args.gold), Path(args.ann))
    decision, reasons = evaluate_qc_sheet(Path(args.qc_csv), args.samples, args.pending_cases)

    print("=== Team-Gold Comparison & Decision ===")
    print(f"F1 vs team-gold  : {res['overall_f1']:.3f}")
    print(f"Polyline dev (px): {res['mean_poly_px']:.2f}")
    print(f"ID switches      : {res['id_switches']}")
    if res["kappas"]:
        print(f"Cohen's kappa    : {', '.join(f'{k}={v:.3f}' for k, v in res['kappas'].items())}")
    print(f"Recommended      : {decision}")
    for r in reasons:
        print(f"  - {r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
