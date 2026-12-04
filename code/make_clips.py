#!/usr/bin/env python3
"""Cut 4-second clips (5 fps = 20 JPG frames, 1280px wide) from sources.csv and build contact_sheet.jpg."""

from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from pathlib import Path


def run_ffmpeg(cmd: list[str]) -> None:
    """Execute an ffmpeg command and raise on failure."""
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {' '.join(cmd)}\n{res.stderr.strip()}")


def cut_clip(
    video_path: Path,
    start_time: str,
    out_dir: Path,
    team: str,
    clip_id: str,
) -> list[Path]:
    """Cut exactly 20 frames at 5 fps, 1280px width from video_path."""
    out_dir.mkdir(parents=True, exist_ok=True)
    pattern = str(out_dir / f"{team}_{clip_id}_%03d.jpg")
    cmd = [
        "ffmpeg",
        "-y",
        "-ss",
        start_time,
        "-i",
        str(video_path),
        "-vf",
        "fps=5,scale=1280:-2",
        "-frames:v",
        "20",
        "-q:v",
        "2",
        pattern,
    ]
    run_ffmpeg(cmd)
    frames = sorted(out_dir.glob(f"{team}_{clip_id}_*.jpg"))
    return frames


def build_contact_sheet(
    clip_dirs: list[Path],
    out_file: Path,
    cols: int = 5,
) -> None:
    """Build a contact sheet by sampling 1 representative frame (frame 010) per clip or tiling via ffmpeg."""
    sample_frames: list[Path] = []
    for cdir in clip_dirs:
        jpgs = sorted(cdir.glob("*.jpg"))
        if not jpgs:
            continue
        mid = jpgs[len(jpgs) // 2]
        sample_frames.append(mid)

    if not sample_frames:
        print("[WARN] No frames found to build contact sheet.", file=sys.stderr)
        return

    # Use ffmpeg concat demuxer or filter_complex to tile sampled frames
    rows = (len(sample_frames) + cols - 1) // cols
    inputs: list[str] = []
    for f in sample_frames:
        inputs.extend(["-i", str(f)])

    n = len(sample_frames)
    scale_filters = "".join(f"[{i}:v]scale=320:-1[v{i}];" for i in range(n))
    stack_inputs = "".join(f"[v{i}]" for i in range(n))
    filter_complex = f"{scale_filters}{stack_inputs}xstack=inputs={n}:layout="

    # Compute xstack layout
    layouts: list[str] = []
    for idx in range(n):
        r = idx // cols
        c = idx % cols
        x = "0" if c == 0 else "+".join(["w0"] * c)
        y = "0" if r == 0 else "+".join(["h0"] * r)
        layouts.append(f"{x}_{y}")
    filter_complex += "|".join(layouts) + "[out]"

    cmd = [
        "ffmpeg",
        "-y",
        *inputs,
        "-filter_complex",
        filter_complex,
        "-map",
        "[out]",
        "-frames:v",
        "1",
        str(out_file),
    ]
    run_ffmpeg(cmd)
    print(f"[OK] Contact sheet saved to {out_file} ({n} clips, {cols}x{rows} grid)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Cut 20-frame clips from sources.csv using ffmpeg.")
    parser.add_argument("--sources", default="submissions/sources.csv", help="Path to sources.csv")
    parser.add_argument("--raw-dir", default="raw", help="Directory containing raw videos")
    parser.add_argument("--out-dir", default="frames", help="Output directory for extracted frames")
    parser.add_argument("--team", default="teamA", help="Team prefix for frame filenames")
    parser.add_argument("--contact-sheet", default="contact_sheet.jpg", help="Output contact sheet path")
    parser.add_argument(
        "--contact-sheet-only",
        action="store_true",
        help="Skip cutting videos and only build contact_sheet.jpg from existing frames/* directories",
    )
    args = parser.parse_args()

    sources_path = Path(args.sources)
    raw_dir = Path(args.raw_dir)
    out_dir = Path(args.out_dir)

    if args.contact_sheet_only:
        clip_dirs = sorted(p for p in out_dir.iterdir() if p.is_dir()) if out_dir.exists() else []
        if not clip_dirs:
            print(f"[ERROR] No clip directories found under {out_dir}", file=sys.stderr)
            return 1
        build_contact_sheet(clip_dirs, Path(args.contact_sheet))
        return 0

    if not sources_path.exists():
        print(f"[ERROR] Missing {sources_path}", file=sys.stderr)
        return 1

    clip_dirs: list[Path] = []
    with sources_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            clip_id = (row.get("clip_id") or "").strip()
            video_file = (row.get("video_file") or "").strip()
            start_time = (row.get("start_time") or "").strip()
            if not clip_id or not video_file or not start_time:
                print(f"[SKIP] Incomplete row: {row}")
                continue
            video_path = raw_dir / video_file
            if not video_path.exists():
                print(f"[WARN] Video not found: {video_path}", file=sys.stderr)
                continue
            cdir = out_dir / clip_id
            frames = cut_clip(video_path, start_time, cdir, args.team, clip_id)
            print(f"[OK] {clip_id}: {len(frames)} frames -> {cdir}")
            if len(frames) != 20:
                print(f"[WARN] {clip_id} has {len(frames)} frames (expected 20)", file=sys.stderr)
            clip_dirs.append(cdir)

    if clip_dirs and args.contact_sheet:
        build_contact_sheet(clip_dirs, Path(args.contact_sheet))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
