#!/usr/bin/env python3
"""Run lightweight YOLO + SegFormer pre-label on a 20-frame clip and export CVAT for video 1.1 XML."""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

# COCO class IDs relevant to Road v2.0:
# 9: traffic light -> traffic_light
# 11: stop sign -> traffic_sign
COCO_TO_ROAD = {
    9: ("traffic_light", {"color": "unknown"}),
    11: ("traffic_sign", {"group": "unknown"}),
}


def _points_str(pts: list[tuple[float, float]]) -> str:
    return ";".join(f"{x:.2f},{y:.2f}" for x, y in pts)


def export_cvat_video_xml(
    tracks_data: dict[str, dict],
    num_frames: int,
    out_xml: Path,
) -> None:
    """Write tracked boxes, polygons, and polylines in CVAT for video 1.1 XML format."""
    root = ET.Element("annotations")
    ET.SubElement(root, "version").text = "1.1"
    meta = ET.SubElement(root, "meta")
    task = ET.SubElement(meta, "task")
    ET.SubElement(task, "size").text = str(num_frames)

    for tid in sorted(tracks_data, key=lambda x: int(x) if x.isdigit() else x):
        info = tracks_data[tid]
        shape_type = info["shape_type"]
        tr_el = ET.SubElement(root, "track", id=str(tid), label=info["label"], source="auto")

        for fr in sorted(info["frames"]):
            geom = info["frames"][fr]
            if shape_type == "box":
                x1, y1, x2, y2 = geom
                el = ET.SubElement(
                    tr_el,
                    "box",
                    frame=str(fr),
                    outside="0",
                    occluded="0",
                    keyframe="1",
                    xtl=f"{x1:.2f}",
                    ytl=f"{y1:.2f}",
                    xbr=f"{x2:.2f}",
                    ybr=f"{y2:.2f}",
                )
            else:
                el = ET.SubElement(
                    tr_el,
                    shape_type,
                    frame=str(fr),
                    outside="0",
                    occluded="0",
                    keyframe="1",
                    points=_points_str(geom),
                )
            for attr_name, attr_val in info["attrs"].items():
                attr_el = ET.SubElement(el, "attribute", name=attr_name)
                attr_el.text = attr_val

    out_xml.parent.mkdir(parents=True, exist_ok=True)
    tree = ET.ElementTree(root)
    if hasattr(ET, "indent"):
        ET.indent(tree, space="  ")
    tree.write(out_xml, encoding="utf-8", xml_declaration=True)


