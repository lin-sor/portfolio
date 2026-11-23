#!/usr/bin/env python3
"""Build a Propeller-style landing reel (hard cuts, ~1s shots, slow push-in) from portfolio images + videos.

Usage (from repo root):  python3 drafts/05-propeller/make_reel.py
Output: drafts/05-propeller/reel.mp4 (+ reel-poster.jpg). Edit SHOTS to change order/length.
Needs ffmpeg. Images are pre-scaled to 2x so the push-in stays smooth.
"""
import os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(os.path.dirname(__file__), "reel.mp4")
W, H, FPS = 1280, 720, 30
P = lambda proj, f: os.path.join(ROOT, "portfolio", proj, "images", f)
V = lambda f: os.path.join(ROOT, f)

# (source, seconds, start-offset for videos). Rhythm: process -> detail -> context, repeat. Mix tight and wide.
SHOTS = [
    (P("reflect", "render.jpg"), 1.4, 0),
    (P("minecraft-live", "pdf-07-01.jpg"), 1.0, 0),      # sketch / process
    (P("wmos-gift-box", "hero.jpg"), 1.1, 0),
    (V("lucka.mp4"), 1.8, 1.0),                            # REFLECT motion
    (P("trophy-belt", "belt.jpg"), 1.0, 0),
    (P("wsp-marievik", "reception.jpg"), 1.1, 0),
    (P("edblad", "hoops.jpg"), 1.0, 0),
    (P("minecraft-live", "broadcast.jpg"), 1.2, 0),
    (P("hm-home", "tray.jpg"), 1.0, 0),
    (V("edblad.mp4"), 1.6, 0.5),
    (P("t-drink", "feel-01.webp"), 1.0, 0),
    (P("golf-event", "trophy.jpg"), 1.0, 0),
    (P("wsp-marievik", "led.jpg"), 1.0, 0),
    (P("trophy-belt", "aired.jpg"), 1.1, 0),
    (V("lada.mp4"), 1.8, 2.0),
    (P("minecraft-live", "studio.jpg"), 1.0, 0),
    (P("t-drink", "feel-03.webp"), 1.0, 0),
    (P("sevron", "room.webp"), 1.2, 0),
    (P("reflect", "render.jpg"), 1.6, 0),                  # loop back to the first frame
]

def main():
    args, filters = ["ffmpeg", "-y", "-loglevel", "error"], []
    for i, (src, dur, off) in enumerate(SHOTS):
        if not os.path.exists(src):
            sys.exit(f"missing: {src}")
        frames = int(dur * FPS)
        if src.endswith(".mp4"):
            args += ["-ss", str(off), "-t", str(dur), "-i", src]
            filters.append(f"[{i}:v]fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,"
                           f"trim=end_frame={frames},setpts=PTS-STARTPTS[v{i}]")
        else:
            args += ["-loop", "1", "-t", str(dur), "-i", src]
            # slow push-in toward centre (1.00 -> ~1.05 over the shot)
            filters.append(f"[{i}:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                           f"zoompan=z='1+0.05*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
                           f"setsar=1,trim=end_frame={frames},setpts=PTS-STARTPTS[v{i}]")
    n = len(SHOTS)
    filters.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,format=yuv420p[out]")
    args += ["-filter_complex", ";".join(filters), "-map", "[out]", "-an",
             "-c:v", "libx264", "-preset", "slow", "-crf", "26", "-movflags", "+faststart", OUT]
    subprocess.run(args, check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", OUT, "-frames:v", "1", "-q:v", "3",
                    OUT.replace(".mp4", "-poster.jpg")], check=True)
    print("wrote", OUT, f"{os.path.getsize(OUT)/1e6:.1f} MB", f"{sum(s[1] for s in SHOTS):.1f}s")

if __name__ == "__main__":
    main()
