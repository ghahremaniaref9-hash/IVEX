// Markup shared by every page: <head>, menu, footer, CTAs, the service cards and
// the "Sizi arayalım" form. Hand-written pages pull these in through
// <!--ivx:...--> placeholders (see vite.config.ts); generated pages call them directly.

import { LOGO_WHITE_D, LOGO_X_D } from "./art";
import { PLATFORMS, type Platform } from "./brands";
import { ADDRESS_HTML, CASES, EMAIL, FAQ, HERO_WORKS, INSTAGRAM, METHOD, REFERENCES, SERVICES, SITE_URL, STATS, WHATSAPP, WHY, servicePath, type Service, type Visual, type Work } from "./content";

export type NavKey = "home" | "hizmetler" | "calismalar" | "hakkimizda" | "iletisim";

const NAV: [NavKey, string, string][] = [
  ["hizmetler", "/hizmetler/", "Hizmetler"],
  ["calismalar", "/calismalar/", "Çalışmalar"],
  ["hakkimizda", "/hakkimizda/", "Hikayemiz"],
  ["iletisim", "/iletisim/", "İletişim"],
];

export const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export const waUrl = (text?: string) => `https://wa.me/${WHATSAPP}${text ? `?text=${encodeURIComponent(text)}` : ""}`;

export const serviceWaText = (s: Service) => `Merhaba, ${s.name} hakkında bilgi almak istiyorum.`;

export const logo = () =>
  `<svg class="ivx-logo" viewBox="0 0 644 208" role="img" aria-label="IVEX"><path class="ivx-logo__ink" fill-rule="evenodd" d="${LOGO_WHITE_D}"/><path class="ivx-logo__x" fill-rule="evenodd" d="${LOGO_X_D}"/></svg>`;

const logoX = () =>
  `<svg class="ivx-logo-x" viewBox="439 0 205 208" aria-hidden="true" focusable="false"><path class="ivx-logo__x" fill-rule="evenodd" d="${LOGO_X_D}"/></svg>`;

const icon = (d: string, cls = "", fill = false) =>
  `<svg class="${cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="${d}" ${fill ? 'fill="currentColor"' : 'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'}/></svg>`;

const ARROW = "M4 12h15m-6-6 6 6-6 6";
const HEART = "M12 20.3 4.6 13a4.7 4.7 0 0 1 6.6-6.6l.8.8.8-.8a4.7 4.7 0 0 1 6.6 6.6Z";
const USER_PLUS = "M15 19v-1a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v1M8.5 10.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7ZM19 8v6m3-3h-6";
const COMMENT = "M21 11.5a8.4 8.4 0 0 1-12.3 7.4L3 21l2.1-5.7A8.4 8.4 0 1 1 21 11.5Z";
const BAG = "M6 7h12l1 13H5L6 7Zm3 0V6a3 3 0 0 1 6 0v1";
const PLAY = "M8 5.5v13l10.5-6.5L8 5.5Z";
const SPARK = "M12 2.5 14 10l7.5 2-7.5 2-2 7.5-2-7.5-7.5-2L10 10l2-7.5Z";
const CURSOR = "M5 3.5 19 11l-6.2 1.6L10 19 5 3.5Z";

const WA_ICON = `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.03c-.24.68-1.42 1.31-1.96 1.36-.5.05-1.13.07-1.83-.11-.42-.13-.96-.31-1.65-.61-2.9-1.25-4.79-4.17-4.94-4.36-.14-.19-1.18-1.57-1.18-3s.75-2.13 1.02-2.42c.27-.29.58-.36.78-.36h.56c.18 0 .42-.07.66.5.24.58.82 2.01.89 2.16.07.14.12.31.02.5-.1.19-.14.31-.29.48-.14.17-.3.38-.43.51-.14.14-.29.3-.13.59.17.29.74 1.22 1.59 1.98 1.09.97 2.01 1.27 2.3 1.42.29.14.46.12.63-.07.17-.19.72-.84.91-1.13.19-.29.38-.24.65-.14.27.1 1.7.8 1.99.95.29.14.48.22.55.34.07.12.07.7-.17 1.38Z"/></svg>`;

const platformMark = (p: Platform) =>
  p.d ? `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="${p.d}"/></svg>` : "";
const platform = (name: string) => PLATFORMS.find((p) => p.name === name)!;

export type Meta = { title: string; description: string; path: string; jsonLd?: object };

