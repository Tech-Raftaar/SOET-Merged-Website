const intro = document.getElementById("intro");
const enterBtn = document.getElementById("enterBtn");
const introVideo = document.getElementById("introVideo");

function enterSite() {
  if (!intro || intro.classList.contains("hide")) return;
  intro.classList.add("hide");
  document.body.classList.remove("intro-open");
  window.setTimeout(() => {
    intro.style.display = "none";
    if (introVideo) introVideo.pause();
  }, 850);
}

if (intro) {
  document.body.classList.add("intro-open");
  enterBtn?.addEventListener("click", enterSite);

  window.addEventListener("keydown", (e) => {
    if (intro.style.display !== "none" && !intro.classList.contains("hide")) {
      if (["Escape", "ArrowDown", "PageDown"].includes(e.key)) {
        e.preventDefault();
        enterSite();
      }
    }
  });
}

if (introVideo) {
  introVideo.loop = false;
  introVideo.addEventListener("ended", enterSite);
  introVideo.addEventListener("timeupdate", () => {
    if (introVideo.duration && introVideo.currentTime >= introVideo.duration - 0.2) {
      enterSite();
    }
  });
}

const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");
menuToggle?.addEventListener("click", () => {
  const open = navLinks.classList.toggle("open");
  menuToggle.setAttribute("aria-expanded", String(open));
});
navLinks?.querySelectorAll("a").forEach(a => a.addEventListener("click", () => {
  navLinks.classList.remove("open");
  menuToggle?.setAttribute("aria-expanded", "false");
}));

const backTop = document.getElementById("backTop");
window.addEventListener("scroll", () => backTop?.classList.toggle("show", window.scrollY > 500));
backTop?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

const navItems = [...(navLinks?.querySelectorAll('a[href^="#"]') || [])];
navItems.forEach(link => link.addEventListener("click", event => {
  const id = link.getAttribute("href").slice(1);
  const target = document.getElementById(id);
  if (!target) return;
  event.preventDefault();
  target.scrollIntoView({
    behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
    block: "start"
  });
  history.replaceState(null, "", "#" + id);
  navItems.forEach(item => item.classList.toggle("active", item === link));
  navLinks?.classList.remove("open");
  menuToggle?.setAttribute("aria-expanded", "false");
}));

// Lightweight scroll-spy on the homepage
if (navItems.length && "IntersectionObserver" in window) {
  const sections = navItems
    .map(a => document.getElementById(a.getAttribute("href").slice(1)))
    .filter(Boolean);
  const spy = new IntersectionObserver((entries) => {
    const visible = entries
      .filter(e => e.isIntersecting)
      .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
    if (!visible) return;
    const activeId = "#" + visible.target.id;
    navItems.forEach(a => a.classList.toggle("active", a.getAttribute("href") === activeId));
  }, { rootMargin: "-25% 0px -55% 0px", threshold: [0.1, 0.35, 0.6] });
  sections.forEach(sec => spy.observe(sec));
}

// Faculty live search & specialization filter (works with YUG flip cards)
const search = document.getElementById("facultySearch");
const filter = document.getElementById("facultyFilter");
const facultyCards = [...document.querySelectorAll("#facultyGrid .flip-card, .faculty-card")];
const emptyMsg = document.getElementById("facultyEmptyMsg");
function filterFaculty() {
  const q = (search?.value || "").trim().toLowerCase();
  const spec = (filter?.value || "all").toLowerCase();
  let shown = 0;
  facultyCards.forEach(card => {
    const cardSpec = (card.dataset.specialization || "").toLowerCase();
    const matches = card.textContent.toLowerCase().includes(q) && (spec === "all" || cardSpec.includes(spec));
    card.hidden = !matches;
    if (matches) shown += 1;
  });
  if (emptyMsg) emptyMsg.classList.toggle("hidden", shown > 0);
}
search?.addEventListener("input", filterFaculty);
filter?.addEventListener("change", filterFaculty);

// Department Highlights carousel dots (from YUG)
const hTrack = document.getElementById("highlights-track");
const hDots = [...document.querySelectorAll(".highlight-dot")];
const hCards = [...document.querySelectorAll(".highlight-card")];
if (hTrack && hDots.length && hCards.length) {
  function setActiveDot(idx) {
    hDots.forEach((dot, i) => {
      if (i === idx) {
        dot.classList.add("w-6", "bg-gold");
        dot.classList.remove("w-2.5", "bg-slate-300");
      } else {
        dot.classList.remove("w-6", "bg-gold");
        dot.classList.add("w-2.5", "bg-slate-300");
      }
    });
  }
  hDots.forEach((dot) => {
    dot.addEventListener("click", () => {
      const idx = parseInt(dot.dataset.index, 10);
      if (hCards[idx]) {
        hTrack.scrollTo({ left: hCards[idx].offsetLeft - hTrack.offsetLeft, behavior: "smooth" });
        setActiveDot(idx);
      }
    });
  });
  hTrack.addEventListener("scroll", () => {
    const cardWidth = hCards[0].offsetWidth + 24;
    const activeIdx = Math.min(hCards.length - 1, Math.max(0, Math.round(hTrack.scrollLeft / cardWidth)));
    setActiveDot(activeIdx);
  });
}

const year = document.getElementById("year");
if (year) year.textContent = new Date().getFullYear();

const revealTargets = document.querySelectorAll(".section-heading,.about-layout,.info-card,.program-card,.resource,.news-card,.committee-card-link,.stat-card");
if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
  revealTargets.forEach(el => el.classList.add("reveal-ready"));
  const revealObserver = new IntersectionObserver(items => items.forEach(item => {
    if (item.isIntersecting) { item.target.classList.add("revealed"); revealObserver.unobserve(item.target); }
  }), { threshold: 0.08 });
  revealTargets.forEach(el => revealObserver.observe(el));
} else {
  revealTargets.forEach(el => el.classList.add("revealed"));
}
