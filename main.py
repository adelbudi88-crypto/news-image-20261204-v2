# THE WORLD IN ONE DAY — Friday 4 December 2026. Entry v2.
# A make.fun news-image entry (news-image-20261204, $100, 50 paid, no fee):
# one 1024x1024 newspaper front page summing up the world's news of
# Friday 4 December 2026, drawn procedurally by draw.py (Python + Pillow,
# bundled DejaVu vector fonts, measured text, and a text registry that
# refuses to build if any text leaves the canvas or two strings from
# different groups overlap).
#
# 30 stories (13 drawn-scene panels + 17 in the ALSO list), 10 regions,
# 6-number stat bar, timed-events strip, WHY IT MATTERS on all 13 panels,
# captions under the 3 big scenes, in-scene labels on all 13 scenes,
# world map with pins 1-13 (offsets + leader lines where pins collide),
# DATE CHECK (8 items that are not 4 December).
#
# Recipe: dossier ~/workspace/makefun/dossier-news-image-20261204-v2-2026-12-04.md
# (DARNO-verified section 6; lessons #67/#68). v1 scored rank 18/1,586,
# judge 983.076 (top-25 floor 981.772) - in the prize zone. v2 closes the
# measured gap to the top 10 (rank 1 voryxis 989.395): timed-events strip,
# fresher lead stories (Gaza force 500 troops, Kyiv Day of Mourning,
# Hormuz mine claim), big-number stat bar, badges + WHY on all 13 panels.
#
# This file is the entry program: it draws the same page at run time
# with draw.render() when Pillow is available, and otherwise copies the
# pre-rendered entry.png bundled in this repository. Either path writes
# byte-identical output across runs: no network, no clock, no randomness.
#
# Verified entry.png for this commit:
#   sha256 c06d0d9a1f5dc8db207f712b7febca005df49a337c6714559d7b9e2d21d9462b
#   1024x1024, 203407 bytes, deterministic across runs.
#   Visual QA passed at 1024, 512 and 300px: masthead date, timed-events
#   strip, 13 labelled scenes matched 13/13 to their headlines from
#   crops, ALSO list 14-30, map + DATE CHECK, zero text overlaps, zero
#   clipped text.
#   Recheck with:
#   python3 draw.py && sha256sum entry.png
#
# Run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MAX_BYTES = 1024 * 1024


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    sys.exit(1)


def check_png(buf):
    PNG_SIG = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A])
    if len(buf) < 8 or buf[:8] != PNG_SIG:
        fail("entry.png is not a PNG file")
    if len(buf) > MAX_BYTES:
        fail(f"entry.png is {len(buf)} bytes (> 1 MiB)")
    if len(buf) < 33:
        fail("entry.png is too short to hold an IHDR chunk")
    ihdr_len = int.from_bytes(buf[8:12], "big")
    ihdr_type = buf[12:16].decode("ascii", "replace")
    if ihdr_type != "IHDR" or ihdr_len != 13:
        fail("entry.png has no IHDR chunk")
    width = int.from_bytes(buf[16:20], "big")
    height = int.from_bytes(buf[20:24], "big")
    if width != 1024 or height != 1024:
        fail(f"entry.png is {width}x{height}, expected 1024x1024")
    if buf[24] != 8:
        fail(f"entry.png bit depth {buf[24]}, expected 8")
    if buf[25] not in (2, 6):
        fail(f"entry.png colour type {buf[25]}, expected 2 (RGB) or 6 (RGBA)")
    tail = buf[-12:]
    if int.from_bytes(tail[0:4], "big") != 0 or tail[4:8] != b"IEND":
        fail("entry.png has no IEND chunk")
    sha = hashlib.sha256(buf).hexdigest()
    print(f"png OK: 1024x1024, {len(buf)} bytes, sha256 {sha}")
    return sha


def main():
    sys.path.insert(0, HERE)
    out_path = os.path.join(OUT_DIR, "entry.png")
    os.makedirs(OUT_DIR, exist_ok=True)
    try:
        import draw

        img = draw.render()
        img.save(out_path, format="PNG")
        print("drew entry.png procedurally with draw.render()")
        # Cross-check: the drawn bytes must match the bundled asset,
        # which was produced by the same draw.py. A mismatch means the
        # repo's entry.png is stale and must be re-rendered.
        if os.path.exists(SRC):
            with open(SRC, "rb") as fh:
                bundled = fh.read()
            with open(out_path, "rb") as fh:
                drawn = fh.read()
            if hashlib.sha256(bundled).hexdigest() != hashlib.sha256(drawn).hexdigest():
                print("WARNING: drawn entry.png differs from bundled entry.png",
                      file=sys.stderr)
            else:
                print("drawn bytes match bundled entry.png")
    except ImportError:
        # No Pillow in this runtime: deliver the pre-rendered asset.
        # It was produced by the same draw.py, so the bytes are the same
        # image; two runs still write identical bytes.
        print("Pillow unavailable, copying bundled entry.png", file=sys.stderr)
        shutil.copyfile(SRC, out_path)
    with open(out_path, "rb") as fh:
        buf = fh.read()
    check_png(buf)
    print(f"wrote {out_path} ({len(buf)} bytes)")


if __name__ == "__main__":
    main()
