#!/usr/bin/env python3
"""Allow each team member to independently cut their own 2 video clips (20 frames each, 1280px wide)."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

from make_clips import cut_clip


def cut_from_sources(
    sources_path: Path,
    clip_ids: set[str],
    raw_dir: Path,
    out_dir: Path,
    team: str,
) -> int:
    """Cut only the specified clip_ids from sources.csv."""
    if not sources_path.exists():
        print(f"[ERROR] Missing {sources_path}", file=sys.stderr)
        return 1

    processed = 0
    with sources_path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            cid = (row.get("clip_id") or "").strip()
            if cid not in clip_ids:
                continue
            video_file = (row.get("video_file") or "").strip()
            start_time = (row.get("start_time") or "").strip()
            if not video_file or not start_time:
                print(f"[SKIP] {cid}: missing video_file or start_time in {sources_path}", file=sys.stderr)
                continue
            video_path = raw_dir / video_file
            if not video_path.exists():
                print(f"[ERROR] {cid}: video not found at {video_path}", file=sys.stderr)
                continue
            cdir = out_dir / cid
            frames = cut_clip(video_path, start_time, cdir, team, cid)
            print(f"[OK] {cid}: {len(frames)} frames -> {cdir}")
            if len(frames) != 20:
                print(f"[WARN] {cid}: got {len(frames)} frames (expected 20)", file=sys.stderr)
            processed += 1

    if processed == 0:
        print(f"[WARN] No matching clips found for {sorted(clip_ids)}", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Cut your own 20-frame clips independently (by clip IDs from sources.csv or direct video path)."
    )
    parser.add_argument("--clips", nargs="+", help="Clip IDs to cut from sources.csv (e.g. --clips c03 c04)")
    parser.add_argument("--video", help="Direct path to a single raw video (e.g. raw/v03.mp4)")
    parser.add_argument("--clip", help="Clip ID when using --video (e.g. c03)")
    parser.add_argument("--start", help="Start timestamp hh:mm:ss when using --video (e.g. 00:01:23)")
    parser.add_argument("--sources", default="submissions/sources.csv", help="Path to sources.csv")
    parser.add_argument("--raw-dir", default="raw", help="Directory containing raw videos")
    parser.add_argument("--out-dir", default="frames", help="Output directory for frames")
    parser.add_argument("--team", default="teamA", help="Team prefix for frame filenames")
    args = parser.parse_args()

    if args.video:
        if not args.clip or not args.start:
            print("[ERROR] --video requires both --clip and --start (e.g. --clip c03 --start 00:01:23)", file=sys.stderr)
            return 1
        video_path = Path(args.video)
        if not video_path.exists():
            print(f"[ERROR] Video not found: {video_path}", file=sys.stderr)
            return 1
        cdir = Path(args.out_dir) / args.clip
        frames = cut_clip(video_path, args.start, cdir, args.team, args.clip)
        print(f"[OK] {args.clip}: {len(frames)} frames -> {cdir}")
        if len(frames) != 20:
            print(f"[WARN] {args.clip}: got {len(frames)} frames (expected 20)", file=sys.stderr)
        return 0

    if args.clips:
        return cut_from_sources(
            Path(args.sources),
            set(args.clips),
            Path(args.raw_dir),
            Path(args.out_dir),
            args.team,
        )

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
