// Shared site content: contact details and the service catalogue. The service
// pages, the home/about service lists and the menus are all rendered from here.

export const SITE_URL = "https://ivexco.com.tr";
export const WHATSAPP = "905010623794";
export const EMAIL = "ivex.co.tr@gmail.com";
export const INSTAGRAM = "https://www.instagram.com/ivex.tr/";
export const ADDRESS_HTML = "Fulya Mah., Şişli,<br />İstanbul, Türkiye";

// Particle shapes drawn by src/gl.ts.
export const SHAPES = ["helix", "cloud", "ring", "stairs", "mark", "aperture", "target", "browser", "play", "network", "chat"] as const;
export type Shape = (typeof SHAPES)[number];

export type Service = {
  slug: string;
  name: string;
  /** One line for lists. */
  short: string;
  /** Opening paragraph on the service page. */
  lead: string;
  items: string[];
  audience: string;
  shape: Shape;
};

export const SERVICES: Service[] = [
  {
    slug: "sosyal-medya-yonetimi",
    name: "Sosyal Medya Yönetimi",
    short: "İçerik takvimi, paylaşım ve topluluk yönetimi tek elden.",
    lead: "Hesaplarınızı stratejiden paylaşıma, topluluk yönetiminden raporlamaya kadar tek elden yönetiyoruz. Siz işinize odaklanırken markanız her gün doğru yerde, doğru dille görünür.",
    items: [
      "Aylık içerik takvimi ve paylaşım planı",
      "Instagram, TikTok, Facebook ve LinkedIn hesap yönetimi",
      "Gönderi, hikâye ve Reels kurgusu",
      "Yorum ve mesaj takibi, topluluk yönetimi",
      "Profil düzeni, biyografi ve öne çıkanlar",
      "Aylık performans raporu ve öneriler",
    ],
    audience: "Düzenli paylaşım yapmak isteyen ama buna zaman ayıramayan işletmeler ve hesabını profesyonel bir görünüme kavuşturmak isteyen markalar.",
    shape: "ring",
  },
  {
    slug: "icerik-uretimi",
    name: "İçerik Üretimi",
    short: "Markanızın diline uygun görsel, metin ve video içerikler.",
    lead: "Markanızın diline uygun fotoğraf, video, grafik tasarım ve metinler üretiyoruz. Her içerik, yayınlanacağı platforma ve hedef kitlenize göre kurgulanır.",
    items: [
      "Ürün, mekân ve ekip fotoğraf çekimleri",
      "Reels ve kısa video prodüksiyonu",
      "Sosyal medya grafik tasarımları",
      "Gönderi metinleri ve açıklamalar",
      "Kampanya ve özel gün içerikleri",
      "Marka diline uygun görsel şablonlar",
    ],
    audience: "Sosyal medyada kaliteli ve tutarlı içerikle görünmek isteyen; ürününü, mekânını ya da hizmetini doğru anlatmak isteyen markalar.",
    shape: "aperture",
  },
  {
    slug: "reklam",
    name: "Reklam",
    short: "Hedef kitlenize göre kurgulanan ve düzenli takip edilen reklam kampanyaları.",
    lead: "Instagram, Facebook, Google ve TikTok'ta hedef kitlenize göre kurgulanan reklam kampanyaları hazırlıyoruz. Bütçenizi düzenli takip ediyor, işe yarayanı büyütüyoruz.",
    items: [
      "Hedef kitle ve bütçe planlaması",
      "Instagram ve Facebook (Meta) reklamları",
      "Google Arama ve Haritalar reklamları",
      "TikTok reklamları",
      "Reklam görseli ve metni hazırlığı",
      "WhatsApp, arama ve form dönüşümlerinin takibi, raporlama",
    ],
    audience: "Daha fazla müşteriye ulaşmak, WhatsApp ya da telefondan daha çok talep almak isteyen işletmeler.",
    shape: "target",
  },
  {
    slug: "marka-stratejisi",
    name: "Marka Stratejisi",
    short: "Konumlandırma, ton ve mesajın netleştiği yol haritası.",
    lead: "Markanızın kim olduğunu, kime ve nasıl konuştuğunu netleştiren bir yol haritası çıkarıyoruz. Tüm iletişiminiz bu temel üzerine kurulur.",
    items: [
      "Pazar ve rakip analizi",
      "Hedef kitle çalışması",
      "Konumlandırma ve marka mesajı",
      "Marka dili ve iletişim tonu",
      "Görsel kimlik yönlendirmesi",
      "Uygulanabilir iletişim planı",
    ],
    audience: "Yeni kurulan, yenilenmek isteyen ya da rakiplerinden net biçimde ayrışmak isteyen markalar.",
    shape: "helix",
  },
  {
    slug: "web-tasarim",
    name: "Web Tasarım",
    short: "Markanızı doğru anlatan, mobil uyumlu web siteleri.",
    lead: "Markanızı doğru anlatan, hızlı açılan ve mobil uyumlu web siteleri tasarlıyoruz. Ziyaretçiyi WhatsApp'a, aramaya ya da forma yönlendiren, satışa odaklı sayfalar kuruyoruz.",
    items: [
      "Kurumsal web sitesi ve tanıtım sayfaları",
      "Mobil uyumlu, hızlı açılan tasarım",
      "WhatsApp butonu ve iletişim formu",
      "Alan adı bağlantısı ve yayına alma",
      "Google'da bulunabilirlik için temel SEO",
      "Google Ads etiketi ve dönüşüm takibi kurulumu",
    ],
    audience: "İlk web sitesini yaptırmak isteyen ya da mevcut sitesini daha modern ve satış odaklı hale getirmek isteyen işletmeler.",
    shape: "browser",
  },
  {
    slug: "video-ve-tiktok",
    name: "Video ve TikTok",
    short: "Kısa formatlı videolar ve TikTok'a özel içerik kurgusu.",
    lead: "Kısa formatlı videolar ve TikTok'a özel içerik kurgusuyla markanızı akışta fark edilir kılıyoruz. Fikirden çekime, kurgudan paylaşıma kadar süreci birlikte yürütüyoruz.",
    items: [
      "Reels ve TikTok video çekimleri",
      "Trend ve akım takibi",
      "Senaryo ve kurgu",
      "Altyazı, müzik ve efektler",
      "Ürün ve hizmet tanıtım videoları",
      "Yayın takvimi ve hesap yönetimi",
    ],
    audience: "Kısa videolarla daha geniş kitlelere ulaşmak ve sosyal medyada etkileşimini artırmak isteyen markalar.",
    shape: "play",
  },
  {
    slug: "influencer-marketing",
    name: "Influencer Marketing",
    short: "Markanıza uygun içerik üreticileriyle iş birlikleri.",
    lead: "Markanıza uygun içerik üreticilerini bulup iş birliklerini baştan sona yönetiyoruz. Doğru kişiyle, doğru kitleye, güvenilir bir dille ulaşırsınız.",
    items: [
      "Markaya uygun içerik üreticisi seçimi",
      "İş birliği kurgusu ve içerik brifi",
      "Anlaşma ve süreç takibi",
      "İçerik onayı ve yayın planı",
      "Kampanya sonrası sonuç raporu",
    ],
    audience: "Ürününü ya da hizmetini güvenilir bir tavsiyeyle yeni kitlelere tanıtmak isteyen markalar.",
    shape: "network",
  },
];

