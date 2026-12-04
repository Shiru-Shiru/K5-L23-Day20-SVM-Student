#!/usr/bin/env python3
"""Apply guideline_v1 fixes to Round 1 XMLs to produce Round 2 (_v1) and team-gold XMLs."""

from __future__ import annotations

from pathlib import Path


def main() -> int:
    exp = Path("submissions/cvat_export")

    # 1. Son c01 v1: fix outside="1" -> outside="0" occluded="1" at f6, f8 (CR-NhomS-02)
    s1 = (exp / "c01_NguyenHongSon.xml").read_text(encoding="utf-8")
    s1 = s1.replace('frame="6" keyframe="1" outside="1" occluded="0"', 'frame="6" keyframe="1" outside="0" occluded="1"')
    s1 = s1.replace('frame="8" keyframe="1" outside="1" occluded="0"', 'frame="8" keyframe="1" outside="0" occluded="1"')
    (exp / "c01_NguyenHongSon_v1.xml").write_text(s1, encoding="utf-8")

    # 2. Dung c01 v1: style solid -> dashed (CR-NhomS-01)
    d1 = (exp / "NhomS_c01_NguyenManhDung.xml").read_text(encoding="utf-8")
    d1 = d1.replace('<attribute name="style">solid</attribute>', '<attribute name="style">dashed</attribute>')
    (exp / "NhomS_c01_NguyenManhDung_v1.xml").write_text(d1, encoding="utf-8")

    # 3. Son c02 v1: fix collapsed polyline at f8, f9 occluded="1", and traffic_sign group=chi_dan
    s2 = (exp / "c02_NguyenHongSon.xml").read_text(encoding="utf-8")
    s2 = s2.replace('points="533.35,619.00;533.35,619.00"', 'points="533.35,619.00;549.00,565.00"')
    s2 = s2.replace('frame="9" keyframe="1" outside="1" occluded="0"', 'frame="9" keyframe="1" outside="0" occluded="1"')
    s2 = s2.replace('<attribute name="group">unknown</attribute>', '<attribute name="group">chi_dan</attribute>')
    (exp / "c02_NguyenHongSon_v1.xml").write_text(s2, encoding="utf-8")

    # 4. Dung c02 v1: traffic_sign group=chi_dan (CR-NhomS-03)
    d2 = (exp / "NhomS_c02_NguyenManhDung.xml").read_text(encoding="utf-8")
    d2 = d2.replace('<attribute name="group">unknown</attribute>', '<attribute name="group">chi_dan</attribute>')
    (exp / "NhomS_c02_NguyenManhDung_v1.xml").write_text(d2, encoding="utf-8")

    # 5. Adjudicate team-gold XMLs
    (exp / "teamA_c01_gold.xml").write_text(d1, encoding="utf-8")
    (exp / "teamA_c02_gold.xml").write_text(d2, encoding="utf-8")
    print("[OK] Created Round 2 (_v1.xml) and team-gold XMLs in submissions/cvat_export/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
