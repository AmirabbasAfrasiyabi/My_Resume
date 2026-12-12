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
  const activeTitle = document.querySelector("#scene-current-title");
  const activeLabel = document.querySelector("#scene-current-label");
  const sceneRail = document.querySelector(".scene-rail");
  let activeSectionId = "";
  let titleFrame = 0;
  const positionMarker = activeIndex => {
    if (!sceneRail || activeIndex < 0 || !sceneLinks[activeIndex]) return;
    const railBox = sceneRail.getBoundingClientRect();
    const linkBox = sceneLinks[activeIndex].getBoundingClientRect();
    sceneRail.style.setProperty("--marker-y", `${linkBox.top + linkBox.height / 2 - railBox.top}px`);
  };
  const updateActiveSection = section => {
    if (!section || section.id === activeSectionId) return;
    activeSectionId = section.id;
    navLinks.forEach(link => link.classList.toggle("active", link.hash === `#${section.id}`));
    const activeIndex = sceneLinks.findIndex(link => link.hash === `#${section.id}`);
    sceneLinks.forEach((link, index) => {
      link.classList.toggle("is-active", index === activeIndex);
      if (index === activeIndex) link.setAttribute("aria-current", "step");
      else link.removeAttribute("aria-current");
    });
    if (sceneRail && activeIndex >= 0) {
      sceneRail.style.setProperty("--progress", String(activeIndex / Math.max(1, sceneLinks.length - 1)));
      sceneRail.style.setProperty("--active-index", String(activeIndex));
      positionMarker(activeIndex);
    }
    if (activeTitle) {
      const heading = section.querySelector(".section-head h2");
      const text = section.id === "hero" ? "" : heading ? heading.textContent.trim() : "";
      const sectionLabel = section.id === "hero" || !heading ? "" : (fa ? heading.dataset.sectionFa : heading.dataset.sectionEn) || "";
      window.cancelAnimationFrame(titleFrame);
      activeTitle.classList.remove("title-enter");
      activeTitle.textContent = text;
      activeTitle.lang = heading ? heading.lang || languageKey : languageKey;
      activeTitle.dir = heading ? heading.dir || (fa ? "rtl" : "ltr") : (fa ? "rtl" : "ltr");
      if (activeLabel) {
        activeLabel.classList.remove("label-enter");
        activeLabel.textContent = sectionLabel;
        activeLabel.lang = heading ? heading.dataset.sectionLang || languageKey : languageKey;
        activeLabel.dir = activeLabel.lang === "fa" ? "rtl" : "ltr";
      }
      titleFrame = window.requestAnimationFrame(() => activeTitle.classList.add("title-enter"));
      if (activeLabel) window.requestAnimationFrame(() => activeLabel.classList.add("label-enter"));
    }
  };
  const syncActiveSection = () => {
    if (!sections.length) return;
    const targetY = window.innerHeight * 0.48;
    let active = null;
    let nearestDistance = Infinity;
    sections.forEach(section => {
      const rect = section.getBoundingClientRect();
      const distance = targetY < rect.top ? rect.top - targetY : targetY > rect.bottom ? targetY - rect.bottom : 0;
      if (distance < nearestDistance) {
        active = section;
        nearestDistance = distance;
      }
    });
    updateActiveSection(active);
  };
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver(() => {
      syncActiveSection();
    }, { rootMargin: "-28% 0px -42% 0px", threshold: [0, 0.05, 0.2, 0.5] });
    sections.forEach(section => observer.observe(section));
    if (sections.length) updateActiveSection(sections[0]);
  }
  let scrollFrame = 0;
  window.addEventListener("scroll", () => {
    if (scrollFrame) return;
    scrollFrame = window.requestAnimationFrame(() => {
      scrollFrame = 0;
      syncActiveSection();
    });
  }, { passive: true });
  window.addEventListener("resize", () => {
    const activeIndex = sceneLinks.findIndex(link => link.classList.contains("is-active"));
    positionMarker(activeIndex);
  }, { passive: true });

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
