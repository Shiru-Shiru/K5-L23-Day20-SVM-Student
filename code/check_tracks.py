#!/usr/bin/env python3
"""Check video track quality rules QCV-21..24 on a CVAT for video 1.1 XML file."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from cvat_utils import ShapeObs, parse_cvat_video_xml, polyline_mean_distance, shape_iou


def centroid(obs: ShapeObs) -> tuple[float, float]:
    if obs.shape_type == "box":
        x1, y1, x2, y2 = obs.coords  # type: ignore[misc]
        return 0.5 * (x1 + x2), 0.5 * (y1 + y2)
    pts = obs.coords  # type: ignore[assignment]
    return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)


def main() -> int:
    parser = argparse.ArgumentParser(description="Auto-check QCV-21..24 on a CVAT video 1.1 XML.")
    parser.add_argument("--xml", required=True, help="Path to CVAT video 1.1 XML")
    parser.add_argument("--jump-px", type=float, default=10.0, help="Max allowed frame-to-frame jump (px)")
    args = parser.parse_args()

    tracks = parse_cvat_video_xml(Path(args.xml))
    qcv21_gaps: list[str] = []
    qcv22_flicker: list[str] = []
    qcv23_jumps: list[str] = []
    qcv24_short: list[str] = []

    for tr in tracks:
        frames = sorted(fr for fr, obs in tr.observations.items() if not obs.outside)
        if not frames:
            continue
        if len(frames) == 1:
            qcv24_short.append(f"Track {tr.track_id} ({tr.label}) only appears on 1 frame (f{frames[0]})")

        # Check gaps in frame sequence (possible ID switch / missing occluded)
        for a, b in zip(frames, frames[1:]):
            if b - a > 1:
                qcv21_gaps.append(f"Track {tr.track_id} ({tr.label}) gap f{a}->f{b}")

        # QCV-22: attribute flicker (A -> B -> A)
        attr_keys = set().union(*(tr.observations[fr].attrs.keys() for fr in frames))
        for k in sorted(attr_keys):
            seq = [tr.observations[fr].attrs.get(k, "") for fr in frames]
            for i in range(1, len(seq) - 1):
                if seq[i] != seq[i - 1] and seq[i + 1] == seq[i - 1]:
                    qcv22_flicker.append(
                        f"Track {tr.track_id} ({tr.label}) attr '{k}' flickered at f{frames[i]}: {seq[i-1]}->{seq[i]}->{seq[i+1]}"
                    )

        # QCV-23: geometry jump > jump_px between consecutive frames
        for a, b in zip(frames, frames[1:]):
            if b - a != 1:
                continue
            o1, o2 = tr.observations[a], tr.observations[b]
            if o1.shape_type == "polyline" and o2.shape_type == "polyline":
                d = polyline_mean_distance(o1.coords, o2.coords)  # type: ignore[arg-type]
            else:
                c1, c2 = centroid(o1), centroid(o2)
                d = math.hypot(c1[0] - c2[0], c1[1] - c2[1])
                if o1.shape_type in ("box", "polygon") and shape_iou(o1, o2) > 0.85:
                    continue
            if d > args.jump_px:
                qcv23_jumps.append(f"Track {tr.track_id} ({tr.label}) jumped {d:.1f}px at f{a}->f{b}")

    print(f"=== Track QC Report ({args.xml}) ===")
    print(f"Total tracks: {len(tracks)}")
    for title, items in [
        ("QCV-21 (Track gaps / potential ID switch)", qcv21_gaps),
        ("QCV-22 (Attribute flicker)", qcv22_flicker),
        (f"QCV-23 (Geometry jump > {args.jump_px}px)", qcv23_jumps),
        ("QCV-24 (Single-frame tracks)", qcv24_short),
    ]:
        print(f"\n[{title}]: {len(items)}")
        for msg in items[:15]:
            print(f"  - {msg}")
        if len(items) > 15:
            print(f"  ... ({len(items) - 15} more)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
