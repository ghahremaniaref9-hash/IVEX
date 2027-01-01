// Pages rendered from content.ts: the services index, one page per service, the
// works gallery, the contact page and the KVKK notice. vite.config.ts writes them to disk before Vite reads its inputs.

import { ADDRESS_HTML, CASES, EMAIL, SERVICES, SITE_URL, servicePath, type Service, type Shape } from "./content";
import { applyForm, caseGallery, contactGrid, refsGrid, footer, head, header, helixCta, lightbox, serviceList, serviceWaText, waSlab, waUrl, type Meta, type NavKey } from "./layout";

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

// Each service page walks through four shapes; keep neighbours distinct.
function shapeTrail(own: Shape): Shape[] {
  const second: Shape = own === "cloud" ? "helix" : "cloud";
  const third: Shape = own === "ring" ? "helix" : "ring";
  return [own, second, third, "mark"];
}

function servicePage(s: Service, i: number): GeneratedPage {
  const n = String(i + 1).padStart(2, "0");
  const [heroShape, scopeShape, flowShape, closeShape] = shapeTrail(s.shape);
  const others = SERVICES.filter((o) => o !== s);
  const items = s.items.map((item, k) => `<li><span class="ivx-scope__n" aria-hidden="true">${String(k + 1).padStart(2, "0")}</span>${item}</li>`).join("\n              ");
  const steps = STEPS.map(
    ([title, text], k) => `<li class="ivx-step">
              <span class="ivx-step__n">0${k + 1}</span>
              <h3>${title}</h3>
              <p>${text}</p>
            </li>`,
  ).join("\n            ");
  const wa = waUrl(serviceWaText(s));
  const main = `      <section class="ivx-hero ivx-sub-hero" data-shape="${heroShape}" data-side="right" data-x="0.5" aria-labelledby="svc-title">
        <div class="ivx-wrap ivx-hero__content">
          <nav class="ivx-crumbs ivx-rise" aria-label="Sayfa konumu"><a href="/hizmetler/">Hizmetler</a><span aria-hidden="true">/</span><span>${n}</span></nav>
          <h1 id="svc-title" class="ivx-sub-hero__title ivx-rise" style="--d: 80ms">${s.name}</h1>
          <p class="ivx-sub-hero__lead ivx-rise" style="--d: 180ms">${s.lead}</p>
          <div class="ivx-hero__ctas ivx-rise" style="--d: 280ms">
            ${helixCta("WhatsApp'tan Bilgi Al", wa)}
            <a href="#kapsam" class="ivx-textlink">Neler yapıyoruz <span aria-hidden="true">↓</span></a>
          </div>
        </div>
      </section>

      <section id="kapsam" class="ivx-chapter ivx-chapter--fit ivx-scope" data-shape="${scopeShape}" data-side="right" data-x="0.62" data-scale="0.8" data-dim="true" aria-labelledby="scope-title">
        <div class="ivx-wrap">
          <h2 id="scope-title" class="ivx-h2">Neler yapıyoruz?</h2>
          <ul class="ivx-scope__list">
              ${items}
          </ul>
          <div class="ivx-scope__for">
            <span class="ivx-cap">Kimler için</span>
            <p>${s.audience}</p>
          </div>
        </div>
      </section>

      <section class="ivx-chapter ivx-chapter--fit ivx-flow" data-shape="${flowShape}" data-side="right" data-x="0.62" data-scale="0.8" data-dim="true" aria-labelledby="flow-title">
        <div class="ivx-wrap">
          <h2 id="flow-title" class="ivx-h2">Nasıl çalışıyoruz?</h2>
          <ol class="ivx-steps ivx-steps--flat">
            ${steps}
          </ol>
        </div>
      </section>

      <section class="ivx-chapter ivx-chapter--fit ivx-svc-close" data-shape="${closeShape}" data-side="right" data-x="0.66" data-scale="0.8" aria-labelledby="close-title">
        <div class="ivx-wrap">
          <h2 id="close-title" class="ivx-closing"><span>${s.name}</span><span>için konuşalım.</span></h2>
          <div class="ivx-svc-close__cta">${waSlab(wa)}</div>
          <div class="ivx-others">
            <span class="ivx-cap">Diğer hizmetlerimiz</span>
            ${serviceList(others)}
          </div>
        </div>
      </section>`;
  const meta: Meta = {
    title: `${s.name} | IVEX Medya`,
    description: s.lead,
    path: servicePath(s),
    jsonLd: { "@context": "https://schema.org", "@type": "Service", name: s.name, description: s.lead, serviceType: s.name, areaServed: "TR", provider: PROVIDER, url: `${SITE_URL}${servicePath(s)}` },
  };
  return { file: `hizmetler/${s.slug}/index.html`, html: page(meta, "hizmetler", main) };
}

