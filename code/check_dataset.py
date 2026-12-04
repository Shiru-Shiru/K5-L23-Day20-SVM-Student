#!/usr/bin/env python3
"""Validate dataset compliance (QCD-25: sources & license, QCD-27: 10x20 frames, 1280px, no duplicates)."""

from __future__ import annotations

import argparse
import csv
import hashlib
import struct
import sys
from pathlib import Path

REQUIRED_COLUMNS = [
    "clip_id",
    "video_file",
    "source_type",
    "url_or_owner",
    "licence_or_consent",
    "recorded_date",
    "location",
    "start_time",
    "scene",
    "conditions",
    "overlap",
    "note",
]
VALID_SOURCE_TYPES = {"tu_quay", "dashcam_nguoi_than", "creative_commons"}


def jpeg_dimensions(path: Path) -> tuple[int, int] | None:
    """Read (width, height) from a JPEG file header without external libraries."""
    with path.open("rb") as f:
        if f.read(2) != b"\xff\xd8":
            return None
        while True:
            byte = f.read(1)
            if not byte:
                return None
            if byte != b"\xff":
                continue
            marker = f.read(1)
            while marker == b"\xff":
                marker = f.read(1)
            if not marker:
                return None
            m = marker[0]
            if m in (0xC0, 0xC1, 0xC2, 0xC3):
                f.read(3)  # length (2) + precision (1)
                h, w = struct.unpack(">HH", f.read(4))
                return w, h
            if m in (0xD8, 0xD9, 0x01) or (0xD0 <= m <= 0xD7):
                continue
            seg_len_bytes = f.read(2)
            if len(seg_len_bytes) < 2:
                return None
            seg_len = struct.unpack(">H", seg_len_bytes)[0]
            f.seek(seg_len - 2, 1)


def file_sha256(path: Path) -> str:
    """Compute SHA-256 hex digest of a file."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_sources(sources_path: Path) -> tuple[list[dict[str, str]], list[str]]:
    """Validate sources.csv structure and QCD-25 fields."""
    errors: list[str] = []
    rows: list[dict[str, str]] = []
    if not sources_path.exists():
        return rows, [f"Missing {sources_path}"]

    with sources_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        missing_cols = [c for c in REQUIRED_COLUMNS if c not in fieldnames]
        if missing_cols:
            errors.append(f"sources.csv missing columns: {missing_cols}")

        for idx, row in enumerate(reader, start=2):
            rows.append(row)
            cid = (row.get("clip_id") or "").strip()
            stype = (row.get("source_type") or "").strip()
            owner = (row.get("url_or_owner") or "").strip()
            lic = (row.get("licence_or_consent") or "").strip()
            if stype not in VALID_SOURCE_TYPES:
                errors.append(f"[QCD-25] Row {idx} ({cid}): invalid source_type '{stype}'")
            if not owner:
                errors.append(f"[QCD-25] Row {idx} ({cid}): missing url_or_owner")
            if not lic:
                errors.append(f"[QCD-25] Row {idx} ({cid}): missing licence_or_consent")

    if len(rows) < 10:
        errors.append(f"[QCD-27] Expected 10 clips in sources.csv, found {len(rows)}")

    overlaps = [r.get("clip_id") for r in rows if (r.get("overlap") or "").strip().lower() == "yes"]
    if len(overlaps) != 2:
        errors.append(f"Expected exactly 2 overlap clips, found {len(overlaps)}: {overlaps}")

    return rows, errors


def check_frames(rows: list[dict[str, str]], frames_dir: Path, expected_width: int = 1280) -> list[str]:
    """Validate QCD-27: 20 frames/clip, 1280px width, ordered naming, no duplicate frames."""
    errors: list[str] = []
    for row in rows:
        cid = (row.get("clip_id") or "").strip()
        if not cid:
            continue
        cdir = frames_dir / cid
        if not cdir.is_dir():
            errors.append(f"[QCD-27] Missing frame directory: {cdir}")
            continue
        jpgs = sorted(cdir.glob("*.jpg"))
        if len(jpgs) != 20:
            errors.append(f"[QCD-27] {cid}: expected 20 frames, found {len(jpgs)}")

        seen_hashes: dict[str, str] = {}
        for i, jpg in enumerate(jpgs, start=1):
            expected_suffix = f"_{i:03d}.jpg"
            if not jpg.name.endswith(expected_suffix):
                errors.append(f"[QCD-27] {cid}: frame '{jpg.name}' does not end with '{expected_suffix}'")
            dims = jpeg_dimensions(jpg)
            if dims is None:
                errors.append(f"[QCD-27] {cid}: cannot parse JPEG dimensions for '{jpg.name}'")
            elif dims[0] != expected_width:
                errors.append(f"[QCD-27] {cid}: '{jpg.name}' width is {dims[0]}px (expected {expected_width}px)")
            digest = file_sha256(jpg)
            if digest in seen_hashes:
                errors.append(f"[QCD-27] {cid}: duplicate frame '{jpg.name}' identical to '{seen_hashes[digest]}'")
            else:
                seen_hashes[digest] = jpg.name
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Check dataset compliance (QCD-25, QCD-27).")
    parser.add_argument("--sources", default="submissions/sources.csv", help="Path to sources.csv")
    parser.add_argument("--frames-dir", default="frames", help="Path to frames/ directory")
    args = parser.parse_args()

    rows, src_errors = check_sources(Path(args.sources))
    frm_errors = check_frames(rows, Path(args.frames_dir))
    all_errors = src_errors + frm_errors

    if all_errors:
        print(f"[FAIL] Found {len(all_errors)} issue(s):")
        for e in all_errors:
            print(f"  - {e}")
        return 1

    print(f"[PASS] Dataset OK: {len(rows)} clips verified (QCD-25 & QCD-27).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
