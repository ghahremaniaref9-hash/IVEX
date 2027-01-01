// Pages rendered from content.ts: the services index, one page per service, the
// works gallery, the contact page and the KVKK notice. vite.config.ts writes them to disk before Vite reads its inputs.

import { ADDRESS_HTML, EMAIL, SERVICES, SITE_URL, servicePath, type Service } from "./content";
import { applySection, contactGrid, cta, footer, ghost, head, header, lightbox, refsGrid, serviceArt, serviceBento, serviceLinks, serviceWaText, waUrl, worksGrid, type Meta, type NavKey } from "./layout";

export type GeneratedPage = { file: string; html: string };

const PROVIDER = { "@type": "ProfessionalService", name: "IVEX Medya", url: `${SITE_URL}/` };

function page(meta: Meta, nav: NavKey, main: string) {
  return `<!doctype html>
<!-- Generated from src/site/pages.ts; edit the content there, not this file. -->
<html lang="tr">
  ${head(meta)}
  <body>
    ${header(nav)}
    <main id="icerik" class="ivx-page">
${main}
    </main>
    ${footer()}
  </body>
</html>
`;
}

const STEPS = [
  ["Tanışalım.", "WhatsApp'tan yazın ya da formu doldurun. Markanızı, hedefinizi ve bütçenizi dinleyelim."],
  ["Planlayalım.", "İhtiyacınıza uygun kapsamı ve size özel teklifimizi hazırlayıp onayınıza sunalım."],
  ["Başlayalım.", "Uygulamaya geçer, sonuçları düzenli takip eder ve size raporlarız."],
];

const steps = (list: string[][]) =>
  `<ol class="ivx-steps">
            ${list
              .map(
                ([title, text], k) => `<li class="ivx-step" data-reveal style="--i: ${k}">
              <span class="ivx-step__n">0${k + 1}</span>
              <h3>${title}</h3>
              <p>${text}</p>
            </li>`,
              )
              .join("\n            ")}
          </ol>`;

/** Section heading: a chip, the title (its <em> turns lime) and an optional lead. */
const secHead = (chip: string, id: string, title: string, lead = "") => `<div class="ivx-sec__head" data-reveal>
            <p class="ivx-chip">${chip}</p>
            <h2 id="${id}" class="ivx-h2">${title}</h2>${lead ? `\n            <p class="ivx-sec__lead">${lead}</p>` : ""}
          </div>`;

/** A centred page hero: chip, title, lead and optional CTAs or extra content. */
const subHero = (id: string, chip: string, title: string, lead: string, extra = "", cls = "") => `      <section class="ivx-hero ivx-sub-hero${cls}" aria-labelledby="${id}">
        <div class="ivx-wrap ivx-sub-hero__inner">
          <p class="ivx-chip ivx-rise">${chip}</p>
          <h1 id="${id}" class="ivx-sub-hero__title ivx-rise" style="--d: 80ms">${title}</h1>
          <p class="ivx-sub-hero__lead ivx-rise" style="--d: 160ms">${lead}</p>${extra ? `\n          <div class="ivx-rise" style="--d: 240ms">${extra}</div>` : ""}
        </div>
      </section>`;

const closing = (line1: string, line2: string, href: string, extra = "") => `      <section class="ivx-sec ivx-close" aria-labelledby="close-title">
        <div class="ivx-wrap ivx-close__inner">
          <h2 id="close-title" class="ivx-closing" data-reveal><span>${line1}</span><span>${line2}</span></h2>
          <div class="ivx-close__cta" data-reveal style="--i: 1">${cta("WhatsApp'tan Yaz", href, "lg")}</div>${extra}
        </div>
      </section>`;

