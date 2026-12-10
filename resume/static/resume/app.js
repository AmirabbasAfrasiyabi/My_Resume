(() => {
  const fa = window.PORTFOLIO_LANG === "fa";
  const languageKey = fa ? "fa" : "en";
  const translate = root => root.querySelectorAll("[data-en][data-fa]").forEach(node => { node.innerHTML = node.dataset[languageKey]; });
  translate(document);

  const nav = document.querySelector(".main-nav");
  const menu = document.querySelector(".menu");
  if (menu && nav) menu.addEventListener("click", () => nav.classList.toggle("open"));
  document.querySelectorAll(".main-nav a").forEach(link => link.addEventListener("click", () => nav.classList.remove("open")));

  const selector = document.querySelector(".resume-selector");
  const switchButton = document.querySelector("#resume-switch");
  const options = document.querySelector("#resume-options");
  if (switchButton && options) {
    switchButton.addEventListener("click", () => {
      const willOpen = options.hidden;
      options.hidden = !willOpen;
      switchButton.setAttribute("aria-expanded", String(willOpen));
    });
    options.querySelectorAll("a").forEach(link => link.addEventListener("click", () => {
      options.hidden = true;
      switchButton.setAttribute("aria-expanded", "false");
    }));
  }
  document.addEventListener("pointerdown", event => {
    if (selector && !selector.contains(event.target) && options && !options.hidden) {
      options.hidden = true;
      switchButton.setAttribute("aria-expanded", "false");
    }
  });
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && options && !options.hidden) {
      options.hidden = true;
      switchButton.setAttribute("aria-expanded", "false");
      switchButton.focus();
    }
  });

  const sections = [...document.querySelectorAll("main section[id]")];
  const navLinks = [...document.querySelectorAll('.main-nav a[href^="#"]')];
  const sceneLinks = [...document.querySelectorAll(".scene-rail a")];
  if ("IntersectionObserver" in window && navLinks.length) {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) {
        navLinks.forEach(link => link.classList.toggle("active", link.hash === `#${entry.target.id}`));
        sceneLinks.forEach(link => link.classList.toggle("is-active", link.hash === `#${entry.target.id}`));
      }
    }), { rootMargin: "-25% 0px -65% 0px" });
    sections.forEach(section => observer.observe(section));
  }

  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduced && "IntersectionObserver" in window) {
    const sceneObserver = new IntersectionObserver(entries => entries.forEach(entry => {
      entry.target.classList.toggle("scene-visible", entry.isIntersecting);
    }), { threshold: 0.16, rootMargin: "-10% 0px -10% 0px" });
    sections.forEach(section => {
      section.classList.add("scene-section");
      sceneObserver.observe(section);
    });
  }

  const nameParts = [
    document.querySelector("#hero-first-name"),
    document.querySelector("#hero-last-name")
  ];
  const title = document.querySelector("#hero-title");
  const description = document.querySelector("#hero-description");
  const heroCursor = document.querySelector("#hero-cursor");
  if (nameParts.every(Boolean) && title && description) {
    const fullNames = nameParts.map(node => node.textContent.trim());
    if (reduced) {
      if (heroCursor) heroCursor.remove();
      title.classList.add("hero-copy-ready");
      description.classList.add("hero-copy-ready");
    } else {
      nameParts.forEach(node => { node.textContent = ""; });
      title.classList.add("hero-copy-pending");
      description.classList.add("hero-copy-pending");
      let partIndex = 0;
      const typeNextName = () => {
        if (partIndex >= nameParts.length) {
          title.classList.remove("hero-copy-pending");
          title.classList.add("hero-copy-ready");
          window.setTimeout(() => {
            description.classList.remove("hero-copy-pending");
            description.classList.add("hero-copy-ready");
            if (heroCursor) heroCursor.hidden = true;
          }, 650);
          return;
        }
        const node = nameParts[partIndex];
        const text = fullNames[partIndex++];
        if (heroCursor) node.after(heroCursor);
        let charIndex = 0;
        const typeCharacter = () => {
          node.textContent = text.slice(0, ++charIndex);
          if (charIndex < text.length) window.setTimeout(typeCharacter, 105);
          else window.setTimeout(typeNextName, 420);
        };
        typeCharacter();
      };
      typeNextName();
    }
  }

})();