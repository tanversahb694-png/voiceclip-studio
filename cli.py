"""
Optional command-line interface (handy for testing / grading without the GUI).

Examples:
    python cli.py voice.mp3
    python cli.py voice.mp3 -o out.mp4 --orientation landscape --model small
    python cli.py story.wav --no-captions --music assets/music/calm.mp3
"""
import argparse
import os
import sys
from pathlib import Path

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "src")
if os.path.isdir(SRC) and SRC not in sys.path:
    sys.path.insert(0, SRC)

from voiceclip.config import load_config
from voiceclip.pipeline import run_pipeline


def main():
    ap = argparse.ArgumentParser(description="VoiceClip Studio - CLI")
    ap.add_argument("input", help="voice or video file")
    ap.add_argument("-o", "--output", default=None, help="output mp4 path")
    ap.add_argument("--orientation", choices=["portrait", "landscape", "square"], default=None)
    ap.add_argument("--model", default=None, help="whisper model: tiny/base/small/medium/large-v3")
    ap.add_argument("--clip-seconds", type=float, default=None)
    ap.add_argument("--no-captions", action="store_true")
    ap.add_argument("--music", default=None, help="path to a background music file")
    ap.add_argument("--key", default=None, help="Pixabay API key (else config.ini / env)")
    args = ap.parse_args()

    cfg = load_config(pixabay_api_key=args.key)
    if args.orientation:
        cfg.video.orientation = args.orientation
    if args.model:
        cfg.whisper.model = args.model
    if args.clip_seconds:
        cfg.video.clip_seconds = args.clip_seconds
    if args.no_captions:
        cfg.captions.enabled = False
    if args.music:
        cfg.music.enabled = True
        cfg.music.file = args.music

    out = args.output or str(Path(args.input).with_name(Path(args.input).stem + "_voiceclip.mp4"))

    def cb(frac, msg):
        print(f"[{int(frac*100):3d}%] {msg}")

    res = run_pipeline(args.input, out, cfg, progress=cb)
    print(f"\nSaved: {res.output_path}")
    print(f"Scenes: {len(res.scenes)} | found: {res.clips_found} | missing: {res.clips_missing}")


if __name__ == "__main__":
    main()
