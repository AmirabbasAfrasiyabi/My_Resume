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
  const selectedLabel = document.querySelector("#selected-track-label");
  const trackButtons = [...document.querySelectorAll("[data-select-track]")];
  const setTrack = track => {
    document.body.dataset.track = track;
    document.querySelectorAll("[data-track-panel]").forEach(panel => { panel.hidden = panel.dataset.trackPanel !== track; });
    const englishTrack = track === "backend" ? "Backend Developer" : "Mechanical Engineer";
    const persianTrack = track === "backend" ? "توسعه‌دهندهٔ بک‌اند" : "مهندس مکانیک";
    selectedLabel.textContent = fa ? persianTrack : englishTrack;
    switchButton.setAttribute("aria-label", fa ? `رزومهٔ انتخاب‌شده: ${persianTrack}` : `Selected resume: ${englishTrack}`);
    trackButtons.forEach(button => {
      const active = button.dataset.selectTrack === track;
      button.setAttribute("aria-pressed", String(active));
      button.querySelector("i").textContent = active ? "✓" : "";
    });
    const title = track === "backend" ? (fa ? "توسعه‌دهندهٔ بک‌اند" : "Backend Developer") : (fa ? "مهندس مکانیک" : "Mechanical Engineer");
    document.title = fa ? `امیرعباس افراسیابی | ${title}` : `Amirabbas Afrasiabi | ${title}`;
    const description = document.querySelector('meta[name="description"]');
    if (description) description.content = fa ? `رزومهٔ ${title} امیرعباس افراسیابی` : `${title} resume of Amirabbas Afrasiabi`;
    options.hidden = true;
    switchButton.setAttribute("aria-expanded", "false");
  };
  switchButton.addEventListener("click", () => {
    const willOpen = options.hidden;
    options.hidden = !willOpen;
    switchButton.setAttribute("aria-expanded", String(willOpen));
  });
  trackButtons.forEach(button => button.addEventListener("click", () => setTrack(button.dataset.selectTrack)));
  document.addEventListener("pointerdown", event => {
    if (selector && !selector.contains(event.target) && !options.hidden) {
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
  setTrack(document.body.dataset.track || "backend");

  const sections = [...document.querySelectorAll("main section[id]")];
  const navLinks = [...document.querySelectorAll('.main-nav a[href^="#"]')];
  if ("IntersectionObserver" in window && navLinks.length) {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) navLinks.forEach(link => link.classList.toggle("active", link.hash === `#${entry.target.id}`));
    }), { rootMargin: "-25% 0px -65% 0px" });
    sections.forEach(section => observer.observe(section));
  }

  const fullName = document.querySelector("#full-name");
  if (fullName) {
    const pieces = [
      [document.querySelector("#first-name"), fa ? "امیرعباس" : "Amirabbas"],
      [document.querySelector("#last-name"), fa ? "افراسیابی" : "Afrasiabi"],
      [document.querySelector("#role-one"), fa ? "توسعه‌دهندهٔ بک‌اند" : "Backend Developer"],
      [document.querySelector("#role-two"), fa ? "مهندس مکانیک" : "Mechanical Engineer"]
    ];
    fullName.setAttribute("aria-label", fa ? "امیرعباس افراسیابی، توسعه‌دهندهٔ بک‌اند و مهندس مکانیک" : "Amirabbas Afrasiabi, Backend Developer and Mechanical Engineer");
    document.querySelector(".role-line").setAttribute("aria-label", fa ? "توسعه‌دهندهٔ بک‌اند / مهندس مکانیک" : "Backend Developer / Mechanical Engineer");
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduced) {
      pieces.forEach(([node, text]) => { node.textContent = text; node.setAttribute("aria-label", text); });
      document.querySelector(".intro").classList.add("intro-ready");
      document.querySelectorAll(".cursor").forEach(cursor => cursor.classList.add("cursor-ready"));
    } else {
      pieces.forEach(([node]) => { node.textContent = ""; });
      document.querySelector(".intro").classList.remove("intro-ready");
      let pieceIndex = 0;
      const typePiece = () => {
        if (pieceIndex >= pieces.length) {
          document.querySelector(".intro").classList.add("intro-ready");
          document.querySelectorAll(".cursor").forEach(cursor => cursor.classList.add("cursor-ready"));
          return;
        }
        const [node, text] = pieces[pieceIndex++];
        if (node.id === "role-one") {
          document.querySelector(".name-reserve .cursor").style.opacity = "0";
          document.querySelector(".role-cursor").style.opacity = "1";
        }
        node.setAttribute("aria-label", text);
        let index = 0;
        const next = () => {
          node.textContent = text.slice(0, ++index);
          if (index < text.length) window.setTimeout(next, 58);
          else window.setTimeout(typePiece, 250);
        };
        window.setTimeout(next, 58);
      };
      typePiece();
    }
  }

  const art = document.querySelector("#hero-art");
  if (art && !window.matchMedia("(prefers-reduced-motion: reduce)").matches && !matchMedia("(max-width: 700px)").matches) {
    art.addEventListener("pointermove", event => {
      const rect = art.getBoundingClientRect();
      const x = (event.clientX - rect.left) / rect.width - .5;
      const y = (event.clientY - rect.top) / rect.height - .5;
      art.style.setProperty("--px", `${x * 3}px`);
      art.style.setProperty("--py", `${y * 3}px`);
    });
    art.addEventListener("pointerleave", () => { art.style.setProperty("--px", "0px"); art.style.setProperty("--py", "0px"); });
  }
})();
