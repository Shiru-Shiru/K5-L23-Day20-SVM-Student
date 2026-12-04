#!/usr/bin/env python3
"""Compute video IAA metrics (F1@IoU>=0.5, polyline distance, Cohen's kappa, ID switch, flicker)."""

from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from cvat_utils import (
    ShapeObs,
    active_obs_by_frame,
    cohens_kappa,
    hungarian_max_weight,
    parse_cvat_video_xml,
    polyline_mean_distance,
    shape_iou,
)


def count_flicker(xml_path: Path) -> int:
    """Count attribute A->B->A flickers within tracks in a single XML file."""
    tracks = parse_cvat_video_xml(xml_path)
    flickers = 0
    for tr in tracks:
        frames = sorted(fr for fr, obs in tr.observations.items() if not obs.outside)
        attr_keys = set().union(*(tr.observations[fr].attrs.keys() for fr in frames)) if frames else set()
        for k in attr_keys:
            seq = [tr.observations[fr].attrs.get(k, "") for fr in frames]
            for i in range(1, len(seq) - 1):
                if seq[i] != seq[i - 1] and seq[i + 1] == seq[i - 1]:
                    flickers += 1
    return flickers


def compare_pair(xml_a: Path, xml_b: Path, iou_thresh: float = 0.5, poly_thresh: float = 15.0) -> dict[str, object]:
    """Compare two annotator CVAT XML files across all frames."""
    tracks_a = parse_cvat_video_xml(xml_a)
    tracks_b = parse_cvat_video_xml(xml_b)
    by_fr_a = active_obs_by_frame(tracks_a)
    by_fr_b = active_obs_by_frame(tracks_b)
    all_frames = sorted(set(by_fr_a) | set(by_fr_b))

    tp_by_cls: dict[str, int] = defaultdict(int)
    n_a_by_cls: dict[str, int] = defaultdict(int)
    n_b_by_cls: dict[str, int] = defaultdict(int)
    poly_dists: list[float] = []
    attr_pairs: dict[str, tuple[list[str], list[str]]] = defaultdict(lambda: ([], []))

    prev_tid_map: dict[str, str] = {}
    id_switches = 0

    for fr in all_frames:
        obs_a = by_fr_a.get(fr, [])
        obs_b = by_fr_b.get(fr, [])
        for o in obs_a:
            n_a_by_cls[o.label] += 1
        for o in obs_b:
            n_b_by_cls[o.label] += 1

        classes = sorted({o.label for o in obs_a} | {o.label for o in obs_b})
        cur_tid_map: dict[str, str] = {}

        for cls in classes:
            la = [o for o in obs_a if o.label == cls]
            lb = [o for o in obs_b if o.label == cls]
            if not la or not lb:
                continue

            weights = [[0.0] * len(lb) for _ in range(len(la))]
            for i, oa in enumerate(la):
                for j, ob in enumerate(lb):
                    if oa.shape_type == "polyline" and ob.shape_type == "polyline":
                        d = polyline_mean_distance(oa.coords, ob.coords)  # type: ignore[arg-type]
                        weights[i][j] = max(0.0, 1.0 - d / (2.0 * poly_thresh)) if d <= poly_thresh else 0.0
                    else:
                        iou = shape_iou(oa, ob)
                        weights[i][j] = iou if iou >= iou_thresh else 0.0

            for i, j in hungarian_max_weight(weights):
                if weights[i][j] <= 0.0:
                    continue
                oa, ob = la[i], lb[j]
                tp_by_cls[cls] += 1
                if oa.shape_type == "polyline" and ob.shape_type == "polyline":
                    poly_dists.append(polyline_mean_distance(oa.coords, ob.coords))  # type: ignore[arg-type]
                for k in set(oa.attrs) & set(ob.attrs):
                    attr_pairs[k][0].append(oa.attrs[k])
                    attr_pairs[k][1].append(ob.attrs[k])
                cur_tid_map[oa.track_id] = ob.track_id

        for tid_a, tid_b in cur_tid_map.items():
            if tid_a in prev_tid_map and prev_tid_map[tid_a] != tid_b:
                id_switches += 1
        prev_tid_map.update(cur_tid_map)

    cls_f1: dict[str, float] = {}
    total_tp = sum(tp_by_cls.values())
    total_a = sum(n_a_by_cls.values())
    total_b = sum(n_b_by_cls.values())

    for cls in sorted(set(n_a_by_cls) | set(n_b_by_cls)):
        tp = tp_by_cls[cls]
        na = n_a_by_cls[cls]
        nb = n_b_by_cls[cls]
        p = tp / na if na else 0.0
        r = tp / nb if nb else 0.0
        cls_f1[cls] = (2 * p * r / (p + r)) if (p + r) > 0 else 0.0

    overall_p = total_tp / total_a if total_a else 0.0
    overall_r = total_tp / total_b if total_b else 0.0
    overall_f1 = (2 * overall_p * overall_r / (overall_p + overall_r)) if (overall_p + overall_r) > 0 else 0.0

    kappas = {k: cohens_kappa(y1, y2) for k, (y1, y2) in attr_pairs.items()}
    mean_poly = sum(poly_dists) / len(poly_dists) if poly_dists else 0.0

    return {
        "overall_f1": overall_f1,
        "cls_f1": cls_f1,
        "mean_poly_px": mean_poly,
        "kappas": kappas,
        "id_switches": id_switches,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute IAA metrics across CVAT video 1.1 XML files.")
    parser.add_argument("--xmls", nargs="+", required=True, help="List of annotator CVAT XML files (>= 2)")
    parser.add_argument("--iou", type=float, default=0.5, help="IoU threshold (default 0.5)")
    args = parser.parse_args()

    paths = [Path(p) for p in args.xmls]
    if len(paths) < 2:
        print("[ERROR] Need at least 2 XML files to compute IAA.")
        return 1

    print("=== IAA Video Report ===")
    for p in paths:
        print(f"Flicker ({p.name}): {count_flicker(p)}")

    for pa, pb in combinations(paths, 2):
        res = compare_pair(pa, pb, iou_thresh=args.iou)
        print(f"\nPair: {pa.name} vs {pb.name}")
        print(f"  Overall F1      : {res['overall_f1']:.3f}")
        print(f"  Polyline dev(px): {res['mean_poly_px']:.2f}")
        print(f"  ID switches     : {res['id_switches']}")
        print(f"  Class F1        : {', '.join(f'{k}={v:.3f}' for k, v in res['cls_f1'].items())}")
        kappas = res["kappas"]
        if kappas:
            print(f"  Cohen's kappa   : {', '.join(f'{k}={v:.3f}' for k, v in kappas.items())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