function servicesIndex(): GeneratedPage {
  const main = `      <section class="ivx-hero ivx-sub-hero" data-shape="ring" data-side="right" data-x="0.5" aria-labelledby="services-title">
        <div class="ivx-wrap ivx-hero__content">
          <p class="ivx-kicker ivx-rise">Hizmetler</p>
          <h1 id="services-title" class="ivx-sub-hero__title ivx-rise" style="--d: 80ms">Markanız için uçtan uca dijital hizmetler.</h1>
          <p class="ivx-sub-hero__lead ivx-rise" style="--d: 180ms">Tek bir hizmet ya da uçtan uca yönetim: ihtiyacınıza göre birlikte planlıyoruz. Detayları görmek için bir hizmet seçin.</p>
          <div class="ivx-hero__ctas ivx-rise" style="--d: 280ms">
            <a href="#liste" class="ivx-textlink">Hizmetlerimiz <span aria-hidden="true">↓</span></a>
          </div>
        </div>
      </section>

      <section id="liste" class="ivx-chapter ivx-chapter--fit" data-shape="helix" data-side="right" data-x="0.55" aria-labelledby="list-title">
        <div class="ivx-wrap">
          <h2 id="list-title" class="ivx-h2">Hizmetlerimiz</h2>
          ${serviceList(SERVICES, true)}
        </div>
      </section>

      <section class="ivx-chapter ivx-chapter--fit ivx-svc-close" data-shape="mark" data-side="right" data-x="0.66" data-scale="0.8" aria-labelledby="close-title">
        <div class="ivx-wrap">
          <h2 id="close-title" class="ivx-closing"><span>Hangisi size uygun?</span><span>Birlikte karar verelim.</span></h2>
          <div class="ivx-svc-close__cta">${waSlab()}</div>
        </div>
      </section>`;
  const meta: Meta = {
    title: "Hizmetler | IVEX Medya",
    description: "Sosyal medya yönetimi, içerik üretimi, reklam, marka stratejisi, web tasarım, video ve TikTok, influencer marketing.",
    path: "/hizmetler/",
  };
  return { file: "hizmetler/index.html", html: page(meta, "hizmetler", main) };
}

// Çalışmalarımız: every client's full gallery, opened into a lightbox.
function worksPage(): GeneratedPage {
  const shapes: Shape[] = ["ring", "helix", "chat"];
  const cases = CASES.map(
    (c, i) => `      <section id="${c.slug}" class="ivx-chapter ivx-chapter--fit ivx-case-sec" data-shape="${shapes[i % shapes.length]}" data-side="right" data-x="0.72" data-scale="0.6" data-dim="true" aria-labelledby="case-${c.slug}">
        <div class="ivx-wrap">
            ${caseGallery(c)}
        </div>
      </section>`,
  ).join("\n\n");
  const wa = waUrl("Merhaba, çalışmalarınızı inceledim. Markam için bilgi almak istiyorum.");
  const main = `      <section class="ivx-hero ivx-sub-hero" data-shape="aperture" data-side="right" data-x="0.55" data-scale="0.9" aria-labelledby="works-title">
        <div class="ivx-wrap ivx-hero__content">
          <p class="ivx-kicker ivx-rise">Çalışmalarımız</p>
          <h1 id="works-title" class="ivx-sub-hero__title ivx-rise" style="--d: 80ms">Markalar için ürettiklerimiz.</h1>
          <p class="ivx-sub-hero__lead ivx-rise" style="--d: 180ms">Fotoğraf ve video çekimlerinden sosyal medya tasarımlarına, müşterilerimiz için hazırladığımız işlerden örnekler.</p>
          <div class="ivx-hero__ctas ivx-rise" style="--d: 280ms">
            ${helixCta("WhatsApp'tan Bilgi Al", wa)}
            <a href="#${CASES[0].slug}" class="ivx-textlink">Çalışmaları gör <span aria-hidden="true">↓</span></a>
          </div>
        </div>
      </section>

      <section id="referanslar" class="ivx-chapter ivx-chapter--fit ivx-refs-sec" data-shape="network" data-side="right" data-x="0.72" data-scale="0.6" data-dim="true" aria-labelledby="refs-title">
        <div class="ivx-wrap">
          <p class="ivx-kicker">Referanslar</p>
          <h2 id="refs-title" class="ivx-h2">Birlikte çalıştığımız markalar</h2>
          ${refsGrid()}
        </div>
      </section>

${cases}

      <section class="ivx-chapter ivx-chapter--fit ivx-svc-close" data-shape="mark" data-side="right" data-x="0.66" data-scale="0.8" aria-labelledby="close-title">
        <div class="ivx-wrap">
          <h2 id="close-title" class="ivx-closing"><span>Sıradaki çalışma</span><span>sizin markanız olsun.</span></h2>
          <div class="ivx-svc-close__cta">${waSlab(wa)}</div>
        </div>
      </section>
      ${lightbox()}`;
  const meta: Meta = {
    title: "Çalışmalarımız | IVEX Medya",
    description: "IVEX Medya'nın müşterileri için hazırladığı fotoğraf ve video çekimleri, sosyal medya gönderi ve hikâye tasarımlarından örnekler.",
    path: "/calismalar/",
  };
  return { file: "calismalar/index.html", html: page(meta, "calismalar", main) };
}