export function head({ title, description, path, jsonLd }: Meta) {
  const url = `${SITE_URL}${path}`;
  const t = esc(title);
  const d = esc(description);
  return `<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>${t}</title>
    <meta name="description" content="${d}" />
    <meta name="theme-color" content="#030604" />
    <link rel="canonical" href="${url}" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="IVEX Medya" />
    <meta property="og:locale" content="tr_TR" />
    <meta property="og:url" content="${url}" />
    <meta property="og:title" content="${t}" />
    <meta property="og:description" content="${d}" />
    <meta property="og:image" content="${SITE_URL}/og.jpg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="IVEX: Kuruyoruz. Tanıtıyoruz. Büyütüyoruz." />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="${t}" />
    <meta name="twitter:description" content="${d}" />
    <meta name="twitter:image" content="${SITE_URL}/og.jpg" />
    <link rel="icon" href="/favicon.ico" sizes="48x48" />
    <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
    <link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32" />
    <link rel="icon" href="/favicon-16.png" type="image/png" sizes="16x16" />
    <link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180" />
    <link rel="manifest" href="/site.webmanifest" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Montserrat:wght@300..900&display=swap" />
    <script type="module" src="/src/main.ts"></script>${jsonLd ? `\n    <script type="application/ld+json">${JSON.stringify(jsonLd)}</script>` : ""}
  </head>`;
}

const navLinks = (active: NavKey) =>
  NAV.map(([key, href, label]) => `<a href="${href}"${key === active ? ' aria-current="page"' : ""}>${label}</a>`).join("");

/** Primary CTA: a dark pill with a lime arrow chip that fills the pill on hover. */
export function cta(label: string, href: string, size: "sm" | "md" | "lg" = "md", glyph = icon(ARROW)) {
  const external = href.startsWith("http");
  return `<a href="${esc(href)}"${external ? ' target="_blank" rel="noopener noreferrer"' : ""} class="ivx-cta ivx-cta--${size}"><span class="ivx-cta__chip" aria-hidden="true">${glyph}</span><span class="ivx-cta__label">${label}</span></a>`;
}

/** Secondary CTA: an outlined pill. */
export const ghost = (label: string, href: string, arrow = "↓") =>
  `<a href="${esc(href)}" class="ivx-ghost">${label} <span aria-hidden="true">${arrow}</span></a>`;

/** The logo row, then the menu in its own rounded box below it; the box sticks to the top on scroll. */
export function header(active: NavKey) {
  return `<a class="ivx-skip" href="#icerik">İçeriğe geç</a>
    <div class="ivx-bg" aria-hidden="true"><span class="ivx-bg__glow ivx-bg__glow--a"></span><span class="ivx-bg__glow ivx-bg__glow--b"></span><span class="ivx-bg__glow ivx-bg__glow--c"></span></div>
    <header class="ivx-top" data-top>
      <div class="ivx-wrap ivx-top__inner">
        <a class="ivx-top__side" href="${INSTAGRAM}" target="_blank" rel="noopener noreferrer">@ivex.tr</a>
        <a class="ivx-top__logo" href="/" aria-label="IVEX, ana sayfa">${logo()}</a>
        <div class="ivx-top__end">${cta("WhatsApp'tan Yaz", waUrl(), "sm", WA_ICON)}</div>
      </div>
    </header>
    <nav class="ivx-menu" aria-label="Ana menü" data-menu>
      <a class="ivx-menu__home" href="/" aria-hidden="true" tabindex="-1">${logoX()}</a>${navLinks(active)}
    </nav>
    <a href="${waUrl()}" target="_blank" rel="noopener noreferrer" class="ivx-float-wa" aria-label="WhatsApp'tan Yaz" data-float-wa>${WA_ICON}</a>`;
}

export function footer() {
  return `<footer class="ivx-footer">
      <div class="ivx-wrap">
        <p class="ivx-footer__motto" aria-hidden="true">Kuruyoruz. Tanıtıyoruz. <em>Büyütüyoruz.</em></p>
        <div class="ivx-footer__row">
          <a class="ivx-footer__logo" href="/" aria-label="IVEX, ana sayfa">${logo()}</a>
          <nav aria-label="Alt menü" class="ivx-footer__links">${navLinks("home")}<a href="${INSTAGRAM}" target="_blank" rel="noopener noreferrer">Instagram</a><a href="/kvkk/">KVKK</a></nav>
          <small>© 2027 IVEX Medya</small>
        </div>
      </div>
    </footer>`;
}

