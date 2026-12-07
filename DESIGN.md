---
version: 1.0
name: Korkmaz Hukuk Bürosu
description: Denizli merkezli bir hukuk bürosunun sitesi. Basılı bir hukuk dergisi gibi okunur — beyaz ve kemik zemin, siyaha yakın metin, başlıklarda serif, gövdede sakin bir sans. Reklam değil, güvenilir bilgi hissi verir. Tek tema (açık), koyu mod yok.

colors:
  canvas: "#FFFFFF"        # --paper — ana zemin
  canvas-soft: "#F3EFE8"   # --paper-high — kemik: ara bölümler, kutular, üst şeritler
  hairline: "#E6E0D6"      # --paper-line — ayraç çizgileri, kart ve tablo kenarları
  ink: "#1F1D1A"           # --ink / --text — metin, butonlar, tablo başlığı, logo
  ink-soft: "#35322D"      # --ink-soft — buton hover
  muted: "#5F5A53"         # --text-muted — açıklama, etiket, meta
  on-ink: "#FFFFFF"        # koyu zemin üstündeki metin
  # --bronze ve --bronze-deep eski sayfalarda duruyor ama artık #1F1D1A'ya eşit. Bronz/altın renk YOK.

typography:
  serif: '"Newsreader", Georgia, serif'                       # h1–h3, logo kelimesi
  sans: '"Work Sans", ui-sans-serif, system-ui, sans-serif'   # gövde, menü, buton, etiket
  mono: '"IBM Plex Mono", ui-monospace, monospace'            # eski sayfalarda; tasarim.css etiketleri sans'a çeviriyor
  body: { font: sans, size: 16px, lineHeight: 1.6 }
  prose: { font: sans, size: 17px, lineHeight: 1.75, align: justify, hyphens: auto }
  lead: { font: sans, size: 18px, lineHeight: 1.7, color: muted }
  hero-h1: { font: serif, weight: 500, size: "clamp(34px,4.4vw,52px)", lineHeight: 1.1, maxWidth: 15ch }
  article-h1: { font: serif, weight: 500, size: "clamp(28px,4vw,42px)", lineHeight: 1.15 }
  section-h2: { font: serif, weight: 500, size: "clamp(26px,3vw,34px)" }
  prose-h2: { font: serif, weight: 500, size: 24px, topRule: hairline }
  prose-h3: { font: serif, weight: 600, size: 19px }
  card-h3: { font: serif, weight: 500, size: 19px, lineHeight: 1.3 }
  eyebrow: { font: sans, size: 12.5px, case: sentence, tracking: .01em, color: muted }
  meta: { font: sans, size: 13.5px, color: muted }
  button: { font: sans, weight: 600, size: 14.5px }
  nav: { font: sans, weight: 500, size: 14.5–15.5px, color: muted }

rounded:
  default: 2px    # buton, kutu, dilekçe, input
  box: 3–4px      # içindekiler kutusu, hesaplayıcı formu
  round: 50%      # yalnız yüzen telefon/WhatsApp düğmeleri

spacing:
  article-width: 760px   # .wrap (makale, hesaplayıcı)
  site-width: 1200px     # ana sayfa ve liste sayfaları
  gutter: 24–28px
  prose-paragraph: 18px
  prose-h2-top: 44px
  grid-gap: 28px

breakpoints:
  wide-nav: ">=1025px tam logo + menü"
  compact-nav: "861–1024px: logodaki 'HUKUK BÜROSU' gizlenir"
  mobile: "<=860px: hamburger menü, Randevu butonu gizlenir"
  cards-1col: "<=720px"
  small: "<=560px"
---

# Korkmaz Hukuk Bürosu — DESIGN.md

Bu dosya sitenin görsel kurallarının tek kaynağıdır. Kodda karşılığı: `tasarim.css` (ortak katman, her sayfada en son yüklenir) + her sayfanın kendi `<style>` bloğu. Yeni sayfa veya bileşen yapmadan önce buradaki kurallara bakılır; kural değişirse önce bu dosya güncellenir.

## Genel his

