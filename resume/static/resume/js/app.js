(() => {
  let languageKey = window.PORTFOLIO_LANG === "fa" ? "fa" : "en";
  const translate = root => root.querySelectorAll("[data-en][data-fa]").forEach(node => { node.innerHTML = node.dataset[languageKey]; });
  translate(document);

  const applyDocumentLanguage = (lang, dir) => {
    languageKey = lang === "fa" ? "fa" : "en";
    window.PORTFOLIO_LANG = languageKey;
    document.documentElement.lang = languageKey;
    document.documentElement.dir = dir || (languageKey === "fa" ? "rtl" : "ltr");
    if (document.body) {
      document.body.dir = document.documentElement.dir;
    }
  };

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

  const runBrandIntro = () => new Promise(resolve => {
    const root = document.documentElement;
    const overlay = document.querySelector(".site-intro-logo");
    const overlayImage = overlay?.querySelector("img");
    if (reduced || !overlay || !overlayImage) {
      root.classList.remove("intro-pending");
      overlay?.remove();
      resolve();
      return;
    }
    window.requestAnimationFrame(() => root.classList.add("intro-logo-visible"));
    const pageLoaded = document.readyState === "complete"
      ? Promise.resolve()
      : new Promise(done => window.addEventListener("load", done, { once: true }));
    const fontsReady = document.fonts ? document.fonts.ready : Promise.resolve();
    const logoReady = overlayImage.decode ? overlayImage.decode().catch(() => undefined) : Promise.resolve();
    const minimumTime = new Promise(done => window.setTimeout(done, 1400));
    const maximumTime = new Promise(done => window.setTimeout(done, 5000));
    Promise.race([Promise.all([pageLoaded, fontsReady, logoReady, minimumTime]), maximumTime]).then(() => {
      root.classList.add("intro-leaving");
      resolve();
      window.setTimeout(() => {
        root.classList.add("intro-finished");
        root.classList.remove("intro-pending", "intro-logo-visible", "intro-leaving");
        overlay.remove();
      }, 1100);
    });
  });

  const siteReady = runBrandIntro();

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

  /* ScrollReveal-style targets (themewagon/ethan pattern).
     Prefer leaf blocks so parent+child don't double-animate. */
  const revealSelector = [
    ".section-head",
    ".switcher-intro",
    ".resume-card",
    ".about-intro",
    ".section-richtext",
    ".about-panel:not(:has(.about-intro)):not(:has(.section-richtext))",
    ".timeline-item",
    ".skill-tile",
    ".contact-card",
    "article.section-placeholder"
  ].join(",");

  const initializeSections = () => {
    if (sectionObserver) sectionObserver.disconnect();
    sections = [...document.querySelectorAll("main section[id]")];
    navLinks = [...document.querySelectorAll('.main-nav a[href^="#"]')];
    activeSectionId = "";
    if ("IntersectionObserver" in window) {
      sectionObserver = new IntersectionObserver(syncActiveSection, { rootMargin: "-28% 0px -42% 0px", threshold: [0, 0.05, 0.2, 0.5] });
      sections.forEach(section => sectionObserver.observe(section));
    }
    syncActiveSection();
  };

  const prepareReveal = () => {
    if (reduced || !("IntersectionObserver" in window)) return;
    document.querySelectorAll(revealSelector).forEach(node => {
      node.classList.add("reveal");
      node.classList.remove("is-revealed", "reveal-left");
      node.style.removeProperty("--reveal-delay");
    });
  };

  const playReveal = () => {
    if (revealObserver) revealObserver.disconnect();
    if (reduced || !("IntersectionObserver" in window)) return;

    let pending = [];
    let flushScheduled = false;
    const STAGGER_MS = 80;

    const flushStagger = () => {
      flushScheduled = false;
      const batch = pending
        .splice(0)
        .filter(el => el.isConnected && !el.classList.contains("is-revealed"))
        .sort((a, b) => a.getBoundingClientRect().top - b.getBoundingClientRect().top);
      batch.forEach((el, i) => {
        el.style.setProperty("--reveal-delay", `${i * STAGGER_MS}ms`);
        void el.offsetWidth;
        el.classList.add("is-revealed");
        if (revealObserver) revealObserver.unobserve(el);
      });
    };

    revealObserver = new IntersectionObserver(entries => {
      let added = false;
      for (let i = 0; i < entries.length; i++) {
        const entry = entries[i];
        if (!entry.isIntersecting) continue;
        const target = entry.target;
        if (target.classList.contains("is-revealed") || pending.includes(target)) continue;
        pending.push(target);
        added = true;
      }
      if (added && !flushScheduled) {
        flushScheduled = true;
        window.requestAnimationFrame(flushStagger);
      }
    }, {
      threshold: 0.22,
      rootMargin: "0px 0px -10% 0px"
    });

    document.querySelectorAll(".reveal:not(.is-revealed)").forEach(node => {
      revealObserver.observe(node);
    });
  };

  initializeSections();
  prepareReveal();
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
    document.body.dataset.track = nextDocument.body.dataset.track || currentTrack;
    document.title = nextDocument.title;
    const currentDescription = document.querySelector('meta[name="description"]');
    const nextDescription = nextDocument.querySelector('meta[name="description"]');
    if (currentDescription && nextDescription) currentDescription.content = nextDescription.content;

    const nextHtml = nextDocument.documentElement;
    applyDocumentLanguage(
      nextHtml.getAttribute("lang") || "en",
      nextHtml.getAttribute("dir") || "ltr"
    );

    const currentLanguageLink = document.querySelector(".topbar .lang");
    const nextLanguageLink = nextDocument.querySelector(".topbar .lang");
    if (currentLanguageLink && nextLanguageLink) {
      currentLanguageLink.href = nextLanguageLink.getAttribute("href") || currentLanguageLink.href;
      currentLanguageLink.innerHTML = nextLanguageLink.innerHTML;
    }

    const currentFooter = document.querySelector("footer");
    const nextFooter = nextDocument.querySelector("footer");
    if (currentFooter && nextFooter) currentFooter.replaceWith(nextFooter);

    if (addHistory) window.history.pushState({ resume: true }, "", url);
    translate(document);
    initializeSections();
    prepareReveal();
    playReveal();
    runHeroTyping();
    updateEngProgress();
    startSnakeAnimations();
    const switcher = document.querySelector(".resume-switcher-section");
    if (switcher) switcher.removeAttribute("aria-busy");
    return currentTrack !== document.body.dataset.track;
  };

  document.addEventListener("click", async event => {
    if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;

    const card = event.target.closest("[data-track-switch]");
    if (card) {
      event.preventDefault();
      if (card.getAttribute("aria-current") === "page") return;
      try {
        await replaceResumeContent(card.href, true);
      } catch (error) {
        window.location.assign(card.href);
      }
      return;
    }

    const langLink = event.target.closest("a.lang");
    if (langLink && langLink.href) {
      event.preventDefault();
      try {
        await replaceResumeContent(langLink.href, true);
      } catch (error) {
        window.location.assign(langLink.href);
      }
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

  /* Scroll-linked engineering align band (two rows, opposite directions) */
  let alignBandFrame = 0;
  const updateAlignBand = () => {
    alignBandFrame = 0;
    const band = document.querySelector(".align-band");
    if (!band || reduced) return;
    const trackA = band.querySelector(".align-band-track-a");
    const trackB = band.querySelector(".align-band-track-b");
    if (!trackA || !trackB) return;

    const cell = trackA.querySelector(".align-cell");
    const cellW = cell ? cell.offsetWidth : 0;
    if (cellW < 8) {
      trackA.style.transform = "translate3d(0,0,0)";
      trackB.style.transform = "translate3d(0,0,0)";
      return;
    }
    const gap = 8;
    const unit = cellW + gap;
    const rect = band.getBoundingClientRect();
    const viewH = window.innerHeight || 1;
    const raw = (viewH - rect.top) / (viewH + Math.max(rect.height, 1));
    const progress = Math.min(1, Math.max(0, raw));
    const travel = progress * unit * 2.5;
    /* initial shift left: viewport shows mid-strip so both edges stay filled */
    const baseShift = unit * 3;

    trackA.style.transform = "translate3d(" + (-(baseShift + travel)) + "px,0,0)";
    trackB.style.transform = "translate3d(" + (-(baseShift - travel)) + "px,0,0)";
  };

  const onAlignScroll = () => {
    if (alignBandFrame) return;
    alignBandFrame = window.requestAnimationFrame(updateAlignBand);
  };

  window.addEventListener("scroll", onAlignScroll, { passive: true });
  window.addEventListener("resize", onAlignScroll, { passive: true });
  updateAlignBand();

  /* ── Engineering header: scroll-driven gears / circuit ── */
  let engFrame = 0;
  const updateEngProgress = () => {
    engFrame = 0;
    const hero = document.getElementById("hero");
    if (!hero || reduced) {
      if (hero) hero.style.setProperty("--eng-progress", "0");
      return;
    }
    const rect = hero.getBoundingClientRect();
    const viewH = window.innerHeight || 1;
    /* Progress while hero is in / leaving the viewport (0 at top, grows with scroll) */
    const raw = (viewH * 0.55 - rect.top) / (viewH * 0.9 + Math.max(rect.height * 0.35, 1));
    const progress = Math.min(1.35, Math.max(0, raw)); /* allow a bit over 1 for extra rotation */
    hero.style.setProperty("--eng-progress", progress.toFixed(4));
  };
  const onEngScroll = () => {
    if (engFrame) return;
    engFrame = window.requestAnimationFrame(updateEngProgress);
  };
  window.addEventListener("scroll", onEngScroll, { passive: true });
  window.addEventListener("resize", onEngScroll, { passive: true });
  updateEngProgress();


  /* ── Software side: snake eats contribution cells, then refreshes ── */
  const SNAKE_COLORS = [0, 1, 2, 3, 4];
  let snakeTimers = [];
  let snakeRunning = false;

  const clearSnakeTimers = () => {
    snakeTimers.forEach(id => window.clearTimeout(id));
    snakeTimers = [];
    snakeRunning = false;
  };

  const randomLevel = () => {
    const r = Math.random();
    if (r < 0.28) return 0;
    if (r < 0.48) return 1;
    if (r < 0.68) return 2;
    if (r < 0.86) return 3;
    return 4;
  };

  const refillGrid = (cells, cols, rows) => {
    cells.forEach((cell, i) => {
      const c = i % cols;
      let level = randomLevel();
      if ((c === 1 || c === 2 || c === 3) && level === 0 && Math.random() < 0.35) {
        level = 1 + Math.floor(Math.random() * 3);
      }
      cell.dataset.level = String(level);
      cell.classList.remove("is-snake", "is-snake-head", "just-eaten");
    });
  };

  const runSnakeOnBoard = (board) => {
    const grid = board.querySelector(".gh-snake-grid");
    if (!grid) return;
    const cols = Number(grid.dataset.cols) || 5;
    const rows = Number(grid.dataset.rows) || 26;
    const cells = [...grid.querySelectorAll(".gh-cell")];
    if (cells.length !== cols * rows) return;

    const idx = (r, c) => r * cols + c;
    const inBounds = (r, c) => r >= 0 && r < rows && c >= 0 && c < cols;

    let snake = [{ r: 0, c: 0 }];
    let dir = { r: 1, c: 0 };
    let stepMs = 120;
    let eaten = 0;
    let steps = 0;
    const maxSteps = cols * rows * 3;

    const paint = () => {
      cells.forEach(cell => {
        cell.classList.remove("is-snake", "is-snake-head");
      });
      snake.forEach((seg, i) => {
        const el = cells[idx(seg.r, seg.c)];
        if (!el) return;
        if (i === snake.length - 1) el.classList.add("is-snake-head");
        else el.classList.add("is-snake");
      });
    };

    const foodLeft = () =>
      cells.some(cell => Number(cell.dataset.level) > 0 &&
        !cell.classList.contains("is-snake") &&
        !cell.classList.contains("is-snake-head"));

    const chooseDir = (head) => {
      const options = [
        { r: 1, c: 0 },
        { r: -1, c: 0 },
        { r: 0, c: 1 },
        { r: 0, c: -1 },
      ];
      // Prefer continuing forward, then toward food
      const scored = options
        .map(d => {
          const nr = head.r + d.r;
          const nc = head.c + d.c;
          if (!inBounds(nr, nc)) return null;
          // avoid self (except tail about to move)
          const hitBody = snake.slice(1).some(s => s.r === nr && s.c === nc);
          if (hitBody) return null;
          const cell = cells[idx(nr, nc)];
          const level = Number(cell.dataset.level) || 0;
          let score = level * 10;
          if (d.r === dir.r && d.c === dir.c) score += 3;
          // slight bias downward for vertical boards
          if (d.r === 1) score += 1;
          return { d, score, nr, nc, level };
        })
        .filter(Boolean)
        .sort((a, b) => b.score - a.score);
      if (!scored.length) return null;
      return scored[0];
    };

    const tick = () => {
      if (document.body.dataset.track !== "software") {
        clearSnakeTimers();
        return;
      }
      steps += 1;
      const head = snake[snake.length - 1];
      const next = chooseDir(head);
      if (!next || steps > maxSteps) {
        // refresh board and restart
        const t = window.setTimeout(() => {
          refillGrid(cells, cols, rows);
          snake = [{ r: 0, c: Math.floor(cols / 2) }];
          dir = { r: 1, c: 0 };
          eaten = 0;
          steps = 0;
          paint();
          const t2 = window.setTimeout(tick, 400);
          snakeTimers.push(t2);
        }, 500);
        snakeTimers.push(t);
        return;
      }
      dir = next.d;
      const nr = next.nr;
      const nc = next.nc;
      const cell = cells[idx(nr, nc)];
      const level = Number(cell.dataset.level) || 0;
      snake.push({ r: nr, c: nc });
      if (level > 0) {
        cell.dataset.level = "0";
        cell.classList.add("just-eaten");
        window.setTimeout(() => cell.classList.remove("just-eaten"), 150);
        eaten += 1;
        // grow: keep tail sometimes
        if (snake.length > 5 && Math.random() < 0.35) {
          snake.shift();
        }
        if (snake.length > 10) snake.shift();
      } else {
        snake.shift();
      }
      // cap length
      while (snake.length > 8) snake.shift();
      paint();

      if (!foodLeft()) {
        const t = window.setTimeout(() => {
          refillGrid(cells, cols, rows);
          snake = [{ r: 0, c: Math.floor(cols / 2) }];
          dir = { r: 1, c: 0 };
          steps = 0;
          paint();
          const t2 = window.setTimeout(tick, 450);
          snakeTimers.push(t2);
        }, 600);
        snakeTimers.push(t);
        return;
      }
      const t = window.setTimeout(tick, stepMs);
      snakeTimers.push(t);
    };

    paint();
    const t = window.setTimeout(tick, 350);
    snakeTimers.push(t);
  };

  const startSnakeAnimations = () => {
    clearSnakeTimers();
    if (reduced) return;
    if (document.body.dataset.track !== "software") return;
    document.querySelectorAll(".gh-snake-board").forEach(runSnakeOnBoard);
    snakeRunning = true;
  };


  siteReady.then(() => window.setTimeout(() => {
    playReveal();
    runHeroTyping();
    updateAlignBand();
    updateEngProgress();
    startSnakeAnimations();
  }, 350));
})();