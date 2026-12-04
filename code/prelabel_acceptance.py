#!/usr/bin/env python3
"""Compare pre-label CVAT XML against edited CVAT XML and count accept/edit/delete/missed tracks."""

from __future__ import annotations

import argparse
from pathlib import Path

from cvat_utils import Track, hungarian_max_weight, parse_cvat_video_xml, polyline_mean_distance, shape_iou


def track_similarity(t1: Track, t2: Track, iou_thresh: float = 0.5, poly_thresh: float = 15.0) -> tuple[float, bool]:
    """Return (mean_overlap_score, is_identical) between two tracks."""
    if t1.label != t2.label:
        return 0.0, False
    f1 = {fr: obs for fr, obs in t1.observations.items() if not obs.outside}
    f2 = {fr: obs for fr, obs in t2.observations.items() if not obs.outside}
    common = sorted(set(f1) & set(f2))
    if not common:
        return 0.0, False

    scores: list[float] = []
    identical = set(f1) == set(f2)
    for fr in common:
        o1, o2 = f1[fr], f2[fr]
        if o1.attrs != o2.attrs or o1.occluded != o2.occluded:
            identical = False
        if o1.shape_type == "polyline" and o2.shape_type == "polyline":
            dist = polyline_mean_distance(o1.coords, o2.coords)  # type: ignore[arg-type]
            if dist > 2.0:
                identical = False
            scores.append(max(0.0, 1.0 - dist / (2.0 * poly_thresh)) if dist <= poly_thresh else 0.0)
        else:
            iou = shape_iou(o1, o2)
            if iou < 0.98:
                identical = False
            scores.append(iou if iou >= iou_thresh else 0.0)

    mean_score = sum(scores) / max(len(f1), len(f2))
    return mean_score, identical


def main() -> int:
    parser = argparse.ArgumentParser(description="Measure pre-label accept/edit/delete/missed by track.")
    parser.add_argument("--prelabel", required=True, help="Pre-label CVAT video 1.1 XML")
    parser.add_argument("--edited", required=True, help="Human-edited CVAT video 1.1 XML")
    parser.add_argument("--limit", type=int, default=0, help="Optional limit on prelabel tracks to inspect (e.g. 10)")
    args = parser.parse_args()

    pre_tracks = parse_cvat_video_xml(Path(args.prelabel))
    if args.limit > 0:
        pre_tracks = pre_tracks[: args.limit]
    ed_tracks = parse_cvat_video_xml(Path(args.edited))

    weights = [[0.0] * len(ed_tracks) for _ in range(len(pre_tracks))]
    exact_flags = [[False] * len(ed_tracks) for _ in range(len(pre_tracks))]
    for i, pt in enumerate(pre_tracks):
        for j, et in enumerate(ed_tracks):
            s, ident = track_similarity(pt, et)
            weights[i][j] = s
            exact_flags[i][j] = ident

    matches = hungarian_max_weight(weights)
    matched_pre: set[int] = set()
    matched_ed: set[int] = set()
    accept = 0
    edit = 0

    for i, j in matches:
        if weights[i][j] > 0.1:
            matched_pre.add(i)
            matched_ed.add(j)
            if exact_flags[i][j]:
                accept += 1
            else:
                edit += 1

    deleted = len(pre_tracks) - len(matched_pre)
    missed = len(ed_tracks) - len(matched_ed)

    print("=== Pre-label Acceptance Report ===")
    print(f"Pre-label tracks : {len(pre_tracks)}")
    print(f"Edited tracks    : {len(ed_tracks)}")
    print(f"  Accept (giu)   : {accept}")
    print(f"  Edit (sua)     : {edit}")
    print(f"  Delete (xoa)   : {deleted}")
    print(f"  Missed (bo sot): {missed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
