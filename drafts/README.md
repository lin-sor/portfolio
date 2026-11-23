# drafts/

Throwaway prototypes. One folder per inspiration, so we can mix them later.

| Folder | Inspiration | What to take from it |
|---|---|---|
| `01-directions/` | general portfolio patterns | A index list + hover, B sticky case, C horizontal reel, D grid + filter |
| `02-fullscreen-pond/` | ponddesign (URL still needed) | full-screen scenes, slow locked transitions, premium motion |
| `03-sdl/` | Stockholm Design Lab | calm Swiss grid, one type weight, quiet project pages |
| `04-above/` | above.se | clean home with client logos + project overview (grid/list); locked, page-by-page case pages |
| `05-propeller/` | propellerdesign.com | full-screen showreel landing (1s hard cuts), how the video is built, `make_reel.py` |
| `_shared/` | — | base.css, data.js (01–02), projects.js (04+: shared texts, clients), PDF page renders |

All the real images come from `../portfolio/<project>/images/` (list in `../portfolio/images.js`).
To view: run `python3 -m http.server` in the repo root, then open `/drafts/`.

New inspiration → new folder `04-<name>/` with an `index.html` + `README.md`, then add a card to `index.html`.