export const servicePath = (s: Service) => `/hizmetler/${s.slug}/`;

// "Neden IVEX?": the usual agency experience against how IVEX works. Keep both
// columns to things IVEX actually does (see the service pages and Hakkımızda).
export const WHY: { typical: string; ivex: string }[] = [
  { typical: "Herkese aynı hazır paket", ivex: "Markanıza özel strateji ve kapsam" },
  { typical: "Strateji, içerik ve reklam ayrı ayrı yerlerde", ivex: "Strateji, içerik ve reklam tek çatı altında" },
  { typical: "Ne yapıldığı ve sonuçlar belirsiz", ivex: "Düzenli raporlarla şeffaf sonuçlar" },
  { typical: "Ulaşması zor, geç dönen bir ekip", ivex: "WhatsApp'tan doğrudan ulaşabileceğiniz ekip" },
];

// Sık sorulan sorular: shown on the home page and published as FAQPage data.
export const FAQ: { q: string; a: string }[] = [
  {
    q: "Hangi hizmetleri veriyorsunuz?",
    a: "Sosyal medya yönetimi, içerik üretimi, reklam, marka stratejisi, web tasarım, video ve TikTok, influencer marketing. Tek bir hizmet alabilir ya da hepsini uçtan uca bize bırakabilirsiniz.",
  },
  {
    q: "Fiyatlarınız nasıl belirleniyor?",
    a: "Hazır paket yerine ihtiyacınıza göre teklif hazırlıyoruz. Hangi hizmetleri istediğinizi, hedefinizi ve bütçenizi dinledikten sonra size özel kapsamı ve fiyatı iletiyoruz.",
  },
  {
    q: "Reklam için ne kadar bütçe ayırmalıyım?",
    a: "Bütçeyi hedefinize ve sektörünüze göre birlikte belirliyoruz. Küçük bir bütçeyle başlayıp sonuçlara göre büyütmek de mümkün.",
  },
  {
    q: "Ne kadar sürede sonuç alırım?",
    a: "Reklamlarda ilk veriler kampanya başladıktan kısa süre sonra gelmeye başlar. Sosyal medyada kalıcı büyüme ise düzenli çalışmayla zaman içinde oluşur; ilerlemeyi düzenli raporlarla sizinle paylaşırız.",
  },
  {
    q: "Süreç nasıl başlıyor?",
    a: "WhatsApp'tan yazmanız ya da formu doldurmanız yeterli. Tanışma görüşmesinde ihtiyacınızı dinliyor, ardından size özel planı ve teklifi hazırlıyoruz; onayınızla çalışmaya başlıyoruz.",
  },
  {
    q: "Sonuçları nasıl takip edeceğim?",
    a: "Yapılan işleri ve sonuçları düzenli raporlarla paylaşıyor, önümüzdeki dönemin planını sizinle birlikte değerlendiriyoruz.",
  },
];