function servicePage(s: Service, i: number): GeneratedPage {
  const n = String(i + 1).padStart(2, "0");
  const others = SERVICES.filter((o) => o !== s);
  const items = s.items.map((item, k) => `<li data-reveal style="--i: ${k % 3}"><span class="ivx-scope__n" aria-hidden="true">${String(k + 1).padStart(2, "0")}</span>${item}</li>`).join("\n            ");
  const wa = waUrl(serviceWaText(s));
  const main = `      <section class="ivx-hero ivx-svc-hero" aria-labelledby="svc-title">
        <div class="ivx-wrap ivx-svc-hero__inner">
          <div class="ivx-svc-hero__copy">
            <nav class="ivx-crumbs ivx-rise" aria-label="Sayfa konumu"><a href="/hizmetler/">Hizmetler</a><span aria-hidden="true">/</span><span>${n}</span></nav>
            <h1 id="svc-title" class="ivx-sub-hero__title ivx-rise" style="--d: 80ms">${s.name}</h1>
            <p class="ivx-sub-hero__lead ivx-rise" style="--d: 160ms">${s.lead}</p>
            <div class="ivx-hero__ctas ivx-rise" style="--d: 240ms">
              ${cta("WhatsApp'tan Bilgi Al", wa, "lg")}
              ${ghost("Neler yapıyoruz", "#kapsam")}
            </div>
          </div>
          <div class="ivx-svc-hero__art ivx-rise" style="--d: 200ms">${serviceArt(s.visual)}</div>
        </div>
      </section>

      <section id="kapsam" class="ivx-sec ivx-scope" aria-labelledby="scope-title">
        <div class="ivx-wrap">
          ${secHead("Kapsam", "scope-title", "Neler <em>yapıyoruz?</em>")}
          <ul class="ivx-scope__list">
            ${items}
          </ul>
          <div class="ivx-scope__for" data-reveal>
            <span class="ivx-cap">Kimler için</span>
            <p>${s.audience}</p>
          </div>
        </div>
      </section>

      <section class="ivx-sec ivx-flow" aria-labelledby="flow-title">
        <div class="ivx-wrap">
          ${secHead("Süreç", "flow-title", "Nasıl <em>çalışıyoruz?</em>")}
          ${steps(STEPS)}
        </div>
      </section>

${closing(s.name, "için <em>konuşalım.</em>", wa, `
          <div class="ivx-others" data-reveal style="--i: 2">
            <span class="ivx-cap">Diğer hizmetlerimiz</span>
            ${serviceLinks(others)}
          </div>`)}`;
  const meta: Meta = {
    title: `${s.name} | IVEX Medya`,
    description: s.lead,
    path: servicePath(s),
    jsonLd: { "@context": "https://schema.org", "@type": "Service", name: s.name, description: s.lead, serviceType: s.name, areaServed: "TR", provider: PROVIDER, url: `${SITE_URL}${servicePath(s)}` },
  };
  return { file: `hizmetler/${s.slug}/index.html`, html: page(meta, "hizmetler", main) };
}

function servicesIndex(): GeneratedPage {
  const main = `${subHero(
    "services-title",
    "Hizmetler",
    "Markanız için <em>uçtan uca</em> dijital hizmetler.",
    "Tek bir hizmet ya da uçtan uca yönetim: ihtiyacınıza göre birlikte planlıyoruz. Detayları görmek için bir hizmet seçin.",
    `<div class="ivx-hero__ctas">${cta("WhatsApp'tan Bilgi Al", waUrl(), "lg")}${ghost("Hizmetlerimiz", "#liste")}</div>`,
  )}

      <section id="liste" class="ivx-sec" aria-labelledby="list-title">
        <div class="ivx-wrap">
          ${secHead(`${SERVICES.length} hizmet, tek ekip`, "list-title", "Tüm işlemler <em>tek ekipten.</em>")}
          ${serviceBento()}
        </div>
      </section>

${closing("Hangisi size uygun?", "Birlikte <em>karar verelim.</em>", waUrl())}`;
  const meta: Meta = {
    title: "Hizmetler | IVEX Medya",
    description: "Sosyal medya yönetimi, dijital pazarlama ve reklam, AI destekli e-ticaret, Shopify mağaza kurulumu, içerik üretimi, video ve TikTok, web tasarım, marka stratejisi ve influencer marketing.",
    path: "/hizmetler/",
  };
  return { file: "hizmetler/index.html", html: page(meta, "hizmetler", main) };
}