const IMG = "/img/calismalar";
const img = (w: Work, sizes: string, cls = "", eager = false) =>
  `<img${cls ? ` class="${cls}"` : ""} src="${IMG}/${w.file}-600.webp" srcset="${IMG}/${w.file}-600.webp 600w, ${IMG}/${w.file}-1080.webp 1080w" sizes="${sizes}" width="600" height="800" alt="${esc(w.alt)}"${eager ? "" : ' loading="lazy"'} decoding="async" />`;
const thumb = (file: string) => `<img src="${IMG}/${file}-600.webp" width="600" height="800" alt="" loading="lazy" decoding="async" />`;

/** Home hero art: three real pieces floating in front of a lime ring, with a few labels. */
export function heroStage() {
  const [left, mid, right] = HERO_WORKS;
  return `<div class="ivx-stage" data-stage>
            <span class="ivx-stage__ring" aria-hidden="true"></span>
            <figure class="ivx-stage__card ivx-stage__card--l"><div class="ivx-stage__float">${img(left, "(min-width: 960px) 16vw, 36vw", "", true)}</div></figure>
            <figure class="ivx-stage__card ivx-stage__card--r"><div class="ivx-stage__float">${img(right, "(min-width: 960px) 16vw, 36vw", "", true)}</div></figure>
            <figure class="ivx-stage__card ivx-stage__card--c"><div class="ivx-stage__float">
              <video data-hero-video autoplay muted loop playsinline preload="auto" poster="${IMG}/${mid.file}-600.webp" width="600" height="800" aria-label="${esc(mid.alt)}"><source src="${IMG}/${mid.file}-600.mp4" type="video/mp4" /></video>
            </div></figure>
            <span class="ivx-stage__chip ivx-stage__chip--1" aria-hidden="true">${platformMark(platform("Meta"))}Meta reklam</span>
            <span class="ivx-stage__chip ivx-stage__chip--2" aria-hidden="true">${platformMark(platform("Shopify"))}Shopify Partner</span>
            <span class="ivx-stage__chip ivx-stage__chip--3" aria-hidden="true"><strong>150+</strong>proje</span>
          </div>`;
}

/** Home hero: the platforms IVEX works on, drifting past (a static row with reduced motion). */
export function platformsStrip() {
  const one =
    PLATFORMS.map((p) => `<li class="ivx-plat">${platformMark(p)}<span>${p.name}</span></li>`).join("") +
    `<li class="ivx-plat ivx-plat--ivex">${logo().replace('role="img" aria-label="IVEX"', 'aria-hidden="true" focusable="false"')}<span class="sr-only">IVEX</span></li>`;
  return `<div class="ivx-platforms">
            <p class="ivx-platforms__title">Çalıştığımız platformlar</p>
            <div class="ivx-platforms__viewport">
              <div class="ivx-platforms__track">
                <ul class="ivx-platforms__list">${one}${one}</ul>
                <ul class="ivx-platforms__list" aria-hidden="true">${one}${one}</ul>
              </div>
            </div>
          </div>`;
}

/** 6 yıl tecrübe · 150+ proje · referanslar: numbers count up when they come into view. */
export function stats() {
  return `<ul class="ivx-stats">
            ${STATS.map((s, i) => `<li class="ivx-stat" data-reveal style="--i: ${i}">
              <strong><span data-count="${s.value}">${s.value}</span>${s.suffix ? `<span class="ivx-stat__unit">${s.suffix}</span>` : ""}</strong>
              <span class="ivx-stat__label">${s.label}</span>
            </li>`).join("\n            ")}
          </ul>`;
}

/** The turning ball: the motto runs round inside it while four arrows circle the rim.
 *  main.ts wraps the words on a turning ring; without it (or with reduced motion) the
 *  motto sits still in the middle. Parts marked with * are lime. */
const ORB_PARTS = ["Kuruyoruz", "Tanıtıyoruz", "*Büyütüyoruz", "Tüm işlemler tek ekipten"];
const ORB_ARC = "M152.9 32.2A86 86 0 0 1 185.8 94.0";