- **Dergi, broşür değil.** Bol beyaz alan, ince çizgilerle ayrılmış bölümler, uzun okumaya uygun gövde metni.
- **Tek vurgu rengi siyah.** Renk yerine tipografi, boşluk ve ince çizgi hiyerarşi kurar.
- **Sakin.** Gradyan, gölge, parlama, animasyonlu rozet, emoji, büyük harfli ve harf aralığı açılmış etiket yok.
- **Kişisel ve yerel.** Hero'da avukatın kitaplık önündeki portresi (sepya .12). Stok görsel kullanılmaz.

## Renkler

| Rol | Kod | Nerede |
|---|---|---|
| Zemin | `#FFFFFF` | Sayfa gövdesi |
| Kemik | `#F3EFE8` | Dil/iletişim şeridi, dolandırıcılık uyarısı, içindekiler, dilekçe kutusu, hesaplayıcı formu, "yerel" bölüm |
| Çizgi | `#E6E0D6` | h2 üst çizgisi, kart üst çizgisi, tablo kenarı, ayraçlar |
| Mürekkep | `#1F1D1A` | Tüm metin, birincil buton, tablo başlığı, logo (tamamen siyah) |
| Mürekkep hover | `#35322D` | Buton hover |
| Soluk metin | `#5F5A53` | Lead, eyebrow, meta, menü bağlantıları |

Koyu zemin yalnız footer ve tevkil bandında kullanılır; orada vurgu beyazdır.

## Tipografi

- **Başlıklar Newsreader (serif), ağırlık 500.** h3 makale içinde 600.
- **Gövde Work Sans.** Makale paragrafı 17px / 1.75, iki yana yaslı, heceleme açık.
- **Etiketler (eyebrow, meta, tablo etiketi) Work Sans, cümle düzeninde.** IBM Plex Mono ve BÜYÜK HARF etiketler eski tasarımdan kalma; `tasarim.css` bunları eziyor. Yeni sayfada mono kullanılmaz.
- Başlıklarda `text-wrap: balance`.

## Düzen

- Makale ve araç sayfaları 760px tek sütun; ana sayfa ve listeler 1200px.
- Kart ızgarası: masaüstünde 3 sütun, 720px altında 1 sütun, 28px boşluk.
- **Izgara satırları dolu olmalı.** Kart sayısı 3'ün katı değilse ya kartları tek ızgarada birleştir ya da sütun sayısını karta göre ayarla; yarım boş satır bırakma (Ara 2026: Araçlar sayfası).

## Bileşenler

### Üst kısım (her sayfada aynı sırayla)
1. **Dolandırıcılık uyarısı** — kemik şerit, kapatılabilir.
2. **Dil/iletişim şeridi** — kemik; solda telefon + WhatsApp, sağda TR · EN · DE · AR · RU. Etkin dil siyah kutu, beyaz yazı.
3. **Menü** — solda logo (BK amblemi + "KORKMAZ HUKUK BÜROSU", serif, siyah), sağda bağlantılar ve **Randevu Alın** butonu.
   - Menü sırası: Hakkımızda · Çalışma Alanları (alt menülü) · Makaleler · Araçlar · S.S.S. (yalnız ana sayfa) · İletişim.
   - **En fazla 6 bağlantı, etiketler kısa** (tek kelime tercih edilir). Logo küçülmez (`flex-shrink:0`), buton tek satır (`white-space:nowrap`).
   - Yeni menü bağlantısı tüm sayfalara birlikte eklenir (85+ sayfa); yalnız ana sayfaya eklenmez.

### Butonlar
- **Birincil:** siyah zemin, beyaz yazı, 2px köşe, 11×20px iç boşluk, hover `#35322D`.
- **İkincil (WhatsApp vb.):** şeffaf zemin, siyah yazı, çizgi rengi kenar.
- Yüzen telefon/WhatsApp düğmeleri: siyah daire, sağ alt.

### Makale başı
Eyebrow (alan · dil) → h1 → lead (soluk, 18px) → meta satırı: "Av. Berkay Korkmaz — Denizli Barosu (sicil 3530) · Güncelleme: gün ay yıl".

