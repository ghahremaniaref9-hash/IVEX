import "./style.css";
import "./form";
import "./works";

// Motion for the whole site: sections rise into view, numbers count up, the about
// statement lights word by word, service cards follow the pointer and the hero art
// leans with it, the motto turns inside the ball. Everything settles to its final
// state with reduced motion.

const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const finePointer = window.matchMedia("(pointer: fine)").matches;
const canObserve = "IntersectionObserver" in window;

// Rise into view once.
const revealables = document.querySelectorAll<HTMLElement>("[data-reveal]");
if (canObserve && !reduceMotion) {
  const seen = new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (!e.isIntersecting) return;
        e.target.classList.add("is-in");
        seen.unobserve(e.target);
      }),
    { rootMargin: "0px 0px -6% 0px", threshold: 0.1 },
  );
  revealables.forEach((el) => seen.observe(el));
} else {
  revealables.forEach((el) => el.classList.add("is-in"));
}

// Stats count up from zero the first time they are seen.
if (canObserve && !reduceMotion) {
  document.querySelectorAll<HTMLElement>("[data-count]").forEach((el) => {
    const target = Number(el.dataset.count);
    if (!Number.isFinite(target)) return;
    el.textContent = "0";
    const watch = new IntersectionObserver(
      ([entry]) => {
        if (!entry.isIntersecting) return;
        watch.disconnect();
        const start = performance.now();
        const tick = (now: number) => {
          const t = Math.min(1, (now - start) / 1500);
          el.textContent = String(Math.round(target * (1 - Math.pow(1 - t, 3))));
          if (t < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      },
      { threshold: 0.6 },
    );
    watch.observe(el);
  });
}

// The about statement: words light up as it scrolls through the screen.
const statement = document.querySelector<HTMLElement>("[data-words]");
if (statement && !reduceMotion) {
  const words = (statement.textContent ?? "").trim().split(/\s+/);
  statement.textContent = "";
  const spans = words.map((w, i) => {
    const span = document.createElement("span");
    span.className = i < 2 ? "ivx-word is-accent" : "ivx-word";
    span.textContent = w;
    statement.append(span, i < words.length - 1 ? " " : "");
    return span;
  });
  let queued = false;
  const light = () => {
    queued = false;
    const r = statement.getBoundingClientRect();
    const vh = window.innerHeight;
    const progress = Math.min(1, Math.max(0, (vh * 0.9 - r.top) / (r.height + vh * 0.4)));
    const lit = Math.round(progress * spans.length);
    spans.forEach((s, i) => s.classList.toggle("is-lit", i < lit));
  };
  window.addEventListener("scroll", () => {
    if (!queued) {
      queued = true;
      requestAnimationFrame(light);
    }
  }, { passive: true });
  light();
}

// Service cards: a soft light follows the pointer.
if (finePointer) {
  document.querySelectorAll<HTMLElement>("[data-spot]").forEach((el) =>
    el.addEventListener("pointermove", (e) => {
      const r = el.getBoundingClientRect();
      el.style.setProperty("--mx", `${e.clientX - r.left}px`);
      el.style.setProperty("--my", `${e.clientY - r.top}px`);
    }),
  );
}

// Home hero art leans towards the pointer, each layer by its own depth.
const stage = document.querySelector<HTMLElement>("[data-stage]");
if (stage && finePointer && !reduceMotion) {
  let tx = 0;
  let ty = 0;
  let x = 0;
  let y = 0;
  let frame = 0;
  const step = () => {
    x += (tx - x) * 0.08;
    y += (ty - y) * 0.08;
    stage.style.setProperty("--px", x.toFixed(3));
    stage.style.setProperty("--py", y.toFixed(3));
    frame = Math.abs(tx - x) + Math.abs(ty - y) > 0.002 ? requestAnimationFrame(step) : 0;
  };
  window.addEventListener("pointermove", (e) => {
    tx = (e.clientX / window.innerWidth - 0.5) * 2;
    ty = (e.clientY / window.innerHeight - 0.5) * 2;
    if (!frame) frame = requestAnimationFrame(step);
  }, { passive: true });
}

// Hero video: plays only while on screen, and stays on its poster with reduced motion.
const heroVideo = document.querySelector<HTMLVideoElement>("[data-hero-video]");
if (heroVideo) {
  if (reduceMotion) {
    heroVideo.removeAttribute("autoplay");
    heroVideo.pause();
  } else if (canObserve) {
    new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) heroVideo.play().catch(() => undefined);
      else heroVideo.pause();
    }).observe(heroVideo);
  }
}