// Çalışmalarımız: work IVEX made for its clients, from the IVEX Drive folders.
// Each image lives in public/img/calismalar as <file>-600.webp and <file>-1080.webp
// (3:4); a video tile also has <file>-600.mp4 with <file>-600.webp as its poster.
export type Work = { file: string; alt: string; video?: boolean };
export type Case = { slug: string; brand: string; sector: string; summary: string; tags: string[]; works: Work[]; featured: string[] };

export const CASES: Case[] = [
  {
    slug: "mutfella",
    brand: "Mutfella Catering",
    sector: "Kurumsal yemek hizmeti",
    summary: "Mutfak, ekip ve menü çekimleri; günlük paylaşım planı, gönderi ve hikâye tasarımları, kısa videolar.",
    tags: ["Fotoğraf ve video çekimi", "Sosyal medya tasarımı", "İçerik planı"],
    works: [
      { file: "mutfella-post-et-sote", alt: "Mutfella gönderi tasarımı: Püre yatağında et sote" },
      { file: "mutfella-reel", alt: "Mutfella için hazırlanan Günün menüsü kısa videosu", video: true },
      { file: "mutfella-post-biber", alt: "Mutfella gönderi tasarımı: Rengi malzemeden" },
      { file: "mutfella-sos", alt: "Mutfella mutfağından yakın çekim: tencerede etli sebze sote" },
      { file: "mutfella-post-teklif", alt: "Mutfella gönderi tasarımı: Ofisiniz kaç kişi?" },
      { file: "mutfella-post-hijyen", alt: "Mutfella gönderi tasarımı: Hijyen standart, özen ekstra" },
      { file: "mutfella-biber", alt: "Mutfella mutfağından yakın çekim: doğranmış yeşil biber" },
      { file: "mutfella-post-et", alt: "Mutfella gönderi tasarımı: Bol etli, bol özenli" },
      { file: "mutfella-feed-plan", alt: "Mutfella Catering için dokuz günlük paylaşım planı" },
      { file: "mutfella-tepsi", alt: "Mutfella mutfağından yakın çekim: tepside hazırlanan yemek" },
    ],
    featured: ["mutfella-post-et-sote", "mutfella-reel", "mutfella-post-biber", "mutfella-sos"],
  },
  {
    slug: "mekan-sizin",
    brand: "Mekan Sizin",
    sector: "Meyhane",
    summary: "Maç günü gönderileri ve meze fotoğraflarıyla yenilenen Instagram profili; her mezeyi mevkisi ve forma numarasıyla tanıtan Meze Kadrosu serisi.",
    tags: ["Sosyal medya yönetimi", "Gönderi tasarımı", "İçerik serisi"],
    works: [
      { file: "mekan-sizin-profil", alt: "Mekan Sizin Instagram profilinin yeni hâli: maç gönderileri ve meze fotoğrafları" },
      { file: "mekan-sizin-meze-kadrosu", alt: "Mekan Sizin Meze Kadrosu serisinden bir gönderi: Enginar" },
    ],
    featured: [],
  },
  {
    slug: "minah-tekstil",
    brand: "Minah Tekstil",
    sector: "Giyim, Trendyol mağazası",
    summary: "Trendyol mağazası ve sosyal medya için model ve ürün fotoğraf çekimi.",
    tags: ["Ürün ve model çekimi", "İçerik üretimi"],
    works: [
      { file: "minah-sari-ekose", alt: "Minah Tekstil çekimi: sarı ekose gömlek ceket" },
      { file: "minah-cizgili-polo", alt: "Minah Tekstil çekimi: çizgili polo yaka triko" },
      { file: "minah-kravat", alt: "Minah Tekstil çekimi: fuşya triko ve fular detayı" },
      { file: "minah-pembe-ekose", alt: "Minah Tekstil çekimi: pembe ekose fermuarlı gömlek" },
      { file: "minah-tayt", alt: "Minah Tekstil çekimi: gri tayt" },
    ],
    featured: ["minah-sari-ekose", "minah-cizgili-polo", "minah-kravat", "minah-pembe-ekose"],
  },
];

// Referanslar: brands IVEX has worked with, as the owner listed them.
export const REFERENCES: { name: string; sector: string }[] = [
  { name: "Versa Aura", sector: "Giyim" },
  { name: "Mercyla", sector: "Giyim" },
  { name: "Mathilda", sector: "Giyim" },
  { name: "Sayki", sector: "Giyim" },
  { name: "Hatemoğlu", sector: "Giyim" },
  { name: "Minah", sector: "Trendyol giyim mağazası" },
  { name: "Mutfella", sector: "Catering, ev yemekleri" },
  { name: "Mekan Sizin", sector: "Meyhane" },
  { name: "Godiva", sector: "Pastane" },
  { name: "Pencel Art", sector: "Kırtasiye" },
];

// IVEX Yöntemi, as IVEX tells it on its own Instagram.
export const METHOD: { title: string; text: string }[] = [
  { title: "Güçlü senaryo", text: "Durduran, izleten içerik." },
  { title: "Organik izlenme", text: "Reklam vermeden gelen müşteri." },
  { title: "Doğru Meta reklamı", text: "Bütçe, işe yarayana gider." },
];