### Makale gövdesi (`.prose`)
- **h2'ler kullanıcının arayacağı soru biçiminde** ("Maaşımdan ne kadar kesilir?"). Üstünde ince çizgi. `id`'ler yayından sonra değişmez.
- Bağlantılar altı çizili (`text-underline-offset:2px`).
- **İçindekiler (`.toc`)** — kemik kutu, ince kenar, solda 3px siyah çizgi.
- **Dilekçe/örnek kutusu (`.dilekce`)** — kemik zemin, ince kenar, 2px köşe, 15px metin. Her makalede bir örnek dilekçe veya talep bulunur. Arapçada `[dir="rtl"]` hizalama kuralları eklenir.
- **Tablo (`table.data`)** — başlık satırı siyah zemin, beyaz yazı; hücreler ince kenarlı.
- **Kontrol listesi (`.checklist`)** — ✓ işaretli, siyah.
- **SSS** — h3 soru + paragraf cevap; aynı sorular FAQPage JSON-LD'de birebir.
- **Uyarı (`.disclaimer`)** — makale sonunda kısa hukuki uyarı paragrafı (italik `<em>` ile).
- **İlgili yazılar (`.related`)** — üst çizgi, düz liste.

### Kartlar (`.article-card`)
Üstte ince çizgi, 20px iç boşluk; eyebrow (• alan) → serif h3 19px → kısa açıklama → kalın "Devamını Oku →" / "Aracı Aç →". Gölge, arka plan, hover kaldırması yok.

### Formlar ve hesaplayıcılar (`.calc`)
Kemik kutu, beyaz inputlar, ince kenar, 2px köşe; etiket inputun üstünde. Sonuç tablosu `table.data`. Varsayılan değerlerin kaynağı ve tarihi inputun altında küçük soluk metinle yazılır; canlı veri (TCMB kuru) gelirse sessizce güncellenir, kullanıcının yazdığı değer ezilmez.

### Footer
Koyu zemin, beyaz/soluk metin, "KORKMAZ HUKUK" serif kelime. Altında `address.footer-addr`: büro adı, açık adres, telefon, e-posta (her sayfada aynı NAP; Arapçada LTR, sağa yaslı).

## Yap / Yapma

**Yap**
- Yeni sayfayı aynı türdeki mevcut bir sayfadan türet (makale → bir makale; liste → `makaleler.html`; yabancı dil mülk sayfaları → `scripts/build_property_pages.py`).
- `tasarim.css`'i her sayfada `</head>`'ten hemen önce yükle.
- Masaüstü (1100–1280px) ve mobil (375px) görünümü yayından önce kontrol et.
- Başlık ≤65, açıklama ≤160 karakter.

**Yapma**
- Bronz/altın, mavi bağlantı, renkli rozet, gradyan, gölge, parlama, emoji.
- BÜYÜK HARFLİ, harf aralığı açılmış etiketler; mono font.
- Koyu mod (`data-theme="light"` sabit).
- "En iyi", "garanti", ücret, dava sonucu gibi ifadeler (Av.K. m.55, reklam yasağı). "En iyi avukat" yalnız yabancı dil içeriğinde.
- Başka markaların görsel kimliğini taklit etmek.

## Yabancı dil sayfaları
- Aynı şablon ve renkler; menü şimdilik Türkçe kalır.
- Arapça: `dir="rtl"`; tablo sayı sütunu sola, dilekçe ve uyarı kenarları sağa çevrilir.
- Almanca mevcut sayfalar değiştirilmez; yeni DE sayfaları serbest.

## Bilinen boşluklar
- Her sayfanın CSS'i inline; ortak kurallar yalnız `tasarim.css`'te. Eski sayfalarda `--bronze` gibi artık kullanılmayan değişkenler ve mono/BÜYÜK HARF kuralları duruyor, `!important` ile eziliyor. Sayfalar yeni tasarıma taşındıkça bu kalıntılar temizlenecek.
- Kart ızgarası sütun sayısı sabit (3); kart sayısına göre otomatik değil.
