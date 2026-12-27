(() => {
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const clamp = value => Math.min(1, Math.max(0, value));
  const colors = ["#2fc99a", "#b45cf0"];
  let section = null;
  let words = [];
  let frame = 0;

  const splitText = paragraph => {
    const keys = (paragraph.dataset.keywords || "").split(/[,،]/).map(key => key.trim()).filter(Boolean);
    const escaped = [...keys].sort((a, b) => b.length - a.length).map(key => key.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
    const parts = escaped.length ? paragraph.textContent.split(new RegExp(`(${escaped.join("|")})`, "giu")) : [paragraph.textContent];
    const fragment = document.createDocumentFragment();
    parts.forEach(part => {
      const index = keys.findIndex(key => key.toLowerCase() === part.toLowerCase());
      part.split(/(\s+)/).filter(Boolean).forEach(token => {
        if (!token.trim()) return fragment.append(token);
        const span = document.createElement("span");
        span.className = index < 0 ? "ab-word" : "ab-word ab-key";
        if (index >= 0) span.style.setProperty("--key", colors[index % colors.length]);
        span.textContent = token;
        fragment.append(span);
      });
    });
    paragraph.replaceChildren(fragment);
    return [...paragraph.querySelectorAll(".ab-word")];
  };

  const update = () => {
    frame = 0;
    if (!section || reduced) return;
    const viewport = window.innerHeight;
    const box = section.getBoundingClientRect();
    section.style.setProperty("--ab-scroll", clamp((viewport - box.top) / (viewport + box.height)).toFixed(3));
    const paragraph = section.querySelector(".ab-text");
    if (!paragraph) return;
    const rect = paragraph.getBoundingClientRect();
    const start = window.scrollY + rect.top - viewport * 0.3;
    const distance = Math.max(rect.height - viewport * 0.15, viewport * 0.25);
    const end = Math.min(start + distance, document.documentElement.scrollHeight - viewport);
    const progress = end > start ? clamp((window.scrollY - start) / (end - start)) : clamp((viewport - rect.bottom) / (viewport * 0.25));
    words.forEach((word, i) => word.style.setProperty("--p", clamp(progress * words.length - i).toFixed(2)));
  };

  const schedule = () => {
    if (!frame) frame = window.requestAnimationFrame(update);
  };

  const observer = "IntersectionObserver" in window ? new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-in");
      observer.unobserve(entry.target);
    });
  }, { threshold: 0.2 }) : null;

  const init = () => {
    const next = document.getElementById("about");
    if (!next || next === section) return;
    section = next;
    const paragraph = section.querySelector(".ab-text");
    words = paragraph ? splitText(paragraph) : [];
    if (observer && !reduced) {
      section.classList.add("is-ready");
      observer.observe(section);
    } else {
      words.forEach(word => word.style.setProperty("--p", 1));
    }
    schedule();
  };

  const setBusy = () => document.getElementById("about")?.setAttribute("aria-busy", "true");

  document.addEventListener("click", event => {
    const link = event.target.closest("[data-track-switch], a.lang");
    if (event.defaultPrevented && link && link.getAttribute("aria-current") !== "page") setBusy();
  });
  window.addEventListener("popstate", event => {
    if (event.state?.resume) setBusy();
  });
  window.addEventListener("scroll", schedule, { passive: true });
  window.addEventListener("resize", schedule, { passive: true });
  new MutationObserver(init).observe(document.getElementById("home"), { childList: true });
  init();
})();
