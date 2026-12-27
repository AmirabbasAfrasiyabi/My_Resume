(() => {
  if (!("IntersectionObserver" in window) || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const root = document.documentElement;
  const seen = new WeakSet();
  const observer = new IntersectionObserver(entries => {
    entries.filter(entry => entry.isIntersecting).forEach((entry, index) => {
      entry.target.style.setProperty("--delay", `${index * 80}ms`);
      entry.target.classList.add("sx-in");
      observer.unobserve(entry.target);
    });
  }, { threshold: 0.15, rootMargin: "0px 0px -8% 0px" });

  const init = () => {
    if (root.classList.contains("intro-pending")) return;
    document.querySelectorAll("[data-sx]").forEach(node => {
      if (seen.has(node)) return;
      seen.add(node);
      observer.observe(node);
    });
  };

  root.classList.add("sx-ready");
  new MutationObserver(init).observe(root, { attributes: true, attributeFilter: ["class"] });
  new MutationObserver(init).observe(document.getElementById("home"), { childList: true });
  init();
})();