export function orb() {
  const arrows = [0, 90, 180, 270]
    .map((deg) => `<g transform="rotate(${deg} 100 100)"><path d="${ORB_ARC}" stroke="url(#ivx-orb-tail)" /><polygon points="186,112 178,95.5 186,100 194,95.5" /></g>`)
    .join("");
  return `<div class="ivx-orb" data-orb="${ORB_PARTS.join("|")}">
            <span class="ivx-orb__glow" aria-hidden="true"></span>
            <svg class="ivx-orb__arrows" viewBox="0 0 200 200" aria-hidden="true" focusable="false">
              <defs><linearGradient id="ivx-orb-tail" gradientUnits="userSpaceOnUse" x1="153" y1="32" x2="186" y2="94"><stop offset="0" stop-color="#daff2e" stop-opacity="0" /><stop offset="1" stop-color="#daff2e" /></linearGradient></defs>
              ${arrows}
            </svg>
            <div class="ivx-orb__ball">
              <p class="ivx-orb__text">Kuruyoruz.<br />Tanıtıyoruz.<br /><em>Büyütüyoruz.</em></p>
            </div>
          </div>`;
}

// Aperture blades for the content card: six strokes from the rim towards a small hexagon.
const APERTURE = Array.from({ length: 6 }, (_, k) => {
  const a = (k * Math.PI) / 3;
  const b = a + (2 * Math.PI) / 3;
  return `M${(40 * Math.cos(a)).toFixed(1)} ${(40 * Math.sin(a)).toFixed(1)}L${(14 * Math.cos(b)).toFixed(1)} ${(14 * Math.sin(b)).toFixed(1)}`;
}).join("");

/** Animated art at the top of each service card (styles in style.css, "Service art"). */
export function serviceArt(v: Visual) {
  switch (v) {
    case "social": {
      const tiles = ["mekan-sizin-profil", "minah-sari-ekose", "mutfella-post-et-sote", "minah-cizgili-polo", "mekan-sizin-meze-kadrosu", "mutfella-reel"].map(thumb).join("");
      return `<div class="art art--social" aria-hidden="true">
                <div class="art-phone"><div class="art-feed">${tiles}${tiles}</div></div>
                <span class="art-pop art-pop--1">${icon(HEART, "", true)}Beğeni</span>
                <span class="art-pop art-pop--2">${icon(USER_PLUS)}Yeni takipçi</span>
                <span class="art-pop art-pop--3">${icon(COMMENT)}Yorum</span>
              </div>`;
    }
    case "ads":
      return `<div class="art art--ads" aria-hidden="true">
                <svg class="art-chart" viewBox="0 0 300 150">
                  <defs><linearGradient id="art-ads-fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#daff2e" stop-opacity=".32" /><stop offset="1" stop-color="#daff2e" stop-opacity="0" /></linearGradient></defs>
                  <path class="art-chart__grid" d="M0 37.5H300M0 75H300M0 112.5H300" />
                  <path class="art-chart__area" d="M6 132 L46 116 L86 122 L126 92 L166 98 L206 64 L246 52 L288 22 L288 150 L6 150Z" fill="url(#art-ads-fill)" />
                  <path class="art-chart__line" pathLength="1" d="M6 132 L46 116 L86 122 L126 92 L166 98 L206 64 L246 52 L288 22" />
                  <circle class="art-chart__dot" cx="288" cy="22" r="5" />
                </svg>
                <div class="art-tags"><span>${platformMark(platform("Meta"))}Meta</span><span>${platformMark(platform("Google"))}Google</span><span>TikTok</span></div>
              </div>`;
    case "ai":
      return `<div class="art art--ai" aria-hidden="true">
                <div class="art-prompt">${icon(SPARK, "art-spark", true)}<span class="art-type">Ürün açıklaması yaz…</span></div>
                <div class="art-out"><i></i><i></i><i></i></div>
                <div class="art-tags"><span>ChatGPT</span><span>${platformMark(platform("Claude"))}Claude</span></div>
              </div>`;
    case "shop": {
      const products = ["minah-sari-ekose", "minah-cizgili-polo", "mutfella-post-et-sote"]
        .map((f, i) => `<figure style="--i: ${i}">${thumb(f)}<figcaption><i></i><i></i></figcaption></figure>`)
        .join("");
      return `<div class="art art--shop" aria-hidden="true">
                <div class="art-store">
                  <div class="art-store__bar"><i></i><i></i><i></i><span>magazaniz.com</span><b class="art-cart">${icon(BAG)}<em>+1</em></b></div>
                  <div class="art-store__grid">${products}</div>
                </div>
                <span class="art-badge">${platformMark(platform("Shopify"))}Shopify Partner</span>
              </div>`;
    }
    case "content":
      return `<div class="art art--content" aria-hidden="true">
                <svg class="art-aperture" viewBox="-50 -50 100 100"><circle r="44" /><circle r="40" /><path d="${APERTURE}" /></svg>
                <span class="art-rec"><i></i>REC</span>
                <span class="art-frame"></span>
              </div>`;
    case "video":
      return `<div class="art art--video" aria-hidden="true">
                <div class="art-reel">
                  ${icon(PLAY, "art-play", true)}
                  <div class="art-eq"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
                  <div class="art-progress"><i></i></div>
                </div>
                <div class="art-tags"><span>Reels</span><span>TikTok</span></div>
              </div>`;
    case "web":
      return `<div class="art art--web" aria-hidden="true">
                <div class="art-browser">
                  <div class="art-browser__bar"><i></i><i></i><i></i></div>
                  <div class="art-browser__body"><b></b><b></b><b></b><span class="art-btn"></span></div>
                </div>
                ${icon(CURSOR, "art-cursor", true)}
              </div>`;
    case "strategy":
      return `<div class="art art--strategy" aria-hidden="true">
                <div class="art-radar"><i class="art-radar__sweep"></i><b style="--x: 64%; --y: 30%; --d: 0.6s"></b><b style="--x: 30%; --y: 40%; --d: 1.8s"></b><b style="--x: 58%; --y: 70%; --d: 3s"></b></div>
              </div>`;
    case "influencer":
      return `<div class="art art--influencer" aria-hidden="true">
                <div class="art-orbit">
                  <span class="art-orbit__core">${logoX()}</span>
                  <div class="art-orbit__ring">${[0, 1, 2, 3, 4].map((k) => `<i style="--k: ${k}">${icon(USER_PLUS)}</i>`).join("")}</div>
                </div>
              </div>`;
  }
}

