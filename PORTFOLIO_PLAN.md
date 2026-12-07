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

## Old layout drafts
The earlier design experiments (directions A–E, SDL, Above, Propeller) were removed from this branch. They are preserved on the `backup-old-site` branch under `drafts/`.