def extract_road_shapes(
    seg_mask,
    min_poly_area: float = 2500.0,
) -> tuple[list[tuple[float, float]] | None, list[list[tuple[float, float]]]]:
    """Extract largest drivable polygon (Cityscapes class 0) and curb polylines (road-sidewalk border)."""
    import cv2
    import numpy as np

    # Class 0 = road -> drivable polygon
    road_mask = (seg_mask == 0).astype(np.uint8) * 255
    kernel = np.ones((5, 5), np.uint8)
    road_mask = cv2.morphologyEx(road_mask, cv2.MORPH_CLOSE, kernel)

    contours, _ = cv2.findContours(road_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    drivable_pts: list[tuple[float, float]] | None = None
    if contours:
        largest = max(contours, key=cv2.contourArea)
        if cv2.contourArea(largest) >= min_poly_area:
            approx = cv2.approxPolyDP(largest, epsilon=5.0, closed=True)
            if len(approx) >= 3:
                drivable_pts = [(float(p[0][0]), float(p[0][1])) for p in approx]

    # Class 1 = sidewalk -> road_curb where dilated road meets dilated sidewalk
    sidewalk_mask = (seg_mask == 1).astype(np.uint8) * 255
    curb_band = cv2.bitwise_and(cv2.dilate(road_mask, kernel), cv2.dilate(sidewalk_mask, kernel))
    curb_contours, _ = cv2.findContours(curb_band, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    curbs: list[list[tuple[float, float]]] = []
    for cnt in sorted(curb_contours, key=lambda c: cv2.arcLength(c, False), reverse=True)[:2]:
        if cv2.arcLength(cnt, False) < 80.0:
            continue
        approx = cv2.approxPolyDP(cnt, epsilon=6.0, closed=False)
        if len(approx) >= 2:
            curbs.append([(float(p[0][0]), float(p[0][1])) for p in approx])

    return drivable_pts, curbs


def main() -> int:
    parser = argparse.ArgumentParser(description="Run YOLO + SegFormer pre-label and export CVAT video 1.1 XML.")
    parser.add_argument("--frames-dir", required=True, help="Directory with 20 JPG frames (e.g. frames/c01)")
    parser.add_argument("--out", required=True, help="Output CVAT XML path (e.g. cvat_export/prelabel_c01.xml)")
    parser.add_argument("--model", default="yolo11n.pt", help="YOLO model weights (default: yolo11n.pt)")
    parser.add_argument(
        "--seg-model",
        default="nvidia/segformer-b0-finetuned-cityscapes-512-1024",
        help="HuggingFace road segmentation model",
    )
    parser.add_argument("--no-seg", action="store_true", help="Disable SegFormer road/curb segmentation")
    parser.add_argument("--conf", type=float, default=0.25, help="YOLO confidence threshold (default: 0.25)")
    args = parser.parse_args()

    try:
        from ultralytics import YOLO
    except ImportError:
        print("[ERROR] 'ultralytics' is not installed. Run: pip install ultralytics", file=sys.stderr)
        return 1

    frames_dir = Path(args.frames_dir)
    jpgs = sorted(frames_dir.glob("*.jpg"))
    if not jpgs:
        print(f"[ERROR] No .jpg frames found in {frames_dir}", file=sys.stderr)
        return 1

    yolo_model = YOLO(args.model)

    seg_processor = None
    seg_model = None
    if not args.no_seg:
        try:
            import torch
            from PIL import Image
            from transformers import SegformerForSemanticSegmentation, SegformerImageProcessor

            seg_processor = SegformerImageProcessor.from_pretrained(args.seg_model)
            seg_model = SegformerForSemanticSegmentation.from_pretrained(args.seg_model)
            seg_model.eval()
        except Exception as e:
            print(f"[WARN] Could not load SegFormer ({e}); continuing with YOLO only.", file=sys.stderr)

    tracks_data: dict[str, dict] = {}
    next_fallback_id = 10000

    for fr_idx, jpg in enumerate(jpgs):
        # 1. YOLO tracking for traffic_light & traffic_sign
        results = yolo_model.track(
            source=str(jpg),
            persist=True,
            conf=args.conf,
            classes=list(COCO_TO_ROAD.keys()),
            verbose=False,
        )
        if results and results[0].boxes is not None and len(results[0].boxes) > 0:
            boxes = results[0].boxes
            for i in range(len(boxes)):
                cls_id = int(boxes.cls[i].item())
                if cls_id not in COCO_TO_ROAD:
                    continue
                label, attrs = COCO_TO_ROAD[cls_id]
                xyxy = tuple(boxes.xyxy[i].tolist())
                if boxes.id is not None:
                    tid = str(int(boxes.id[i].item()))
                else:
                    tid = str(next_fallback_id)
                    next_fallback_id += 1
                if tid not in tracks_data:
                    tracks_data[tid] = {"label": label, "shape_type": "box", "attrs": dict(attrs), "frames": {}}
                tracks_data[tid]["frames"][fr_idx] = xyxy

        # 2. SegFormer for drivable (polygon) & road_curb (polyline)
        if seg_processor is not None and seg_model is not None:
            import torch
            from PIL import Image

            img = Image.open(jpg).convert("RGB")
            w, h = img.size
            inputs = seg_processor(images=img, return_tensors="pt")
            with torch.no_grad():
                logits = seg_model(**inputs).logits
            up = torch.nn.functional.interpolate(logits, size=(h, w), mode="bilinear", align_corners=False)
            seg_mask = up.argmax(dim=1)[0].cpu().numpy()

            drivable_pts, curbs = extract_road_shapes(seg_mask)
            if drivable_pts is not None:
                if "90001" not in tracks_data:
                    tracks_data["90001"] = {"label": "drivable", "shape_type": "polygon", "attrs": {}, "frames": {}}
                tracks_data["90001"]["frames"][fr_idx] = drivable_pts

            for idx_c, c_pts in enumerate(curbs):
                cid = str(90010 + idx_c)
                if cid not in tracks_data:
                    tracks_data[cid] = {"label": "road_curb", "shape_type": "polyline", "attrs": {}, "frames": {}}
                tracks_data[cid]["frames"][fr_idx] = c_pts

    out_path = Path(args.out)
    export_cvat_video_xml(tracks_data, len(jpgs), out_path)
    print(f"[OK] Exported {len(tracks_data)} track(s) across {len(jpgs)} frames -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
