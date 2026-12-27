# Korkmaz Hukuk Bürosu: tasarım kuralları

Görsel kuralların tek kaynağı bu dosyadır. Kodda karşılığı üç dosyadır:

- `korkmaz.css`: bütün stiller. Sayfaların içinde `<style>` bloğu ve `style="…"` yoktur.
- `korkmaz.js`: menü, çerez onayı ve Google Analytics, tıklama ölçümü, talep formu, içindekiler, dipnot, arama.
- `scripts/tasarim.py`: üst bölüm, iletişim alanı, alt bölüm ve çerez bandı; altı dildeki bütün arayüz metinleri.

`tasarim.css`, `fonts/fonts.css` ve Newsreader, Work Sans, IBM Plex yazı tipleri eski tasarıma aittir; artık hiçbir sayfa kullanmaz.

## Fikir

Büronun yeri Denizli. Sitenin ayırt edici tek öğesi bu yerin kendisidir: Laodikeia'nın sütunları (büronun BK amblemindeki sütunla aynı motif) ve yurt dışı sayfalarında Pamukkale. Geri kalan her şey sakindir: lacivert, beyaz, iyi bir serif ve boşluk.

## Renkler

| Değişken | Kod | Nerede |
|---|---|---|
| `--gece` | `#232A45` | Üst bölüm, sayfa başı bandı, birincil buton, süreler bölümü |
| `--gece2` | `#1A2036` | Alt bölüm |
| `--mavi` | `#2F4A86` | Makale içi bağlantılar, liste işaretleri, adım sayıları |
| `--mermer` | `#F2F3F5` | İletişim alanı, kısa cevap ve uyarı kutuları |
| `--cizgi` | `#D3D7DF` | Ayraçlar, tablo çizgileri |
| `--metin` / `--soluk` | `#20263A` / `#565D70` | Metin / ikincil metin |

Krem zemin, bronz, altın ve yeşil kullanılmaz.

## Yazı

- Başlıklar **Brygada 1918**, 400 ağırlık. Gövde **Albert Sans**. İkisi de `/fonts/` içinden gelir, Google'a istek gitmez.
- Albert Sans'ta Kiril ve Arap harfleri yoktur. Rusça gövde ve Arapça sayfalar sistem yazı tipine düşer.
- Makale metni 18px, satır en fazla 720px, paragraflar ve maddeler iki yana yaslı (Berkay isteği, 27 Ara 2026).
- Başlıklar cümle düzenindedir. BÜYÜK HARFLİ etiket, başlık üstü küçük etiket ve orta noktayla ayrılmış bilgi satırı yoktur.

## Düzen

- Köşeler düzdür, gölge yalnızca açılan menü, çerez bandı ve dipnot kutusunda vardır.
- İç sayfa sırası: bant (konum, h1, giriş, yazar ve tarih) → makale → iletişim alanı → alt bölüm.
- 1080px üstünde solda içindekiler, 1360px üstünde sağda ilgili yazılar görünür. Mobilde içindekiler açılır kutudur.
- Mobilde kaydırınca altta "Telefonla arayın / WhatsApp" çubuğu çıkar.
- Bandın fotoğrafı: icra, iş ve kira için cadde; aile, ceza ve miras için tapınak; yurt dışı ve yabancı dil için Pamukkale.

## Makale yazarken

- h2'ler kullanıcının arayacağı soru biçimindedir. `id`'ler yayından sonra değişmez. `iletisim` kimliği ortak iletişim alanına ayrılmıştır, makale içinde kullanılmaz.
- SSS: `<div class="sss"><details><summary>Soru</summary><div><p>Cevap</p></div></details></div>`. Aynı sorular FAQPage JSON-LD'de birebir bulunur.
- Tablo `<div class="tablo">` içine konur. Hazır bileşenler: `.dogrudan-cevap`, `.callout`, `.callout.warn`, `.checklist`, `.dilekce`, `.dipnot`, `.refs`, `.cta`, `.related`, `.kt-calc`, `.calc`.
- Başlık en fazla 65, açıklama en fazla 160 karakter.
- Yeni yazı yayınlanınca `makaleler.html` ve ana sayfada konusunun altına kendiliğinden eklenir. Konu, sayfa başındaki konum satırından, yoksa dosya adından bulunur. Başka yere koymak için listeye elle ekleyin; elle eklenene dokunulmaz.

## Dil geçişleri

- Dil menüsü sayfayı çevirmez: aynı yazı o dilde varsa ona, yoksa o dilde yayınlanmış yazıların listesine götürür.
- Eşleşmenin kaynağı `<head>` içindeki `hreflang` satırlarıdır; iki sayfa da birbirini göstermelidir.
- Listeler, menüler ve "şu dillerde de var" satırları her yayında kendiliğinden yenilenir (`scripts/yenile.py`, Netlify çalıştırır). Elle bir şey yapmak gerekmez.

## İletişim formu

Bütün sayfalarda aynı Netlify formudur (`name="iletisim"`). Alan adları (`subject`, `ilgili_alan`, `ad`, `telefon`, `mesaj`) her dilde aynı kalır; `ilgili_alan` ziyaretçinin hangi sayfadan yazdığını gösterir.

## Meslek kuralları (TBB Reklam Yasağı Yönetmeliği)

"En iyi", "uzman", "garanti", dava sonucu, müvekkil yorumu ve referans yazılmaz. Ücret vaadi verilmez.

## Fotoğraf hakları

Alt bölümdeki atıf satırı kaldırılamaz; lisans şartıdır.

- Tapınak: Haluk Comertel, CC BY 3.0. Gökyüzündeki toz lekeleri temizlendi.
- Cadde: A. Savin, Free Art License.
- Pamukkale: Vadim Istratov, CC BY 2.0.

Üçü de Wikimedia Commons'tan alınmış, yeniden boyutlandırılıp WebP'ye çevrilmiştir. Dosyalar `gorseller/tasarim/` içindedir.