function contactPage(): GeneratedPage {
  const main = `      <section class="ivx-hero ivx-sub-hero ivx-contact-hero" data-shape="chat" data-side="right" data-x="0.62" data-scale="0.9" aria-labelledby="contact-page-title">
        <div class="ivx-wrap ivx-hero__content ivx-contact__inner">
          <p class="ivx-kicker ivx-rise">İletişim</p>
          <h1 id="contact-page-title" class="ivx-sub-hero__title ivx-rise" style="--d: 80ms">Markanız için konuşalım.</h1>
          <p class="ivx-sub-hero__lead ivx-rise" style="--d: 180ms">WhatsApp'tan yazın, formu doldurun ya da e-posta gönderin; en kısa sürede dönüş yapalım.</p>
          <div class="ivx-rise" style="--d: 280ms">
          ${contactGrid()}
          </div>
        </div>
      </section>

      <section id="basvuru" class="ivx-chapter ivx-chapter--fit ivx-apply" data-shape="ring" data-side="right" data-x="0.5" data-scale="0.9" aria-labelledby="apply-title">
        <div class="ivx-wrap">
          <div class="ivx-apply__col">
            <p class="ivx-kicker">Başvuru</p>
            <h2 id="apply-title" class="ivx-apply__title">Sizi arayalım.</h2>
            <p class="ivx-apply__lead">Adınızı ve iletişim bilgilerinizi bırakın, ekibimiz en kısa sürede size dönsün.</p>
            ${applyForm()}
          </div>
        </div>
      </section>`;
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
  const main = `      <section class="ivx-hero ivx-sub-hero ivx-legal-hero" data-shape="cloud" data-side="right" data-x="0.6" data-scale="0.8" data-dim="true" aria-labelledby="kvkk-title">
        <div class="ivx-wrap ivx-hero__content">
          <p class="ivx-kicker ivx-rise">KVKK</p>
          <h1 id="kvkk-title" class="ivx-sub-hero__title ivx-rise" style="--d: 80ms">Kişisel Verilerin Korunması Aydınlatma Metni</h1>
          <p class="ivx-sub-hero__lead ivx-rise" style="--d: 180ms">IVEX Medya olarak, 6698 sayılı Kişisel Verilerin Korunması Kanunu (“KVKK”) kapsamında veri sorumlusu sıfatıyla, web sitemiz ve iletişim kanallarımız aracılığıyla bize ilettiğiniz kişisel verileri aşağıda açıklandığı şekilde işliyoruz.</p>
        </div>
      </section>

      <section class="ivx-chapter ivx-chapter--fit" data-shape="mark" data-side="right" data-x="0.66" data-scale="0.7" data-dim="true" aria-label="Aydınlatma metni">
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
            <p>Sitemiz çerez kullanmaz. Açık ya da koyu tema tercihiniz yalnızca o ziyaret süresince tarayıcınızda saklanır ve kişisel veri içermez. Yazı tipleri Google Fonts'tan yüklendiği için bu sırada tarayıcınızın IP adresi Google'a iletilir. Sitemiz GitHub Pages üzerinde barındırılır; GitHub güvenlik amacıyla ziyaretçi IP adreslerini kaydedebilir.</p>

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
