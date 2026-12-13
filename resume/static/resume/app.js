(() => {
  const fa = window.PORTFOLIO_LANG === "fa";
  const languageKey = fa ? "fa" : "en";
  const translate = root => root.querySelectorAll("[data-en][data-fa]").forEach(node => { node.innerHTML = node.dataset[languageKey]; });
  translate(document);

  const nav = document.querySelector(".main-nav");
  const menu = document.querySelector(".menu");
  if (menu && nav) menu.addEventListener("click", () => nav.classList.toggle("open"));
  document.querySelectorAll(".main-nav a").forEach(link => link.addEventListener("click", () => nav.classList.remove("open")));

  let sections = [];
  let navLinks = [];
  let activeSectionId = "";
  let scrollFrame = 0;
  let sectionObserver = null;
  let revealObserver = null;
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const runBrandIntro = () => {
    const root = document.documentElement;
    const overlay = document.querySelector(".site-intro-logo");
    const overlayImage = overlay?.querySelector("img");
    const headerImage = document.querySelector(".brand-logo");
    if (reduced || !overlay || !overlayImage || !headerImage) {
      root.classList.remove("intro-pending");
      overlay?.remove();
      return;
    }
    window.requestAnimationFrame(() => root.classList.add("intro-logo-visible"));
    window.setTimeout(() => {
      const target = headerImage.getBoundingClientRect();
      const centerX = target.left + target.width / 2;
      const centerY = target.top + target.height / 2;
      const originX = window.innerWidth / 2;
      const originY = window.innerHeight / 2;
      const scale = target.width / overlayImage.getBoundingClientRect().width;
      root.style.setProperty("--intro-logo-dx", `${centerX - originX}px`);
      root.style.setProperty("--intro-logo-dy", `${centerY - originY}px`);
      root.style.setProperty("--intro-logo-scale", String(scale));
      root.classList.add("intro-logo-travel", "intro-content-visible");
    }, 360);
    window.setTimeout(() => {
      root.classList.add("intro-finished");
      root.classList.remove("intro-pending");
      overlay.remove();
    }, 1510);
  };

  runBrandIntro();

  const updateActiveSection = section => {
    if (!section || section.id === activeSectionId) return;
    activeSectionId = section.id;
    navLinks.forEach(link => link.classList.toggle("active", link.hash === `#${section.id}`));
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

  const initializeSections = () => {
    if (sectionObserver) sectionObserver.disconnect();
    if (revealObserver) revealObserver.disconnect();
    sections = [...document.querySelectorAll("main section[id]")];
    navLinks = [...document.querySelectorAll('.main-nav a[href^="#"]')];
    activeSectionId = "";
    if ("IntersectionObserver" in window) {
      sectionObserver = new IntersectionObserver(syncActiveSection, { rootMargin: "-28% 0px -42% 0px", threshold: [0, 0.05, 0.2, 0.5] });
      sections.forEach(section => sectionObserver.observe(section));
      if (!reduced) {
        revealObserver = new IntersectionObserver(entries => entries.forEach(entry => {
          if (!entry.isIntersecting) return;
          entry.target.classList.add("is-revealed", "scene-visible");
          revealObserver.unobserve(entry.target);
        }), { threshold: 0.12, rootMargin: "-5% 0px -5% 0px" });
        sections.forEach(section => {
          section.classList.remove("scene-section");
          section.classList.add("scroll-reveal");
          revealObserver.observe(section);
        });
      }
    }
    syncActiveSection();
  };

  initializeSections();
  window.history.replaceState({ resume: true }, "", window.location.href);
  window.addEventListener("scroll", () => {
    if (scrollFrame) return;
    scrollFrame = window.requestAnimationFrame(() => {
      scrollFrame = 0;
      syncActiveSection();
    });
  }, { passive: true });

  const replaceResumeContent = async (url, addHistory) => {
    const currentTrack = document.body.dataset.track;
    document.querySelector(".resume-switcher-section")?.setAttribute("aria-busy", "true");
    const response = await fetch(url, { headers: { "X-Requested-With": "XMLHttpRequest" } });
    if (!response.ok) throw new Error("Resume could not be loaded");
    const html = await response.text();
    const nextDocument = new DOMParser().parseFromString(html, "text/html");
    const ids = ["hero", "resume-switcher", "about", "experiences", "education", "skills", "contact"];
    ids.forEach(id => {
      const current = document.getElementById(id);
      const next = nextDocument.getElementById(id);
      if (current && next) current.replaceWith(next);
    });
    document.body.dataset.track = nextDocument.body.dataset.track;
    document.title = nextDocument.title;
    const currentDescription = document.querySelector('meta[name="description"]');
    const nextDescription = nextDocument.querySelector('meta[name="description"]');
    if (currentDescription && nextDescription) currentDescription.content = nextDescription.content;
    const currentLanguageLink = document.querySelector(".topbar .lang");
    const nextLanguageLink = nextDocument.querySelector(".topbar .lang");
    if (currentLanguageLink && nextLanguageLink) currentLanguageLink.href = nextLanguageLink.href;
    if (addHistory) window.history.pushState({ resume: true }, "", url);
    translate(document);
    initializeSections();
    runHeroTyping();
    const switcher = document.querySelector(".resume-switcher-section");
    if (switcher) switcher.removeAttribute("aria-busy");
    return currentTrack !== document.body.dataset.track;
  };

  document.addEventListener("click", async event => {
    const card = event.target.closest("[data-track-switch]");
    if (!card || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    if (card.getAttribute("aria-current") === "page") return;
    try {
      await replaceResumeContent(card.href, true);
    } catch (error) {
      window.location.assign(card.href);
    }
  });

  window.addEventListener("popstate", async event => {
    if (!event.state || !event.state.resume) return;
    try {
      await replaceResumeContent(window.location.href, false);
    } catch (error) {
      window.location.reload();
    }
  });

  let heroTypingTimers = [];
  let heroTypingRun = 0;

  function runHeroTyping() {
    heroTypingRun += 1;
    const currentRun = heroTypingRun;
    heroTypingTimers.forEach(window.clearTimeout);
    heroTypingTimers = [];
    const nameParts = [document.querySelector("#hero-first-name"), document.querySelector("#hero-last-name")];
    const title = document.querySelector("#hero-title");
    const description = document.querySelector("#hero-description");
    const heroCursor = document.querySelector("#hero-cursor");
    if (!nameParts.every(Boolean) || !title || !description) return;
    const fullNames = nameParts.map(node => node.textContent.trim());
    if (reduced) {
      if (heroCursor) heroCursor.remove();
      title.classList.remove("hero-copy-pending");
      description.classList.remove("hero-copy-pending");
      title.classList.add("hero-copy-ready");
      description.classList.add("hero-copy-ready");
      return;
    }
    if (heroCursor) heroCursor.hidden = false;
    nameParts.forEach(node => { node.textContent = ""; });
    title.classList.remove("hero-copy-ready");
    description.classList.remove("hero-copy-ready");
    title.classList.add("hero-copy-pending");
    description.classList.add("hero-copy-pending");
    let partIndex = 0;
    const schedule = (callback, delay) => {
      const timer = window.setTimeout(() => {
        if (currentRun === heroTypingRun) callback();
      }, delay);
      heroTypingTimers.push(timer);
    };
    const typeNextName = () => {
      if (currentRun !== heroTypingRun) return;
      if (partIndex >= nameParts.length) {
        title.classList.remove("hero-copy-pending");
        title.classList.add("hero-copy-ready");
        schedule(() => {
          description.classList.remove("hero-copy-pending");
          description.classList.add("hero-copy-ready");
        }, 650);
        return;
      }
      const node = nameParts[partIndex];
      const text = fullNames[partIndex++];
      if (heroCursor) node.parentElement.append(heroCursor);
      let charIndex = 0;
      const typeCharacter = () => {
        if (currentRun !== heroTypingRun) return;
        node.textContent = text.slice(0, ++charIndex);
        if (charIndex < text.length) schedule(typeCharacter, 105);
        else schedule(typeNextName, 420);
      };
      typeCharacter();
    };
    typeNextName();
  }

  runHeroTyping();
})();
