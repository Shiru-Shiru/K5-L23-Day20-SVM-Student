#!/usr/bin/env python3
"""Shared CVAT for video 1.1 XML parser and geometry/agreement utilities (stdlib only)."""

from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ShapeObs:
    """Single shape observation on a frame."""

    frame: int
    shape_type: str  # 'box' | 'polygon' | 'polyline'
    label: str
    track_id: str
    outside: bool
    occluded: bool
    coords: tuple[float, ...] | list[tuple[float, float]]
    attrs: dict[str, str] = field(default_factory=dict)


@dataclass
class Track:
    """A labeled track across frames in CVAT video 1.1 XML."""

    track_id: str
    label: str
    observations: dict[int, ShapeObs] = field(default_factory=dict)


def _parse_points(points_str: str) -> list[tuple[float, float]]:
    pts: list[tuple[float, float]] = []
    for pair in points_str.strip().split(";"):
        pair = pair.strip()
        if not pair:
            continue
        x_s, y_s = pair.split(",")
        pts.append((float(x_s), float(y_s)))
    return pts


def parse_cvat_video_xml(xml_path: Path) -> list[Track]:
    """Parse CVAT for video 1.1 XML into a list of Track objects."""
    tree = ET.parse(xml_path)
    root = tree.getroot()
    tracks: list[Track] = []

    for tr_el in root.findall("track"):
        tid = tr_el.attrib.get("id", "")
        label = tr_el.attrib.get("label", "")
        track = Track(track_id=tid, label=label)

        for child in tr_el:
            tag = child.tag
            if tag not in ("box", "polygon", "polyline"):
                continue
            frame = int(child.attrib["frame"])
            outside = child.attrib.get("outside", "0") == "1"
            occluded = child.attrib.get("occluded", "0") == "1"
            attrs = {
                a.attrib["name"]: (a.text or "").strip()
                for a in child.findall("attribute")
                if "name" in a.attrib
            }
            if tag == "box":
                coords: tuple[float, ...] | list[tuple[float, float]] = (
                    float(child.attrib["xtl"]),
                    float(child.attrib["ytl"]),
                    float(child.attrib["xbr"]),
                    float(child.attrib["ybr"]),
                )
            else:
                coords = _parse_points(child.attrib.get("points", ""))

            track.observations[frame] = ShapeObs(
                frame=frame,
                shape_type=tag,
                label=label,
                track_id=tid,
                outside=outside,
                occluded=occluded,
                coords=coords,
                attrs=attrs,
            )
        tracks.append(track)
    return tracks


def active_obs_by_frame(tracks: list[Track]) -> dict[int, list[ShapeObs]]:
    """Group non-outside observations by frame index."""
    by_frame: dict[int, list[ShapeObs]] = {}
    for tr in tracks:
        for fr, obs in tr.observations.items():
            if not obs.outside:
                by_frame.setdefault(fr, []).append(obs)
    return by_frame


def box_iou(b1: tuple[float, ...], b2: tuple[float, ...]) -> float:
    """Compute IoU between two (xtl, ytl, xbr, ybr) boxes."""
    ix1 = max(b1[0], b2[0])
    iy1 = max(b1[1], b2[1])
    ix2 = min(b1[2], b2[2])
    iy2 = min(b1[3], b2[3])
    iw = max(0.0, ix2 - ix1)
    ih = max(0.0, iy2 - iy1)
    inter = iw * ih
    if inter <= 0.0:
        return 0.0
    a1 = max(0.0, b1[2] - b1[0]) * max(0.0, b1[3] - b1[1])
    a2 = max(0.0, b2[2] - b2[0]) * max(0.0, b2[3] - b2[1])
    union = a1 + a2 - inter
    return inter / union if union > 0.0 else 0.0


def _point_in_poly(x: float, y: float, poly: list[tuple[float, float]]) -> bool:
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / ((yj - yi) or 1e-12) + xi):
            inside = not inside
        j = i
    return inside


def polygon_iou(p1: list[tuple[float, float]], p2: list[tuple[float, float]], grid: int = 32) -> float:
    """Approximate IoU between two polygons using uniform grid sampling over their union bbox."""
    if len(p1) < 3 or len(p2) < 3:
        return 0.0
    xs = [p[0] for p in p1] + [p[0] for p in p2]
    ys = [p[1] for p in p1] + [p[1] for p in p2]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    if maxx <= minx or maxy <= miny:
        return 0.0

    inter = 0
    union = 0
    dx = (maxx - minx) / grid
    dy = (maxy - miny) / grid
    for r in range(grid):
        cy = miny + (r + 0.5) * dy
        for c in range(grid):
            cx = minx + (c + 0.5) * dx
            in1 = _point_in_poly(cx, cy, p1)
            in2 = _point_in_poly(cx, cy, p2)
            if in1 and in2:
                inter += 1
            if in1 or in2:
                union += 1
    return inter / union if union > 0 else 0.0


def shape_iou(s1: ShapeObs, s2: ShapeObs) -> float:
    """Compute IoU between two ShapeObs (box or polygon)."""
    if s1.shape_type == "box" and s2.shape_type == "box":
        return box_iou(s1.coords, s2.coords)  # type: ignore[arg-type]
    if s1.shape_type == "polygon" and s2.shape_type == "polygon":
        return polygon_iou(s1.coords, s2.coords)  # type: ignore[arg-type]
    return 0.0


def polyline_mean_distance(l1: list[tuple[float, float]], l2: list[tuple[float, float]]) -> float:
    """Symmetric mean nearest-vertex distance (px) between two polylines."""
    if not l1 or not l2:
        return float("inf")

    def _one_way(a: list[tuple[float, float]], b: list[tuple[float, float]]) -> float:
        total = 0.0
        for ax, ay in a:
            total += min(math.hypot(ax - bx, ay - by) for bx, by in b)
        return total / len(a)

    return 0.5 * (_one_way(l1, l2) + _one_way(l2, l1))


def hungarian_max_weight(weights: list[list[float]]) -> list[tuple[int, int]]:
    """Solve maximum-weight bipartite matching via O(n^3) Hungarian algorithm."""
    n_rows = len(weights)
    n_cols = len(weights[0]) if n_rows else 0
    if n_rows == 0 or n_cols == 0:
        return []

    n = max(n_rows, n_cols)
    max_w = max((w for row in weights for w in row), default=0.0)
    cost = [[max_w for _ in range(n)] for _ in range(n)]
    for i in range(n_rows):
        for j in range(n_cols):
            cost[i][j] = max_w - weights[i][j]

    u = [0.0] * (n + 1)
    v = [0.0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)

    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [float("inf")] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = float("inf")
            j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break

    pairs: list[tuple[int, int]] = []
    for j in range(1, n + 1):
        if p[j] != 0 and p[j] - 1 < n_rows and j - 1 < n_cols:
            pairs.append((p[j] - 1, j - 1))
    return pairs


def cohens_kappa(y1: list[str], y2: list[str]) -> float:
    """Compute Cohen's kappa for two aligned lists of categorical labels."""
    if not y1 or len(y1) != len(y2):
        return 0.0
    n = len(y1)
    po = sum(1 for a, b in zip(y1, y2) if a == b) / n
    labels = set(y1) | set(y2)
    pe = sum((y1.count(lbl) / n) * (y2.count(lbl) / n) for lbl in labels)
    if pe >= 1.0 - 1e-12:
        return 1.0 if po >= 1.0 - 1e-12 else 0.0
    return (po - pe) / (1.0 - pe)
