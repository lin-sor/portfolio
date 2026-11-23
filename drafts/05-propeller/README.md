# 05: Propeller feel (propellerdesign.com)

## What their landing video is
- **Full-screen hero video.** It fills the whole screen (`h-screen`, `object-cover`) and is muted, autoplays and loops. The header sits on top of it (pulled up with a negative margin) in white. There's no text on the video at all: the film is the first thing you see.
- **It's a showreel montage:** about **30 seconds** of **hard cuts**, each shot about **1 second**, with no transitions and no text. It's streamed through Mux at 480p–1080p, with a separate cut for mobile and a still image while it loads.
- **The rhythm alternates three kinds of shot:**
  1. **Process:** people at the studio table, sketching, CAD on screen, foam models, soldering.
  2. **Product detail:** tight macro shots of a part (a helmet edge, a handlebar, CNC milling, a button and display).
  3. **Context / use:** drone shots of the product in its setting, someone riding the e-foil, the app on a phone, the cyclist in the city.
- **The colour is calm and consistent.** Clean white or grey studio shots alternate with real-world footage. It feels "Scandinavian": soft light, little saturation.
- **Why it works:** in 30 seconds it shows *how they work* (process), *what they make* (objects) and *that it's real* (in use), without a word.

## The page under the video
1. Hero video (100vh).
2. A statement block: "We're a Scandinavian design agency." (large), a grey sub-line, an "Our Expertise →" link, and media on one side.
3. **Project cards:** four big featured projects, each a large image with client name + one-line tagline + "Learn more".
4. A **2×2 grid** of more projects (client + tagline).
5. A **collage** of three images in mixed sizes.
6. A "More work →" link, then the footer: "We're always on the lookout for … Say hello", with the menu repeated.
- Type: one sans-serif at weight 400, large (~48px) statements, grey secondary text, lots of white, fade-up on scroll.

## For Linnéa
- **The reel:** `make_reel.py` renders `reel.mp4` from her portfolio images and videos, with ~1s hard cuts and a slow push-in, at 1280×720 and about 2 MB. Change the `SHOTS` list to re-cut it, then run `python3 drafts/05-propeller/make_reel.py`.
- **Real footage is what will make it:** short clips (1–3s) of her sketching, building models, prototypes in the workshop, macro shots of materials, the finished object in use, and a broadcast clip. A phone filming in 4K at 24/25fps and a steady hand is enough. Keep the light and colour consistent, and edit to the same ~1s rhythm.
- **Build the final version for the web:** 1920×1080 H.264 at ~4–6 Mbit, max 20–30s, no audio, plus a separate 9:16 mobile cut and a poster frame.
