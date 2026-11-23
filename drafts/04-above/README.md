# 04 — above.se feel (above.se, above.se/case/trixig)
What we observed: Suisse Intl (→ Inter Tight here), off-black #1e1e1e on off-white #f8f8f8, accent #f6c569, a ~140px headline with tight tracking,
a white MENU pill top right, a client logo row, and a project mosaic with client / project / one-liner / tag (case, new…).
Case page: full-screen hero (client bold, project, huge headline) → "• Introduction" → images → "• Result" → images → "• About" (client, capabilities) → Next case.

Here:
- `index.html`: home. Hero, logo marquee (SVGs from `portfolio/_logos/`, or the name as text), Work as a mosaic or a list (toggle).
- `case.html#<project>`: locked case. One scroll/key/swipe = one page (1.15s slide). Scrolling past "Next case" opens the next project.
  Deep link to a page: `case.html#reflect/3`. Pages are built from the images that exist, so more images mean more pages.
- Texts: `../_shared/projects.js`. The `headline` lines are draft copy. Linnéa should rewrite them.
