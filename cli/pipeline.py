"""Reusable video -> frames -> OCR slide-text validation pipeline.

Downloads a YouTube video, extracts slide frames, optionally builds contact
sheets, and OCRs the frames into deduplicated on-screen text for validating
essays against visual evidence.

All artifacts for a presenter are written under tmp/<name>/:
    tmp/<name>/video/<name>.mp4
    tmp/<name>/frames/frame_XXXX.jpg
    tmp/<name>/sheets/sheet_XX.jpg     (optional)
    tmp/<name>/ocr_<name>.txt          (deduplicated slide text)
    tmp/<name>/logs/                   (download/ffmpeg logs)

Usage:
    py cli/pipeline.py <video_id> <name> [--every 4] [--no-sheets]
                       [--skip-download] [--skip-frames] [--skip-ocr]

Examples:
    py cli/pipeline.py bZnRST_-nHU 03_DI_WEICHEN
    py cli/pipeline.py pgwbGi1NpII 15_GOU_YUHAN --every 3
"""
from __future__ import annotations

import argparse
import glob
import os
import subprocess
import sys

import imageio_ffmpeg

# Set ROOT to the parent directory of this script (repository root) 
# so that tmp/ outputs are correctly placed.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()


def paths_for(name: str) -> dict:
    base = os.path.join(ROOT, "tmp", name)
    return {
        "base": base,
        "video": os.path.join(base, "video"),
        "frames": os.path.join(base, "frames"),
        "sheets": os.path.join(base, "sheets"),
        "logs": os.path.join(base, "logs"),
        "ocr": os.path.join(base, f"ocr_{name}.txt"),
    }


def _run(cmd: list[str], log_path: str) -> None:
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "w", encoding="utf-8") as log:
        subprocess.run(cmd, check=True, stdout=log, stderr=subprocess.STDOUT)


def download(video_id: str, name: str, p: dict) -> str:
    os.makedirs(p["video"], exist_ok=True)
    out_tmpl = os.path.join(p["video"], f"{name}.%(ext)s")
    cmd = [
        sys.executable, "-m", "yt_dlp",
        "--js-runtimes", "node",  # YouTube requires a JS runtime to avoid DRM/format errors
        "-f", "best[ext=mp4]/best",
        "--ffmpeg-location", FFMPEG,
        "-o", out_tmpl,
        f"https://youtu.be/{video_id}",
    ]
    print(f"[download] {video_id} -> {p['video']}", flush=True)
    _run(cmd, os.path.join(p["logs"], "download.log"))
    return _find_video(name, p)


def _find_video(name: str, p: dict) -> str:
    for f in sorted(os.listdir(p["video"])):
        if f.startswith(name) and not f.endswith(".part"):
            return os.path.join(p["video"], f)
    raise FileNotFoundError(f"no downloaded video for {name} in {p['video']}")


def extract_frames(video_path: str, p: dict, every_sec: int) -> int:
    os.makedirs(p["frames"], exist_ok=True)
    cmd = [
        FFMPEG, "-y", "-i", video_path,
        "-vf", f"fps=1/{every_sec},scale=1280:-1",
        os.path.join(p["frames"], "frame_%04d.jpg"),
    ]
    print(f"[frames] every {every_sec}s -> {p['frames']}", flush=True)
    _run(cmd, os.path.join(p["logs"], "frames.log"))
    n = len(glob.glob(os.path.join(p["frames"], "frame_*.jpg")))
    print(f"[frames] extracted {n}", flush=True)
    return n


def make_sheets(p: dict, grid: int = 5) -> int:
    os.makedirs(p["sheets"], exist_ok=True)
    cmd = [
        FFMPEG, "-y", "-i", os.path.join(p["frames"], "frame_%04d.jpg"),
        "-vf", f"scale=320:-1,tile={grid}x{grid}",
        os.path.join(p["sheets"], "sheet_%02d.jpg"),
    ]
    print(f"[sheets] {grid}x{grid} -> {p['sheets']}", flush=True)
    _run(cmd, os.path.join(p["logs"], "sheets.log"))
    n = len(glob.glob(os.path.join(p["sheets"], "sheet_*.jpg")))
    print(f"[sheets] built {n}", flush=True)
    return n


def _similar(a: str, b: str) -> float:
    sa, sb = set(a.split()), set(b.split())
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def ocr_frames(name: str, p: dict, every_sec: int, dedup: float = 0.7) -> int:
    from rapidocr_onnxruntime import RapidOCR  # lazy import (heavy)

    ocr = RapidOCR()
    frames = sorted(glob.glob(os.path.join(p["frames"], "frame_*.jpg")))
    print(f"[ocr] {len(frames)} frames -> {p['ocr']}", flush=True)

    out_lines: list[str] = []
    prev = ""
    for i, fp in enumerate(frames):
        result, _ = ocr(fp)
        if not result:
            continue
        text = "\n".join(
            str(item[1]).strip() for item in result if item[1] and str(item[1]).strip()
        )
        if not text or _similar(text, prev) > dedup:
            prev = text or prev
            continue
        secs = i * every_sec
        ts = f"{secs // 60:02d}:{secs % 60:02d}"
        out_lines.append(f"\n===== {os.path.basename(fp)}  (~{ts}) =====\n{text}")
        prev = text

    with open(p["ocr"], "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines))
    print(f"[ocr] wrote {len(out_lines)} unique slides", flush=True)
    return len(out_lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Video -> frames -> OCR pipeline")
    ap.add_argument("video_id", help="11-char YouTube video id")
    ap.add_argument("name", help="presenter key, e.g. 15_GOU_YUHAN")
    ap.add_argument("--every", type=int, default=4, help="seconds between frames")
    ap.add_argument("--no-sheets", action="store_true", help="skip contact sheets")
    ap.add_argument("--skip-download", action="store_true")
    ap.add_argument("--skip-frames", action="store_true")
    ap.add_argument("--skip-ocr", action="store_true")
    args = ap.parse_args(argv)

    p = paths_for(args.name)
    os.makedirs(p["base"], exist_ok=True)

    if args.skip_download:
        video_path = _find_video(args.name, p)
    else:
        video_path = download(args.video_id, args.name, p)
    print(f"[video] {video_path}", flush=True)

    if not args.skip_frames:
        extract_frames(video_path, p, args.every)
        if not args.no_sheets:
            make_sheets(p)

    if not args.skip_ocr:
        ocr_frames(args.name, p, args.every)

    print("DONE", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