// Çalışmalarımız: one reference piece per brand, then every reference brand.
function worksPage(): GeneratedPage {
  const wa = waUrl("Merhaba, çalışmalarınızı inceledim. Markam için bilgi almak istiyorum.");
  const main = `${subHero(
    "works-title",
    "Çalışmalarımız",
    "Markalar için <em>ürettiklerimiz.</em>",
    "Fotoğraf ve video çekimlerinden sosyal medya tasarımlarına, müşterilerimiz için hazırladığımız işlerden örnekler.",
    `<div class="ivx-hero__ctas">${cta("WhatsApp'tan Bilgi Al", wa, "lg")}${ghost("Çalışmaları gör", "#isler")}</div>`,
  )}

      <section id="isler" class="ivx-sec" aria-labelledby="cases-title">
        <div class="ivx-wrap">
          ${secHead("Seçili işler", "cases-title", "Her markadan <em>bir çalışma.</em>")}
          ${worksGrid("h3")}
        </div>
      </section>

      <section id="referanslar" class="ivx-sec" aria-labelledby="refs-grid-title">
        <div class="ivx-wrap">
          ${secHead("Referanslar", "refs-grid-title", "Birlikte çalıştığımız <em>markalar.</em>")}
          ${refsGrid()}
        </div>
      </section>

${closing("Sıradaki çalışma", "sizin markanız <em>olsun.</em>", wa)}
      ${lightbox()}`;
  const meta: Meta = {
    title: "Çalışmalarımız | IVEX Medya",
    description: "IVEX Medya'nın müşterileri için hazırladığı fotoğraf ve video çekimleri, sosyal medya gönderi ve hikâye tasarımlarından örnekler.",
    path: "/calismalar/",
  };
  return { file: "calismalar/index.html", html: page(meta, "calismalar", main) };
}

function contactPage(): GeneratedPage {
  const main = `${subHero(
    "contact-page-title",
    "İletişim",
    "Markanız için <em>konuşalım.</em>",
    "WhatsApp'tan yazın, formu doldurun ya da e-posta gönderin; en kısa sürede dönüş yapalım.",
    contactGrid(),
    " ivx-contact-hero",
  )}

${applySection()}`;
  const meta: Meta = {
    title: "İletişim | IVEX Medya",
    description: "IVEX Medya ile WhatsApp, e-posta ya da form üzerinden iletişime geçin. Fulya Mah., Şişli, İstanbul.",
    path: "/iletisim/",
  };
  return { file: "iletisim/index.html", html: page(meta, "iletisim", main) };
}