/** The services grid: animated cards linking to each service page, closed by a WhatsApp card. */
export function serviceBento(services: Service[] = SERVICES) {
  const cards = services
    .map((s, i) => {
      const n = String(SERVICES.indexOf(s) + 1).padStart(2, "0");
      return `<li class="ivx-svc-card${s.wide ? " ivx-svc-card--wide" : ""}" data-reveal style="--i: ${i % 4}">
              <a class="ivx-svc-card__link" href="${servicePath(s)}" data-spot>
                <div class="ivx-svc-card__art">${serviceArt(s.visual)}</div>
                <div class="ivx-svc-card__body">
                  <span class="ivx-svc-card__n">${n}</span>
                  <h3 class="ivx-svc-card__name">${s.name}</h3>
                  <p class="ivx-svc-card__desc">${s.short}</p>
                </div>
                <span class="ivx-svc-card__go" aria-hidden="true">${icon(ARROW)}</span>
              </a>
            </li>`;
    })
    .join("\n            ");
  return `<ul class="ivx-bento">
            ${cards}
            <li class="ivx-svc-card ivx-svc-card--cta" data-reveal style="--i: 3">
              <a class="ivx-svc-card__link" href="${waUrl("Merhaba, markam için hangi hizmetin uygun olduğunu konuşmak istiyorum.")}" target="_blank" rel="noopener noreferrer">
                <span class="ivx-svc-card__wa">${WA_ICON}</span>
                <div class="ivx-svc-card__body">
                  <h3 class="ivx-svc-card__name">Hangisi size uygun?</h3>
                  <p class="ivx-svc-card__desc">WhatsApp'tan yazın, birlikte karar verelim.</p>
                </div>
                <span class="ivx-svc-card__go" aria-hidden="true">${icon(ARROW)}</span>
              </a>
            </li>
          </ul>`;
}

/** A compact list of service links (the other services on a service page). */
export function serviceLinks(services: Service[]) {
  return `<ul class="ivx-svc-links">
            ${services.map((s) => `<li><a href="${servicePath(s)}"><span>${String(SERVICES.indexOf(s) + 1).padStart(2, "0")}</span>${s.name}<span aria-hidden="true">→</span></a></li>`).join("\n            ")}
          </ul>`;
}

