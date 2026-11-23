// Shared bits for the 04-above drafts: menu toggle + draft switcher.
menuBtn.onclick = () => { const o = menu.classList.toggle("open"); menuBtn.textContent = o ? "CLOSE" : "MENU"; };
menu.addEventListener("click", (e) => { if (e.target.tagName === "A") { menu.classList.remove("open"); menuBtn.textContent = "MENU"; } });
addEventListener("keydown", (e) => { if (e.key === "Escape" && menu.classList.contains("open")) menuBtn.click(); });
(function () {
  const links = [["../index.html", "← drafts"], ["../01-directions/a.html", "A–D"], ["../02-fullscreen-pond/e.html", "E"], ["../03-sdl/index.html", "SDL"], ["index.html", "Above"], ["case.html", "Above case"]];
  document.body.insertAdjacentHTML("beforeend", `<nav style="position:fixed;z-index:99;bottom:14px;left:50%;transform:translateX(-50%);display:flex;gap:2px;background:rgba(20,20,20,.85);padding:5px;border-radius:99px;font:12px 'Inter Tight',sans-serif">${links.map(([h, t]) => `<a href="${h}" style="color:#fff;padding:6px 12px">${t}</a>`).join("")}</nav>`);
})();
