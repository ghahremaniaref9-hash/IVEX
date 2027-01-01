// Markup shared by every page: <head>, menu, footer, CTAs, the service list and
// the "Sizi arayalım" form. Hand-written pages pull these in through
// <!--ivx:...--> placeholders (see vite.config.ts); generated pages call them directly.

import { LOGO_WHITE_D, LOGO_X_D, WAVE_A_D, WAVE_B_D } from "./art";
import { ADDRESS_HTML, CASES, EMAIL, FAQ, INSTAGRAM, METHOD, REFERENCES, SERVICES, SITE_URL, WHATSAPP, WHY, servicePath, type Case, type Service, type Work } from "./content";

export type NavKey = "home" | "hizmetler" | "calismalar" | "hakkimizda" | "iletisim";

const NAV: [NavKey, string, string][] = [
  ["hizmetler", "/hizmetler/", "Hizmetler"],
  ["calismalar", "/calismalar/", "Çalışmalar"],
  ["hakkimizda", "/hakkimizda/", "Hakkımızda"],
  ["iletisim", "/iletisim/", "İletişim"],
];

export const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export const waUrl = (text?: string) => `https://wa.me/${WHATSAPP}${text ? `?text=${encodeURIComponent(text)}` : ""}`;

export const serviceWaText = (s: Service) => `Merhaba, ${s.name} hakkında bilgi almak istiyorum.`;

export const logo = () =>
  `<svg class="ivx-logo" viewBox="0 0 644 208" role="img" aria-label="IVEX"><path class="ivx-logo__ink" fill-rule="evenodd" d="${LOGO_WHITE_D}"/><path class="ivx-logo__x" fill-rule="evenodd" d="${LOGO_X_D}"/></svg>`;

const logoX = () =>
  `<svg class="ivx-logo-x" viewBox="439 0 205 208" aria-hidden="true" focusable="false"><path class="ivx-logo__x" fill-rule="evenodd" d="${LOGO_X_D}"/></svg>`;

