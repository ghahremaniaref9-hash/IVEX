// Shared site content: contact details and the service catalogue. The service
// pages, the home/about service lists and the menus are all rendered from here.

export const SITE_URL = "https://ivexco.com.tr";
export const WHATSAPP = "905559647534";
export const EMAIL = "ivex.co.tr@gmail.com";
export const INSTAGRAM = "https://www.instagram.com/ivex.tr/";
export const ADDRESS_HTML = "Fulya Mah., Şişli,<br />İstanbul, Türkiye";

// Animated card art for each service (see serviceArt in layout.ts).
export type Visual = "social" | "ads" | "ai" | "shop" | "content" | "video" | "web" | "strategy" | "influencer";

export type Service = {
  slug: string;
  name: string;
  /** One line for lists. */
  short: string;
  /** Opening paragraph on the service page. */
  lead: string;
  items: string[];
  audience: string;
  visual: Visual;
  /** Takes two columns in the services grid. */
  wide?: boolean;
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
    visual: "social",
    wide: true,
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
    visual: "content",
  },
  {
    slug: "reklam",
    name: "Dijital Pazarlama · Reklam",
    short: "Meta, Google ve TikTok'ta hedefe göre kurgulanan, düzenli takip edilen kampanyalar.",
    lead: "Dijital pazarlama planınızı kuruyor; Instagram, Facebook, Google ve TikTok'ta hedef kitlenize göre kurgulanan reklam kampanyaları hazırlıyoruz. Bütçenizi düzenli takip ediyor, işe yarayanı büyütüyoruz.",
    items: [
      "Dijital pazarlama planı, hedef kitle ve bütçe",
      "Instagram ve Facebook (Meta) reklamları",
      "Google Arama ve Haritalar reklamları",
      "TikTok reklamları",
      "Reklam görseli ve metni hazırlığı",
      "WhatsApp, arama ve form dönüşümlerinin takibi, raporlama",
    ],
    audience: "Daha fazla müşteriye ulaşmak, WhatsApp ya da telefondan daha çok talep almak isteyen işletmeler.",
    visual: "ads",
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
    visual: "strategy",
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
    visual: "web",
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
    visual: "video",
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
    visual: "influencer",
  },
  {
    slug: "ai-destekli-e-ticaret",
    name: "AI Destekli E-ticaret",
    short: "Yapay zekâ ile ürün görselleri, açıklamalar ve daha hızlı büyüyen bir online mağaza.",
    lead: "ChatGPT, Claude ve görsel üretim araçlarını e-ticaret sürecinize yerleştiriyoruz. Ürün görsellerinden açıklamalara, kampanya metinlerinden müşteri mesajlarına kadar işleri hızlandırıyor; mağazanızı daha az emekle daha çok satan bir yapıya kavuşturuyoruz.",
    items: [
      "Yapay zekâ destekli ürün ve kampanya görselleri",
      "Arama motoruna uygun ürün başlığı ve açıklamaları",
      "Kampanya, e-posta ve sosyal medya metinleri",
      "Müşteri soruları için hazır yanıtlar ve WhatsApp akışları",
      "Shopify, Trendyol ve pazar yeri listeleme desteği",
      "Satış verisine göre ürün ve kampanya önerileri",
    ],
    audience: "Online satış yapan ya da yapmaya hazırlanan; ürün sayısı arttıkça görsel, metin ve müşteri iletişimine yetişmekte zorlanan markalar.",
    visual: "ai",
  },
  {
    slug: "shopify",
    name: "Shopify Partner",
    short: "Shopify mağaza kurulumu, tema tasarımı, ödeme ve kargo ayarları.",
    lead: "Shopify Partner olarak mağazanızı sıfırdan kuruyor ya da mevcut mağazanızı yeniliyoruz. Tema tasarımından ürün yüklemeye, ödeme ve kargo ayarlarından reklam bağlantılarına kadar satışa hazır bir mağaza teslim ediyoruz.",
    items: [
      "Shopify mağaza kurulumu ve alan adı bağlantısı",
      "Markaya özel tema tasarımı ve düzenlemesi",
      "Ürün, kategori ve koleksiyon yükleme",
      "Ödeme, kargo ve vergi ayarları",
      "Meta, Google ve TikTok satış kanalı bağlantıları",
      "Mağaza yönetimi eğitimi ve teknik destek",
    ],
    audience: "Kendi markasıyla online satışa başlamak, pazar yerlerine bağımlılığını azaltmak ya da yurt dışına satış yapmak isteyen markalar.",
    visual: "shop",
    wide: true,
  },
];