// The menu box gains the X mark once the logo row has scrolled away.
const top = document.querySelector<HTMLElement>("[data-top]");
const menu = document.querySelector<HTMLElement>("[data-menu]");
if (top && menu && canObserve) {
  new IntersectionObserver(([entry]) => menu.classList.toggle("is-stuck", !entry.isIntersecting)).observe(top);
}

// WhatsApp within reach once the hero has scrolled away.
const floatWa = document.querySelector<HTMLElement>("[data-float-wa]");
if (floatWa) {
  const sync = () => floatWa.classList.toggle("is-on", window.scrollY > window.innerHeight * 0.6);
  window.addEventListener("scroll", sync, { passive: true });
  sync();
}

// The turning ball: each letter of the motto is stood on a ring inside the ball, so the
// words run round it, wide at the front and narrowing towards the rim. Letter widths
// are measured once at 100px; the ring is then sized to the ball and re-sized with it.
const orb = document.querySelector<HTMLElement>("[data-orb]");
if (orb && !reduceMotion && "ResizeObserver" in window) {
  document.fonts.ready.then(() => buildOrb(orb));
}

function buildOrb(orb: HTMLElement) {
  const ball = orb.querySelector<HTMLElement>(".ivx-orb__ball");
  if (!ball) return;
  const scene = document.createElement("div");
  scene.className = "ivx-orb__scene is-measuring";
  scene.setAttribute("aria-hidden", "true");
  const ring = document.createElement("div");
  ring.className = "ivx-orb__ring";
  scene.append(ring);

  const add = (text: string, cls = "") => {
    const span = document.createElement("span");
    span.className = `ivx-orb__ch${cls ? ` ${cls}` : ""}`;
    span.textContent = text;
    ring.append(span);
  };
  for (const part of (orb.dataset.orb ?? "").split("|").filter(Boolean)) {
    const lime = part.startsWith("*");
    for (const ch of lime ? part.slice(1) : part) add(ch, lime ? "is-lime" : "");
    add(" ");
    add("•", "is-dot");
    add(" ");
  }
  ball.append(scene);

  const spans = [...ring.children] as HTMLElement[];
  const widths = spans.map((s) => s.getBoundingClientRect().width);
  const total = widths.reduce((a, b) => a + b, 0);
  scene.classList.remove("is-measuring");
  if (!total) return scene.remove();

  const layout = () => {
    const radius = ball.clientWidth * 0.47;
    const size = (100 * 2 * Math.PI * radius) / total;
    scene.style.fontSize = `${size}px`;
    scene.style.perspective = `${radius * 3.6}px`;
    let run = 0;
    spans.forEach((span, i) => {
      const w = (widths[i] * size) / 100;
      const angle = ((run + widths[i] / 2) / total) * 360;
      run += widths[i];
      span.style.width = `${w}px`;
      span.style.marginLeft = `${-w / 2}px`;
      span.style.transform = `rotateY(${angle.toFixed(2)}deg) translateZ(${radius.toFixed(1)}px)`;
    });
  };
  layout();
  new ResizeObserver(layout).observe(ball);
  orb.classList.add("is-ring");

  // Rest while off screen.
  if (canObserve) {
    new IntersectionObserver(([entry]) => orb.classList.toggle("is-paused", !entry.isIntersecting)).observe(orb);
  }
}