const WA_ICON = `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38c1.45.79 3.08 1.21 4.74 1.21 5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2Zm5.8 14.03c-.24.68-1.42 1.31-1.96 1.36-.5.05-1.13.07-1.83-.11-.42-.13-.96-.31-1.65-.61-2.9-1.25-4.79-4.17-4.94-4.36-.14-.19-1.18-1.57-1.18-3s.75-2.13 1.02-2.42c.27-.29.58-.36.78-.36h.56c.18 0 .42-.07.66.5.24.58.82 2.01.89 2.16.07.14.12.31.02.5-.1.19-.14.31-.29.48-.14.17-.3.38-.43.51-.14.14-.29.3-.13.59.17.29.74 1.22 1.59 1.98 1.09.97 2.01 1.27 2.3 1.42.29.14.46.12.63-.07.17-.19.72-.84.91-1.13.19-.29.38-.24.65-.14.27.1 1.7.8 1.99.95.29.14.48.22.55.34.07.12.07.7-.17 1.38Z"/></svg>`;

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
    <meta name="theme-color" content="#052411" />
    <link rel="canonical" href="${url}" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="IVEX Medya" />
    <meta property="og:locale" content="tr_TR" />
    <meta property="og:url" content="${url}" />
    <meta property="og:title" content="${t}" />
    <meta property="og:description" content="${d}" />
    <meta property="og:image" content="${SITE_URL}/og.jpg" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="805" />
    <meta property="og:image:alt" content="IVEX logosu, yeşil cam basamaklardan yükselen DNA sarmalının önünde" />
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
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Montserrat:wght@400..900&display=swap" />
    <script type="module" src="/src/main.ts"></script>${jsonLd ? `\n    <script type="application/ld+json">${JSON.stringify(jsonLd)}</script>` : ""}
  </head>`;
}

const navLinks = (active: NavKey) =>
  NAV.map(([key, href, label]) => `<a href="${href}"${key === active ? ' aria-current="page"' : ""}>${label}</a>`).join("");

export function header(active: NavKey) {
  return `<a class="ivx-skip" href="#icerik">İçeriğe geç</a>
    <canvas id="gl" aria-hidden="true"></canvas>
    <div class="gl-vignette" aria-hidden="true"></div>
    <header class="ivx-nav">
      <div class="ivx-wrap ivx-nav__inner">
        <nav aria-label="Ana menü" class="ivx-nav__links">${navLinks(active)}</nav>
        <a class="ivx-nav__logo" href="/" aria-label="IVEX, ana sayfa">${logo()}</a>
        <div class="ivx-nav__end">
          <a href="${waUrl()}" target="_blank" rel="noopener noreferrer" class="ivx-scramble" aria-label="WhatsApp'tan Yaz"><span aria-hidden="true" data-scramble>WhatsApp'tan Yaz</span></a>
          <a href="${waUrl()}" target="_blank" rel="noopener noreferrer" class="ivx-nav__wa">WhatsApp</a>
        </div>
      </div>
    </header>
    <a href="${waUrl()}" target="_blank" rel="noopener noreferrer" class="ivx-float-wa" aria-label="WhatsApp'tan Yaz" data-float-wa>${WA_ICON}</a>`;
}

export function footer() {
  return `<footer class="ivx-footer">
      <div class="ivx-wrap ivx-footer__inner">
        <a class="ivx-footer__logo" href="/" aria-label="IVEX, ana sayfa">${logo()}</a>
        <nav aria-label="Alt menü" class="ivx-footer__links">${navLinks("home")}<a href="${INSTAGRAM}" target="_blank" rel="noopener noreferrer">Instagram</a><a href="/kvkk/">KVKK</a></nav>
        <small>© 2026 IVEX Medya</small>
      </div>
    </footer>`;
}

/** The hero CTA: label over a double-helix waveform that runs on hover. */
export function helixCta(label: string, href: string) {
  return `<a href="${esc(href)}" target="_blank" rel="noopener noreferrer" class="ivx-helix-cta">
              <span class="ivx-helix-cta__label">${label}<span class="ivx-helix-cta__arrow" aria-hidden="true">→</span></span>
              <span class="ivx-helix-cta__wave" aria-hidden="true"><svg viewBox="0 0 240 12" preserveAspectRatio="none" focusable="false"><path d="${WAVE_A_D}" /><path d="${WAVE_B_D}" /></svg></span>
            </a>`;
}

/** The solid WhatsApp slab whose label rolls up on hover. */
export function waSlab(href = waUrl(), label = "WhatsApp'tan Yaz") {
  return `<a href="${esc(href)}" target="_blank" rel="noopener noreferrer" class="ivx-wa-slab" aria-label="${label}">
                <span class="ivx-wa-slab__roll" aria-hidden="true"><span>${label}</span><span>${label}</span></span>
                <span aria-hidden="true">↗</span>
              </a>`;
}

/** Numbered service rows linking to each service page. */
export function serviceList(services: Service[] = SERVICES, withCta = false) {
  const rows = services
    .map((s) => {
      const n = String(SERVICES.indexOf(s) + 1).padStart(2, "0");
      return `<li>
              <a class="ivx-svc__row" href="${servicePath(s)}">
                <span class="ivx-svc__idx" aria-hidden="true">${n}</span>
                <span class="ivx-svc__name">${s.name}</span>
                <span class="ivx-svc__go" aria-hidden="true">→</span>
                <span class="ivx-svc__desc">${s.short}</span>
              </a>
            </li>`;
    })
    .join("\n            ");
  // The full list ends with a WhatsApp card, so seven services fill an even grid.
  const cta = withCta
    ? `
            <li class="ivx-svc__cta-item">
              <a class="ivx-svc__row ivx-svc__cta" href="${waUrl("Merhaba, markam için hangi hizmetin uygun olduğunu konuşmak istiyorum.")}" target="_blank" rel="noopener noreferrer">
                <span class="ivx-svc__name">Hangisi size uygun?</span>
                <span class="ivx-svc__go" aria-hidden="true">↗</span>
                <span class="ivx-svc__desc">WhatsApp'tan yazın, birlikte karar verelim.</span>
              </a>
            </li>`
    : "";
  return `<ol class="ivx-svc">
            ${rows}${cta}
          </ol>`;
}

/** WhatsApp, e-mail, address and Instagram, side by side. */
export function contactGrid() {
  return `<div class="ivx-contact__grid">
            <div class="ivx-contact__cell">
              ${waSlab()}
            </div>
            <div class="ivx-contact__cell">
              <span class="ivx-cap">E-posta</span>
              <a href="mailto:${EMAIL}" class="ivx-viewfinder"><span class="ivx-viewfinder__c ivx-viewfinder__c--tl" aria-hidden="true"></span><span class="ivx-viewfinder__c ivx-viewfinder__c--tr" aria-hidden="true"></span><span class="ivx-viewfinder__c ivx-viewfinder__c--bl" aria-hidden="true"></span><span class="ivx-viewfinder__c ivx-viewfinder__c--br" aria-hidden="true"></span>${EMAIL}</a>
            </div>
            <div class="ivx-contact__cell">
              <span class="ivx-cap">Adres</span>
              <address>${ADDRESS_HTML}</address>
            </div>
            <div class="ivx-contact__cell">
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
                <button type="submit" class="ivx-submit"><span>Beni Arayın</span><span aria-hidden="true">→</span></button>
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