// The grid order: social media and ads first, then the two e-commerce services.
const ORDER = ["sosyal-medya-yonetimi", "reklam", "ai-destekli-e-ticaret", "shopify", "icerik-uretimi", "video-ve-tiktok", "web-tasarim", "marka-stratejisi", "influencer-marketing"];
SERVICES.sort((a, b) => ORDER.indexOf(a.slug) - ORDER.indexOf(b.slug));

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
    a: "Sosyal medya yönetimi, dijital pazarlama ve reklam, AI destekli e-ticaret, Shopify mağaza kurulumu, içerik üretimi, video ve TikTok, web tasarım, marka stratejisi ve influencer marketing. Tek bir hizmet alabilir ya da hepsini uçtan uca tek ekibe bırakabilirsiniz.",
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

// Çalışmalarımız: one piece per client, from the IVEX Drive folders. Images live in
// public/img/calismalar as <file>-600.webp and <file>-1080.webp (3:4); the hero's video
// also has <file>-600.mp4 with <file>-600.webp as its poster.
export type Work = { file: string; alt: string };
export type Case = { slug: string; brand: string; sector: string; summary: string; tags: string[]; cover: Work };

export const CASES: Case[] = [
  {
    slug: "mutfella",
    brand: "Mutfella Catering",
    sector: "Kurumsal yemek hizmeti",
    summary: "Mutfak, ekip ve menü çekimleri; günlük paylaşım planı, gönderi ve hikâye tasarımları, kısa videolar.",
    tags: ["Fotoğraf ve video", "Sosyal medya tasarımı", "İçerik planı"],
    cover: { file: "mutfella-post-et-sote", alt: "Mutfella gönderi tasarımı: Püre yatağında et sote" },
  },
  {
    slug: "minah-tekstil",
    brand: "Minah Tekstil",
    sector: "Giyim, Trendyol mağazası",
    summary: "Trendyol mağazası ve sosyal medya için model ve ürün fotoğraf çekimi.",
    tags: ["Ürün ve model çekimi", "İçerik üretimi"],
    cover: { file: "minah-sari-ekose", alt: "Minah Tekstil çekimi: sarı ekose gömlek ceket" },
  },
  {
    slug: "mekan-sizin",
    brand: "Mekan Sizin",
    sector: "Meyhane",
    summary: "Maç günü gönderileri ve meze fotoğraflarıyla yenilenen Instagram profili, Meze Kadrosu serisi.",
    tags: ["Sosyal medya yönetimi", "Gönderi tasarımı"],
    cover: { file: "mekan-sizin-profil", alt: "Mekan Sizin Instagram profilinin yeni hâli: maç gönderileri ve meze fotoğrafları" },
  },
];

// Home hero: three more pieces floating beside the headline (the middle one is a video).
export const HERO_WORKS: (Work & { video?: boolean })[] = [
  { file: "minah-cizgili-polo", alt: "Minah Tekstil çekimi: çizgili polo yaka triko" },
  { file: "mutfella-reel", alt: "Mutfella için hazırlanan Günün menüsü kısa videosu", video: true },
  { file: "mekan-sizin-meze-kadrosu", alt: "Mekan Sizin Meze Kadrosu serisinden bir gönderi: Enginar" },
];

// Experience, as IVEX states it.
export const STATS: { value: number; suffix: string; label: string }[] = [
  { value: 6, suffix: " yıl", label: "tecrübe" },
  { value: 150, suffix: "+", label: "proje deneyimi" },
  { value: 10, suffix: "", label: "referans marka" },
];

// Referanslar: brands IVEX has worked with, as the owner listed them.
/** A supplied wordmark: white on transparent, in public/img/markalar/<file>.webp (w × h in pixels). */
export type Logo = { file: string; w: number; h: number };

export const REFERENCES: { name: string; sector: string; logo?: Logo }[] = [
  { name: "Versa Aura", sector: "Giyim" },
  { name: "Mercyla", sector: "Giyim" },
  { name: "Mathilda", sector: "Giyim", logo: { file: "mathilda", w: 1059, h: 117 } },
  { name: "Sayki", sector: "Giyim", logo: { file: "sayki", w: 574, h: 140 } },
  { name: "Hatemoğlu", sector: "Giyim", logo: { file: "hatemoglu", w: 951, h: 135 } },
  { name: "Minah", sector: "Trendyol giyim mağazası" },
  { name: "Mutfella", sector: "Catering, ev yemekleri" },
  { name: "Mekan Sizin", sector: "Meyhane" },
  { name: "Godiva", sector: "Pastane", logo: { file: "godiva", w: 564, h: 140 } },
  { name: "Pencel Art", sector: "Kırtasiye" },
];

// IVEX Yöntemi, as IVEX tells it on its own Instagram.
export const METHOD: { title: string; text: string }[] = [
  { title: "Güçlü senaryo", text: "Durduran, izleten içerik." },
  { title: "Organik izlenme", text: "Reklam vermeden gelen müşteri." },
  { title: "Doğru Meta reklamı", text: "Bütçe, işe yarayana gider." },
];
