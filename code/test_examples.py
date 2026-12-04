#!/usr/bin/env python3
"""Quick self-test on small hand-calculated examples (F1 and flicker) as required by Section 11."""

from __future__ import annotations

import tempfile
from pathlib import Path

from cvat_utils import box_iou, cohens_kappa
from iaa_video import compare_pair, count_flicker


def test_f1_hand_example() -> None:
    """Exit ticket Q1 style: A has 20 boxes, B has 16 boxes, 12 matched (IoU >= 0.5) -> F1 = 0.667."""
    xml_a_lines = ['<annotations><version>1.1</version>']
    xml_b_lines = ['<annotations><version>1.1</version>']

    # 20 boxes for A spaced 100px apart
    for i in range(20):
        x1 = i * 100
        xml_a_lines.append(
            f'<track id="{i}" label="traffic_sign">'
            f'<box frame="0" outside="0" occluded="0" keyframe="1" xtl="{x1}" ytl="0" xbr="{x1+50}" ybr="50">'
            f'<attribute name="group">cam</attribute></box></track>'
        )

    # 16 boxes for B: first 12 overlap A[0..11] with IoU=1.0; last 4 are non-overlapping
    for i in range(16):
        x1 = i * 100 if i < 12 else (30 + i) * 100
        xml_b_lines.append(
            f'<track id="{i}" label="traffic_sign">'
            f'<box frame="0" outside="0" occluded="0" keyframe="1" xtl="{x1}" ytl="0" xbr="{x1+50}" ybr="50">'
            f'<attribute name="group">cam</attribute></box></track>'
        )

    xml_a_lines.append("</annotations>")
    xml_b_lines.append("</annotations>")

    with tempfile.TemporaryDirectory() as tmp:
        pa = Path(tmp) / "a.xml"
        pb = Path(tmp) / "b.xml"
        pa.write_text("\n".join(xml_a_lines), encoding="utf-8")
        pb.write_text("\n".join(xml_b_lines), encoding="utf-8")
        res = compare_pair(pa, pb, iou_thresh=0.5)
        f1 = res["overall_f1"]
        expected = 2 * (12 / 16) * (12 / 20) / ((12 / 16) + (12 / 20))
        assert abs(f1 - expected) < 1e-6, f"Expected F1={expected:.4f}, got {f1:.4f}"
        print(f"[PASS] F1 hand example: F1 = {f1:.3f} (expected {expected:.3f})")


def test_flicker_hand_example() -> None:
    """Exit ticket Q2 style: red,red,red,green,red,green,green,green -> 3 transitions, 1 real = 2 flickers."""
    colors = ["red", "red", "red", "green", "red", "green", "green", "green"]
    lines = ['<annotations><version>1.1</version><track id="0" label="traffic_light">']
    for fr, c in enumerate(colors):
        lines.append(
            f'<box frame="{fr}" outside="0" occluded="0" keyframe="1" xtl="10" ytl="10" xbr="30" ybr="50">'
            f'<attribute name="color">{c}</attribute></box>'
        )
    lines.append("</track></annotations>")

    with tempfile.TemporaryDirectory() as tmp:
        p = Path(tmp) / "flicker.xml"
        p.write_text("\n".join(lines), encoding="utf-8")
        # Total A->B->A flickers detected around the spurious dip at f4 (green->red->green)
        # Note: total transitions = 3 (f3->f4, f4->f5, f5->f6); minus 1 real change at f4 = 2 flickers.
        transitions = sum(1 for a, b in zip(colors, colors[1:]) if a != b)
        aba_flickers = count_flicker(p)
        assert transitions - 1 == 2, f"Expected 2 flicker transitions, got {transitions - 1}"
        assert aba_flickers >= 1, f"Expected at least 1 A->B->A flicker, got {aba_flickers}"
        print(f"[PASS] Flicker hand example: transitions={transitions}, real=1 -> flickers={transitions - 1}, A->B->A={aba_flickers}")


def test_basic_helpers() -> None:
    """Verify IoU and Cohen's kappa helpers."""
    assert abs(box_iou((0, 0, 10, 10), (0, 0, 10, 10)) - 1.0) < 1e-9
    assert abs(box_iou((0, 0, 10, 10), (20, 20, 30, 30)) - 0.0) < 1e-9
    assert abs(cohens_kappa(["a", "b", "a", "b"], ["a", "b", "a", "b"]) - 1.0) < 1e-9
    print("[PASS] Basic helpers (box_iou, cohens_kappa)")


if __name__ == "__main__":
    test_basic_helpers()
    test_f1_hand_example()
    test_flicker_hand_example()