/** "Neden IVEX?": the usual agency experience next to how IVEX works. */
export function whyCompare() {
  const rows = (pick: "typical" | "ivex", mark: string) =>
    WHY.map((w) => `<li><span class="ivx-why__mark" aria-hidden="true">${mark}</span>${w[pick]}</li>`).join("\n                ");
  return `<div class="ivx-why__grid">
            <div class="ivx-why__col ivx-why__col--typical">
              <h3>Alışılmış ajans deneyimi</h3>
              <ul>
                ${rows("typical", "✕")}
              </ul>
            </div>
            <div class="ivx-why__col ivx-why__col--ivex">
              <h3>IVEX ile</h3>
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

const IMG = "/img/calismalar";

/** One 3:4 work tile. Images open full size (a lightbox when JS runs); the video loops muted while in view. */
export function workTile(w: Work, sizes: string) {
  if (w.video) {
    return `<figure class="ivx-work ivx-work--video">
                <video class="ivx-work__media" data-work-video muted loop playsinline preload="none" poster="${IMG}/${w.file}-600.webp" width="600" height="800" aria-label="${esc(w.alt)}">
                  <source src="${IMG}/${w.file}-600.mp4" type="video/mp4" />
                </video>
                <span class="ivx-work__badge" aria-hidden="true">Video</span>
              </figure>`;
  }
  return `<figure class="ivx-work">
                <a class="ivx-work__link" href="${IMG}/${w.file}-1080.webp" data-lightbox>
                  <img class="ivx-work__media" src="${IMG}/${w.file}-600.webp" srcset="${IMG}/${w.file}-600.webp 600w, ${IMG}/${w.file}-1080.webp 1080w" sizes="${sizes}" width="600" height="800" alt="${esc(w.alt)}" loading="lazy" decoding="async" />
                </a>
              </figure>`;
}

const caseHead = (c: Case, level: "h2" | "h3", id?: string) => `<div class="ivx-case__head">
              <${level}${id ? ` id="${id}"` : ""} class="ivx-case__brand">${c.brand}</${level}>
              <p class="ivx-case__sector">${c.sector}</p>
              <p class="ivx-case__sum">${c.summary}</p>
              <ul class="ivx-case__tags">${c.tags.map((t) => `<li>${t}</li>`).join("")}</ul>
            </div>`;

/** IVEX Yöntemi: three numbered cards, as on IVEX's Instagram. */
export function methodList() {
  return `<ol class="ivx-method__list">
            ${METHOD.map((m, i) => `<li class="ivx-method__item">
              <span class="ivx-num" aria-hidden="true">${String(i + 1).padStart(2, "0")}</span>
              <div>
                <h3>${m.title}</h3>
                <p>${m.text}</p>
              </div>
            </li>`).join("\n            ")}
          </ol>`;
}

/** Home page preview: each client with four featured pieces in a row (a swipe strip on phones). */
export function worksPreview() {
  return `<div class="ivx-cases">
          ${CASES.filter((c) => c.featured.length).map((c) => {
            const picks = c.featured.map((f) => c.works.find((w) => w.file === f)).filter((w): w is Work => Boolean(w));
            return `<article class="ivx-case">
            ${caseHead(c, "h3")}
            <div class="ivx-case__strip">
              ${picks.map((w) => workTile(w, "(min-width: 960px) 16vw, 44vw")).join("\n              ")}
            </div>
          </article>`;
          }).join("\n          ")}
        </div>`;
}

/** Works page: one client's full gallery. */
export function caseGallery(c: Case) {
  return `${caseHead(c, "h2", `case-${c.slug}`)}
            <div class="ivx-case__grid">
              ${c.works.map((w) => workTile(w, "(min-width: 1100px) 22vw, (min-width: 640px) 30vw, 46vw")).join("\n              ")}
            </div>`;
}

/** Home: the brands IVEX works with, as a slow marquee under the hero (a static row with reduced motion). */
export function refsBand() {
  const items = REFERENCES.map((r) => `<li>${r.name}</li>`).join("");
  return `<section class="ivx-refs" aria-labelledby="refs-title">
        <div class="ivx-wrap">
          <h2 id="refs-title" class="ivx-kicker ivx-refs__title">Birlikte çalıştığımız markalar</h2>
        </div>
        <div class="ivx-refs__viewport">
          <div class="ivx-refs__track">
            <ul class="ivx-refs__list">${items}</ul>
            <ul class="ivx-refs__list" aria-hidden="true">${items}</ul>
          </div>
        </div>
      </section>`;
}

/** Works page: every reference with its sector. */
export function refsGrid() {
  return `<ul class="ivx-refs-grid">
            ${REFERENCES.map((r) => `<li class="ivx-ref"><span class="ivx-ref__name">${r.name}</span><span class="ivx-ref__sector">${r.sector}</span></li>`).join("\n            ")}
          </ul>`;
}

/** Full-size viewer the work tiles open into (src/works.ts). */
export const lightbox = () => `<dialog class="ivx-lightbox" data-lightbox-dialog aria-label="Çalışma görseli">
      <img class="ivx-lightbox__img" alt="" />
      <button type="button" class="ivx-lightbox__btn ivx-lightbox__close" data-lightbox-close aria-label="Kapat">✕</button>
      <button type="button" class="ivx-lightbox__btn ivx-lightbox__prev" data-lightbox-step="-1" aria-label="Önceki">‹</button>
      <button type="button" class="ivx-lightbox__btn ivx-lightbox__next" data-lightbox-step="1" aria-label="Sonraki">›</button>
    </dialog>`;

/** Pages ship with the dark brand theme; ?tema=beyaz shows the light one for the rest of the visit, ?tema=koyu switches back. */
export const THEME_SCRIPT = `try{var q=new URLSearchParams(location.search).get("tema");if(q)sessionStorage.setItem("ivx-tema",q);if((q||sessionStorage.getItem("ivx-tema"))==="beyaz")document.documentElement.dataset.theme="light"}catch(e){}`;

/** Swap <!--ivx:name--> / <!--ivx:header=key--> placeholders in a hand-written page. */
export function fillPlaceholders(html: string) {
  return html
    .replace(/<!--ivx:header=(\w+)-->/g, (_, key: NavKey) => header(key))
    .replace(/<!--ivx:footer-->/g, () => footer())
    .replace(/<!--ivx:services-->/g, () => serviceList(SERVICES, true))
    .replace(/<!--ivx:method-->/g, () => methodList())
    .replace(/<!--ivx:contact-->/g, () => contactGrid())
    .replace(/<!--ivx:form-->/g, () => applyForm())
    .replace(/<!--ivx:why-->/g, () => whyCompare())
    .replace(/<!--ivx:faq-->/g, () => faqList())
    .replace(/<!--ivx:faq-jsonld-->/g, () => faqJsonLd())
    .replace(/<!--ivx:refs-->/g, () => refsBand())
    .replace(/<!--ivx:works-->/g, () => worksPreview())
    .replace(/<!--ivx:lightbox-->/g, () => lightbox());
}