/** WhatsApp, e-mail, address and Instagram, side by side. */
export function contactGrid() {
  return `<div class="ivx-contact__grid">
            <div class="ivx-contact__cell ivx-contact__cell--wa">
              <span class="ivx-cap">WhatsApp</span>
              ${cta("WhatsApp'tan Yaz", waUrl(), "lg")}
            </div>
            <div class="ivx-contact__cell">
              <span class="ivx-cap">E-posta</span>
              <a href="mailto:${EMAIL}" class="ivx-viewfinder"><span class="ivx-viewfinder__c ivx-viewfinder__c--tl" aria-hidden="true"></span><span class="ivx-viewfinder__c ivx-viewfinder__c--tr" aria-hidden="true"></span><span class="ivx-viewfinder__c ivx-viewfinder__c--bl" aria-hidden="true"></span><span class="ivx-viewfinder__c ivx-viewfinder__c--br" aria-hidden="true"></span>${EMAIL}</a>
            </div>
            <div class="ivx-contact__cell">
              <span class="ivx-cap">Adres</span>
              <address>${ADDRESS_HTML}</address>
            </div>
            <div class="ivx-contact__cell ivx-contact__cell--ig">
              <a href="${INSTAGRAM}" target="_blank" rel="noopener noreferrer" class="ivx-igbadge" aria-label="Instagram: @ivex.tr">
                <svg class="ivx-igbadge__ring" viewBox="0 0 100 100" aria-hidden="true" focusable="false">
                  <defs><path id="ivx-ig-ring" d="M50,50 m-38,0 a38,38 0 1,1 76,0 a38,38 0 1,1 -76,0" /></defs>
                  <text><textPath href="#ivx-ig-ring" textLength="236" lengthAdjust="spacing">@ivex.tr • Instagram • @ivex.tr • Instagram • </textPath></text>
                </svg>
                <span class="ivx-igbadge__core" aria-hidden="true">${logoX()}</span>
              </a>
            </div>
          </div>`;
}

/** "Sizi arayalım": validated in the page, then sent to IVEX as a WhatsApp message (see form.ts). */
export function applyForm() {
  return `<div class="ivx-apply__panel">
              <form name="basvuru" class="ivx-form" data-ivx-form novalidate>
                <div class="ivx-form__grid">
                    <div class="ivx-field">
                      <label for="f-ad">Ad</label>
                      <input id="f-ad" name="ad" type="text" autocomplete="given-name" required aria-describedby="f-ad-err" />
                      <p class="ivx-field__err" id="f-ad-err"></p>
                    </div>
                    <div class="ivx-field">
                      <label for="f-soyad">Soyad</label>
                      <input id="f-soyad" name="soyad" type="text" autocomplete="family-name" required aria-describedby="f-soyad-err" />
                      <p class="ivx-field__err" id="f-soyad-err"></p>
                    </div>
                    <div class="ivx-field">
                      <label for="f-telefon">Telefon</label>
                      <input id="f-telefon" name="telefon" type="tel" autocomplete="tel" required aria-describedby="f-telefon-err" inputmode="tel" placeholder="0 5xx xxx xx xx" />
                      <p class="ivx-field__err" id="f-telefon-err"></p>
                    </div>
                    <div class="ivx-field">
                      <label for="f-eposta">E-posta</label>
                      <input id="f-eposta" name="eposta" type="email" autocomplete="email" required aria-describedby="f-eposta-err" inputmode="email" placeholder="ornek@mail.com" />
                      <p class="ivx-field__err" id="f-eposta-err"></p>
                    </div>
                </div>
                <div class="ivx-consent">
                  <input id="f-onay" name="onay" type="checkbox" value="evet" required aria-describedby="f-onay-err" />
                  <label for="f-onay">Bilgilerimin benimle iletişime geçilmesi amacıyla kullanılmasını ve bu amaçla WhatsApp üzerinden IVEX’e iletilmesini kabul ediyorum. <a href="/kvkk/" target="_blank" rel="noopener">KVKK Aydınlatma Metni</a></label>
                  <p class="ivx-field__err" id="f-onay-err"></p>
                </div>
                <button type="submit" class="ivx-submit"><span class="ivx-cta__chip" aria-hidden="true">${icon(ARROW)}</span><span>Beni Arayın</span></button>
                <p class="ivx-form__note">Bilgileriniz WhatsApp'ta hazır bir mesaj olarak açılır ve yalnızca sizinle iletişime geçmek için kullanılır.</p>
                <p class="ivx-form__status" data-status role="status" aria-live="polite"></p>
              </form>
              <div class="ivx-sent" data-sent hidden>
                <svg class="ivx-sent__icon" viewBox="0 0 48 48" aria-hidden="true" focusable="false"><circle cx="24" cy="24" r="22" /><path d="M14 24.5l7 7 13-14" /></svg>
                <h3 class="ivx-sent__title" tabindex="-1">Teşekkürler<span data-sent-name></span>.</h3>
                <p>Bilgileriniz WhatsApp'ta hazır bir mesaj olarak açıldı. Gönder tuşuna basmanız yeterli; en kısa sürede sizi arayacağız.</p>
                <p>WhatsApp açılmadıysa aşağıdaki butonu kullanın.</p>
                <a class="ivx-wa-send" data-sent-wa href="${waUrl()}" target="_blank" rel="noopener noreferrer">WhatsApp'ı Aç <span aria-hidden="true">↗</span></a>
              </div>
            </div>`;
}