// KVKK aydınlatma metni. It describes how the site really works: the form
// keeps nothing on a server, it opens a WhatsApp message the visitor sends.
function kvkkPage(): GeneratedPage {
  const rights = [
    "Kişisel verilerinizin işlenip işlenmediğini öğrenme,",
    "İşlenmişse buna ilişkin bilgi talep etme,",
    "İşlenme amacını ve bunların amacına uygun kullanılıp kullanılmadığını öğrenme,",
    "Yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme,",
    "Eksik veya yanlış işlenmişse düzeltilmesini isteme,",
    "KVKK'nın 7. maddesindeki şartlar çerçevesinde silinmesini veya yok edilmesini isteme,",
    "Düzeltme, silme veya yok etme işlemlerinin verilerin aktarıldığı üçüncü kişilere bildirilmesini isteme,",
    "Münhasıran otomatik sistemlerle analiz edilmesi sonucu aleyhinize bir sonuç çıkmasına itiraz etme,",
    "Kanuna aykırı işleme nedeniyle zarara uğramanız hâlinde zararın giderilmesini talep etme.",
  ];
  const main = `${subHero(
    "kvkk-title",
    "KVKK",
    "Kişisel Verilerin Korunması <em>Aydınlatma Metni</em>",
    "IVEX Medya olarak, 6698 sayılı Kişisel Verilerin Korunması Kanunu (“KVKK”) kapsamında veri sorumlusu sıfatıyla, web sitemiz ve iletişim kanallarımız aracılığıyla bize ilettiğiniz kişisel verileri aşağıda açıklandığı şekilde işliyoruz.",
  )}

      <section class="ivx-sec ivx-sec--tight" aria-label="Aydınlatma metni">
        <div class="ivx-wrap">
          <article class="ivx-legal">
            <h2>1. Veri sorumlusu</h2>
            <p>IVEX Medya<br />${ADDRESS_HTML}<br />E-posta: <a href="mailto:${EMAIL}">${EMAIL}</a></p>

            <h2>2. İşlenen kişisel veriler</h2>
            <ul>
              <li><strong>Kimlik:</strong> ad, soyad</li>
              <li><strong>İletişim:</strong> telefon numarası, e-posta adresi</li>
              <li><strong>Talep bilgisi:</strong> WhatsApp, e-posta veya telefonla bize ilettiğiniz mesajların içeriği</li>
            </ul>

            <h2>3. İşleme amaçları</h2>
            <ul>
              <li>Talebinize dönüş yapmak ve sizinle iletişime geçmek,</li>
              <li>Hizmetlerimiz hakkında bilgi vermek ve size özel teklif hazırlamak,</li>
              <li>Hizmet sözleşmesinin kurulması ve yürütülmesi,</li>
              <li>Yasal yükümlülüklerimizi yerine getirmek.</li>
            </ul>

            <h2>4. Hukuki sebepler</h2>
            <p>Kişisel verileriniz KVKK'nın 5. maddesinin 2. fıkrasındaki (c) bir sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması, (ç) hukuki yükümlülüğümüzü yerine getirebilmemiz ve (f) temel hak ve özgürlüklerinize zarar vermemek kaydıyla meşru menfaatimiz için zorunlu olması hukuki sebeplerine, gerektiğinde ise 5. maddenin 1. fıkrası uyarınca açık rızanıza dayanılarak işlenir.</p>

            <h2>5. Toplama yöntemi</h2>
            <p>Kişisel verileriniz elektronik ortamda; web sitemizdeki “Sizi arayalım” formu, WhatsApp, e-posta ve telefon yoluyla toplanır. Form, girdiğiniz bilgilerle bir WhatsApp mesajı hazırlar; bilgiler ancak siz bu mesajı gönderdiğinizde bize ulaşır. Formdaki bilgiler web sitemizin sunucusunda saklanmaz.</p>

            <h2>6. Aktarım</h2>
            <p>Gönderdiğiniz mesajlar WhatsApp hizmeti (Meta Platforms) aracılığıyla bize ulaşır, e-posta yazışmalarında ise e-posta hizmet sağlayıcımızın (Google) altyapısı kullanılır. Bu hizmetlerin sunucuları yurt dışında bulunabilir. Kişisel verileriniz bunlar dışında yalnızca yasal bir zorunluluk olduğunda yetkili kamu kurum ve kuruluşlarıyla paylaşılır.</p>

            <h2>7. Saklama süresi</h2>
            <p>Kişisel verileriniz, işleme amaçlarının gerektirdiği süre ve ilgili mevzuatta öngörülen süreler boyunca saklanır; bu sürelerin sonunda silinir, yok edilir veya anonim hâle getirilir.</p>

            <h2>8. Haklarınız</h2>
            <p>KVKK'nın 11. maddesi uyarınca bize başvurarak:</p>
            <ul>
              ${rights.map((r) => `<li>${r}</li>`).join("\n              ")}
            </ul>

            <h2>9. Başvuru</h2>
            <p>Taleplerinizi <a href="mailto:${EMAIL}">${EMAIL}</a> adresine e-posta ile ya da yukarıdaki adresimize yazılı olarak iletebilirsiniz. Başvurunuz, Veri Sorumlusuna Başvuru Usul ve Esasları Hakkında Tebliğ uyarınca en geç 30 gün içinde ücretsiz olarak sonuçlandırılır.</p>

            <h2>10. Çerezler ve üçüncü taraf hizmetler</h2>
            <p>Sitemiz çerez kullanmaz ve tarayıcınızda hiçbir bilgi saklamaz. Yazı tipleri Google Fonts'tan yüklendiği için bu sırada tarayıcınızın IP adresi Google'a iletilir. Sitemiz GitHub Pages üzerinde barındırılır; GitHub güvenlik amacıyla ziyaretçi IP adreslerini kaydedebilir.</p>

            <p class="ivx-legal__date">Son güncelleme: 1 Ocak 2027</p>
          </article>
        </div>
      </section>`;
  const meta: Meta = {
    title: "KVKK Aydınlatma Metni | IVEX Medya",
    description: "IVEX Medya kişisel verilerin korunması aydınlatma metni: hangi verileri, hangi amaçla ve nasıl işlediğimiz, haklarınız ve başvuru yolu.",
    path: "/kvkk/",
  };
  return { file: "kvkk/index.html", html: page(meta, "home", main) };
}

export function generatedPages(): GeneratedPage[] {
  return [servicesIndex(), ...SERVICES.map(servicePage), worksPage(), contactPage(), kvkkPage()];
}
