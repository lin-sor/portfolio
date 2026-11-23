// Adds .in to .reveal elements as they scroll into view.
window.observeReveals = () => {
  const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && (e.target.classList.add("in"), io.unobserve(e.target))), { threshold: 0.15 });
  document.querySelectorAll(".reveal:not(.in)").forEach((el) => io.observe(el));
};
document.body.insertAdjacentHTML("beforeend", window.NAV);