/** "Sizi arayalım": copy on the left, the form on the right. */
export const applySection = () => `      <section id="basvuru" class="ivx-sec ivx-apply" aria-labelledby="apply-title">
        <div class="ivx-wrap ivx-apply__inner">
          <div class="ivx-apply__copy" data-reveal>
            <p class="ivx-chip">Başvuru</p>
            <h2 id="apply-title" class="ivx-h2">Sizi <em>arayalım.</em></h2>
            <p class="ivx-sec__lead">Adınızı ve iletişim bilgilerinizi bırakın, ekibimiz en kısa sürede size dönsün.</p>
            <ul class="ivx-apply__points">
              <li>Hazır paket değil, size özel teklif</li>
              <li>Tüm işlemler tek ekipten</li>
              <li>WhatsApp'tan doğrudan iletişim</li>
            </ul>
          </div>
          <div data-reveal style="--i: 1">${applyForm()}</div>
        </div>
      </section>`;

/** "Neden IVEX?": the usual agency experience next to how IVEX works. */
export function whyCompare() {
  const rows = (pick: "typical" | "ivex", mark: string) =>
    WHY.map((w) => `<li><span class="ivx-why__mark" aria-hidden="true">${mark}</span>${w[pick]}</li>`).join("\n                ");
  return `<div class="ivx-why__grid">
            <div class="ivx-why__col ivx-why__col--typical" data-reveal>
              <h3>Alışılmış ajans deneyimi</h3>
              <ul>
                ${rows("typical", "✕")}
              </ul>
            </div>
            <div class="ivx-why__col ivx-why__col--ivex" data-reveal style="--i: 1">
              <h3>${logo()}<span class="sr-only">IVEX</span> ile</h3>
              <ul>
                ${rows("ivex", "✓")}
              </ul>
            </div>
          </div>`;
}

/** Sık sorulan sorular as native disclosure widgets. */
export function faqList() {
  return `<div class="ivx-faq">
            ${FAQ.map((f) => `<details class="ivx-faq__item">
              <summary>${f.q}<span class="ivx-faq__icon" aria-hidden="true"></span></summary>
              <p>${f.a}</p>
            </details>`).join("\n            ")}
          </div>`;
}

export const faqJsonLd = () =>
  `<script type="application/ld+json">${JSON.stringify({
    "@context": "https://schema.org",
    "@type": "FAQPage",
    mainEntity: FAQ.map((f) => ({ "@type": "Question", name: f.q, acceptedAnswer: { "@type": "Answer", text: f.a } })),
  })}</script>`;

/** IVEX Yöntemi: three numbered cards, as on IVEX's Instagram. */
export function methodList() {
  return `<ol class="ivx-method__list">
            ${METHOD.map((m, i) => `<li class="ivx-method__item" data-reveal style="--i: ${i}">
              <span class="ivx-num" aria-hidden="true">${String(i + 1).padStart(2, "0")}</span>
              <div>
                <h3>${m.title}</h3>
                <p>${m.text}</p>
              </div>
            </li>`).join("\n            ")}
          </ol>`;
}

/** Çalışmalar: one reference piece per brand; images open full size (a lightbox when JS runs). */
export function worksGrid(level: "h2" | "h3" = "h3") {
  return `<ul class="ivx-works">
            ${CASES.map((c, i) => `<li class="ivx-brand" id="${c.slug}" data-reveal style="--i: ${i}">
              <a class="ivx-brand__media" href="${IMG}/${c.cover.file}-1080.webp" data-lightbox>
                ${img(c.cover, "(min-width: 960px) 30vw, (min-width: 640px) 46vw, 92vw")}
                <span class="ivx-brand__zoom" aria-hidden="true">+</span>
              </a>
              <div class="ivx-brand__body">
                <p class="ivx-brand__sector">${c.sector}</p>
                <${level} class="ivx-brand__name">${c.brand}</${level}>
                <p class="ivx-brand__sum">${c.summary}</p>
                <ul class="ivx-brand__tags">${c.tags.map((t) => `<li>${t}</li>`).join("")}</ul>
              </div>
            </li>`).join("\n            ")}
          </ul>`;
}

