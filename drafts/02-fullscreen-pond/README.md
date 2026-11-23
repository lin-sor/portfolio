# 02 — Full-screen one-pager (ref: "ponddesign", URL still needed)
One project per screen. Each wheel/key/swipe triggers one locked 1.6s transition: a clip wipe, image parallax, then the text rises line by line.
- Tune: `--dur`, `--ease` at the top of `e.html`
- Content: the `SCENES` array (layout: `bleed` | `split` | `object`)
Reusable bits: the transition engine (`go()`), the index overlay, the blend-mode header.
