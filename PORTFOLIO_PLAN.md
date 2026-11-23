# Linnéa Sörling: portfolio plan

## Where things are now
- **Live (GitHub Pages):** `portfolio.html` (PDF viewer + download), `b3de7f56.html` (REFLECT videos), `fcff9393.html` (Edblad video).
- **PDF:** `Portfolio_Linnéa_Sörling_2026.pdf`, 32 slides, 16:9. Typeface: Poppins (light + bold). Warm grey `#d9d5d3` cover, white slides with a thin vertical side strip: `LINNÉA SÖRLING | 2026 | 005`.
- **Positioning (p.2):** *"Designer focused on visual systems and production-led design across industrial, graphic and spatial contexts."*
- **Dropbox (`LÄNKAR`):** I couldn't read the listing (it needs JavaScript). Paste the file names so we can map them to projects.

## Projects in the PDF
| # | Project | Client | Discipline | Pages |
|---|---|---|---|---|
| 01 | WMOS Gift Box | Unibail-Rodamco-Westfield | Packaging, print, 3D render | 3–5 |
| 02 | Minecraft Live | Independent Dekor AB | Spatial, props, broadcast | 6–10 |
| 03 | WSP Mariëvik | WSP Sweden | Signage, data merge, LED | 11–15 |
| 04 | REFLECT | University of Gävle (degree project) | Industrial design | 16–19 (+ videos) |
| 05 | Edblad | Edblad | Jewellery visualisation, 3D | 20–21 (+ video) |
| 06 | Trophy Belt | Meter Jarowskij / Prime Video LOL | Prop, production | 22–25 |
| 07 | H&M Home | H&M | Product concepts, CMF | 26–28 |
| 08 | Golf Event | Worldline / Eternity Group | Trophy, event graphics | 29–31 |

## To add
- **T-Drink** (`~/Documents/projects/tdrink`): can + glass patterns (`portfolio/CAN_PATTERN.svg`, `GLASS_PATTERN.svg`), web layout (`WEBB.pdf`), live 3D can (three.js, 4 label variants: Matcha, Citrus, Berry, Blanc). It's the best fit for a scroll-driven, interactive case.
- **Sevron / The Private Room** (`~/Documents/projects/ivers/sevron`): brand, icon, pitch deck (`PrivateRoom.fig`, `pd/`), website. Need to check which parts Linnéa designed.

## Plan
1. **Figma is the source.** Build the portfolio as Figma frames. Each project gets one cover frame and 2–4 detail frames. From the same file, export (a) the PDF and (b) the images the website uses. Then the PDF and the site never drift apart.
2. **Website = scroll version of the PDF.** Keep the PDF's design language (Poppins, grey/white, `/` titles, side strip) and add motion. Videos (REFLECT, Edblad, the T-Drink 3D can) are what a PDF can't show.
3. **Structure:** Home (index of projects) → project page (short text, then image sequence) → contact. The PDF download stays one click away.
4. **Tech:** static HTML/CSS + a little JS (or Vite later). No CMS. Same GitHub Pages repo.

## Folder structure
`portfolio/<project>/` holds each project's README (facts, texts, image order), `images/`, `video/`, `pdf-pages/` (reference) and `source/`. See `portfolio/README.md`.

## Layout directions to compare (`drafts/`)
Open `drafts/index.html`. There is one subfolder per inspiration; see `drafts/README.md`. Each direction uses the real PDF pages as placeholder images.
- **E: Full-screen one-pager (main direction).** One project per screen. Each scroll is one slow, locked transition: a wipe, image parallax, then the text rises line by line. Has an index overlay, side navigation, and keyboard and swipe support. Tune it with `--dur` / `--ease` at the top of `drafts/02-fullscreen-pond/e.html`. Reference: "ponddesign" (URL still needed).
- **SDL: Stockholm Design Lab feel** (`drafts/03-sdl/`). White, Swiss grid, quiet project pages.
- **A: Index list.** Numbered list of clients and projects. On hover, an image follows the cursor. Calm and typographic. Fits a "systems" designer.
- **B: Sticky case study.** Text stays pinned on the left while the images scroll past on the right. Keeps the PDF's side strip.
- **C: Horizontal reel.** Scrolling down moves a strip of projects sideways, like flipping through the PDF.
- **D: Editorial grid + filter.** Grid with discipline filters (Industrial / Packaging / Spatial / 3D).

## Inspiration
- Muzli, *100 Best Designer Portfolio Websites of 2026*: https://muz.li/blog/top-100-most-creative-and-unique-portfolio-websites-of-2025/
- Awwwards, portfolio winners: https://www.awwwards.com/inspiration_search/winner_category_portfolio/
- Sylvain Theyssens (index + hover, direction A): https://www.commarts.com/webpicks/sylvain-theyssens
- Simplestfolio (index + floating image, A): https://www.framer.com/marketplace/templates/simplestfolio/
- Awwwards, fullscreen sticky case studies (B): https://www.awwwards.com/inspiration/fullscreen-case-studies-sticky-scroll-animation-noxediem-creative-production
- Awwwards, horizontal case scroll (C): https://www.awwwards.com/inspiration/horizontal-case-scroll-stercq
- Codrops, Gianluca Gradogna Portfolio '25 build: https://tympanus.net/codrops/2025/01/30/case-study-gianluca-gradogna-portfolio-25/

## Landing film (ref: Propeller)
propellerdesign.com opens with a full-screen, muted, looping showreel: about 30s of hard cuts, roughly 1s per shot, with no text or transitions. The shots alternate **process** (sketching, CAD, models), **product detail** (macro) and **context/use** (drone shots, in use, app). The colour is calm and consistent. Full notes: `drafts/05-propeller/README.md`.
For Linnéa: film short 1–3s clips of sketching, model building, workshop work, material close-ups and the finished object in use. A draft reel from the existing images is in `drafts/05-propeller/reel.mp4` (re-cut with `make_reel.py`).

## Images
The hero images in `portfolio/*/images/` were pulled out of the PDF and are only about 1100px wide. Full-screen needs Figma exports at about 2400–2800px wide, in landscape for full-bleed scenes. Portrait works for split scenes.

## Open questions for Linnéa
- Which direction (A–D), or which mix (for example, A for home and B for project pages)?
- Are T-Drink and Sevron in? What was her role on each?
- Is a Swedish version needed, or English only?
- Domain: stay on github.io or move to her own domain?