/** The brands IVEX works with, as a slow marquee (a static row with reduced motion). */
/** A brand's wordmark where one was supplied, else its name. Logos are sized to the same
 *  area rather than the same height, so a long thin wordmark and a short heavy one weigh
 *  alike (k = 1 for a 4:1 mark). */
function refMark(r: (typeof REFERENCES)[number], lazy: boolean) {
  if (!r.logo) return `<span class="ivx-ref__name">${r.name}</span>`;
  const { file, w, h } = r.logo;
  const k = Math.sqrt(4 / (w / h)).toFixed(2);
  return `<img class="ivx-ref-logo" src="/img/markalar/${file}.webp" alt="${r.name}" width="${w}" height="${h}"${lazy ? ` loading="lazy"` : ""} decoding="async" style="--k: ${k}" />`;
}

export function refsBand() {
  const items = REFERENCES.map((r) => `<li>${refMark(r, false)}</li>`).join("");
  return `<div class="ivx-refs">
            <p class="ivx-refs__title" id="refs-title">Birlikte çalıştığımız markalar</p>
            <div class="ivx-refs__viewport" role="group" aria-labelledby="refs-title">
              <div class="ivx-refs__track">
                <ul class="ivx-refs__list">${items}</ul>
                <ul class="ivx-refs__list" aria-hidden="true">${items}</ul>
              </div>
            </div>
          </div>`;
}

/** Works page: every reference with its sector. */
export function refsGrid() {
  return `<ul class="ivx-refs-grid">
            ${REFERENCES.map((r, i) => `<li class="ivx-ref" data-reveal style="--i: ${i % 5}"><span class="ivx-ref__mark">${refMark(r, true)}</span><span class="ivx-ref__sector">${r.sector}</span></li>`).join("\n            ")}
          </ul>`;
}

/** Full-size viewer the work cards open into (src/works.ts). */
export const lightbox = () => `<dialog class="ivx-lightbox" data-lightbox-dialog aria-label="Çalışma görseli">
      <img class="ivx-lightbox__img" alt="" />
      <button type="button" class="ivx-lightbox__btn ivx-lightbox__close" data-lightbox-close aria-label="Kapat">✕</button>
      <button type="button" class="ivx-lightbox__btn ivx-lightbox__prev" data-lightbox-step="-1" aria-label="Önceki">‹</button>
      <button type="button" class="ivx-lightbox__btn ivx-lightbox__next" data-lightbox-step="1" aria-label="Sonraki">›</button>
    </dialog>`;

/** Marks the page as scripted before first paint, so reveal-on-scroll never hides content without JS. */
export const JS_FLAG = `document.documentElement.classList.add("js")`;

/** Swap <!--ivx:name--> / <!--ivx:header=key--> placeholders in a hand-written page. */
export function fillPlaceholders(html: string) {
  return html
    .replace(/<!--ivx:header=(\w+)-->/g, (_, key: NavKey) => header(key))
    .replace(/<!--ivx:footer-->/g, () => footer())
    .replace(/<!--ivx:stage-->/g, () => heroStage())
    .replace(/<!--ivx:platforms-->/g, () => platformsStrip())
    .replace(/<!--ivx:stats-->/g, () => stats())
    .replace(/<!--ivx:orb-->/g, () => orb())
    .replace(/<!--ivx:services-->/g, () => serviceBento())
    .replace(/<!--ivx:method-->/g, () => methodList())
    .replace(/<!--ivx:contact-->/g, () => contactGrid())
    .replace(/<!--ivx:apply-->/g, () => applySection())
    .replace(/<!--ivx:why-->/g, () => whyCompare())
    .replace(/<!--ivx:faq-->/g, () => faqList())
    .replace(/<!--ivx:faq-jsonld-->/g, () => faqJsonLd())
    .replace(/<!--ivx:refs-->/g, () => refsBand())
    .replace(/<!--ivx:works-->/g, () => worksGrid())
    .replace(/<!--ivx:lightbox-->/g, () => lightbox())
    .replace(/<!--ivx:cta=([^|]+)\|([^>]+)-->/g, (_, label: string, href: string) => cta(label, href, "lg"));
}
