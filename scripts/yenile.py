"""Yazı listelerini ve diller arası geçişleri yeniden kurar.

Netlify bunu her yayında kendiliğinden çalıştırır (netlify.toml, [build] command); elle bir şey yapmak gerekmez.
Yeni bir yazı eklemek için sayfayı depoya göndermek yeterlidir. Bilgisayarda denemek için: python scripts/yenile.py

- Dil menüleri: aynı yazı o dilde varsa ona, yoksa o dildeki yazı listesine.
- Karşılama sayfalarında o dildeki yazıların listesi (#yazilar).
- Yazı başlığının altında "şu dillerde de var" satırı. Kaynağı <head> içindeki hreflang; tek taraflı yazılmışsa karşı sayfaya da eklenir.
- makaleler.html içinde "Diğer dillerde" bölümü.
- Listede olmayan yeni Türkçe yazılar makaleler.html ile ana sayfada konusunun altına eklenir. Elle eklenenlere dokunulmaz.

Bir sayfa okunamazsa atlanır, yayın durmaz.
"""
import re, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import tasarim as T
KOK = pathlib.Path(__file__).resolve().parent.parent
DISI = {u.lstrip('/') for u in T.KARSILAMA.values()} | T.BURO
BASLIK = {'en': 'Guides and calculators in English', 'de': 'Ratgeber und Rechner auf Deutsch', 'fr': 'Guides en français et en anglais', 'ru': 'Статьи и калькулятор на русском', 'ar': 'مقالات وحاسبة باللغة العربية'}
TR_AD = {'en': 'İngilizce', 'de': 'Almanca', 'fr': 'Fransızca', 'ru': 'Rusça', 'ar': 'Arapça'}

def oku(p): return p.read_bytes().decode('utf-8', 'replace')
S = {}
for p in sorted([*KOK.glob('*.html'), *(q for d in T.KARSILAMA for q in (KOK / d).glob('*.html'))]):
    t = oku(p)
    m = re.search(r'<html[^>]*lang="(\w\w)', t)
    if m and m[1] in T.L and re.search(r'<h1\b', t) and '</head>' in t: S[p.relative_to(KOK).as_posix()] = (m[1], t)

SITE = 'https://avkorkmaz.com/'
def karsiliklar(t): return dict(re.findall(r'<link rel="alternate" hreflang="(\w\w)" href="https://avkorkmaz\.com/([^"]*)"', t))
def hreflang_tamamla():
    """Silinmiş sayfaya giden hreflang'ı kaldırır, tek taraflı olanı karşı sayfaya da yazar."""
    for ad, (dil, t) in list(S.items()):
        for k, h in karsiliklar(t).items():
            if h and h not in S:
                S[ad] = (dil, re.sub(rf'[ \t]*<link rel="alternate" hreflang="[\w-]+" href="{re.escape(SITE + h)}">\r?\n?', '', S[ad][1]))
            elif h and h != ad and S[h][0] == k:
                y = S[h][1]; e = f'<link rel="alternate" hreflang="{{}}" href="{SITE}{{}}">\n'
                ek = ''.join(e.format(d, a) for d, a in ((k, h), (dil, ad)) if d not in karsiliklar(y))
                if ek: S[h] = (k, y.replace('</head>', ek + '</head>', 1))

# --- Türkçe yazıların konu listeleri ---
LISTESIZ = T.BURO | {'makaleler.html', 'calisma-alanlari.html', 'hesaplama-araclari.html', 'denizli-tevkil-avukati.html', 'denizli-ilcelerinde-avukat.html'}
YOL_KONU = {'İcra ve iflas': 'İcra ve borç', 'İş hukuku': 'İş', 'Aile hukuku': 'Aile', 'Miras hukuku': 'Miras', 'Kira ve gayrimenkul': 'Kira ve konut', 'Ceza hukuku': 'Ceza ve trafik'}
KELIME = [('Miras', 'miras|veraset|vasiyet|tereke'), ('Aile', 'bosan|nafaka|velayet|ziynet|nisan|evlilik|tenfiz'), ('Kira ve konut', 'kira|tahliye|depozito|muteahhit|daire|aidat|tapu'),
          ('İş', 'kidem|ihbar-taz|isten|ise-|isci|isveren|mobbing|fazla-mesai|is-kazasi|kovul'), ('Tüketici', 'tuketici|ayip|urun|iade|garanti|abonelik|ikinci-el'),
          ('Ceza ve trafik', 'ceza|sanik|supheli|uzlasma|tutuk|hakaret|dolandir|sucu|suclar|trafik'), ('İcra ve borç', 'icra|haciz|haczi|haczed|borc|senet|takip|takib|kefil|alacak|itiraz')]

def konu(ad, t):
    if re.fullmatch(r'denizli-.*avukat.*', ad[:-5]): return 'Hizmetlerimiz'
    y = re.search(r'<nav class="yol".*?</nav>', t, re.S)
    for b in reversed(re.findall(r'<a [^>]*>(.*?)</a>', y[0], re.S) if y else []):
        if T.duz(b) in YOL_KONU: return YOL_KONU[T.duz(b)]
    return next((k for k, r in KELIME if re.search(r, ad)), 'Güncel konular ve bülten')

def tr_listeleri():
    """Listelerde olmayan yeni Türkçe yazıları konusunun başına ekler."""
    for liste, bas, satir in (('makaleler.html', r'(<section class="kume" id="[^"]*"><h2>{}</h2><ul class="liste">)', '<li><h3><a href="/{}">{}</a></h3><p>{}</p></li>'),
                              ('index.html', r'(<details><summary>{}</summary><div><ul class="liste">)', '<li><a href="/{}">{}</a></li>')):
        if liste not in S: continue
        t = S[liste][1]
        govde = re.search(r'<main.*?</main>', t, re.S)[0] if '<main' in t else t
        for ad, (dil, y) in S.items():
            if dil != 'tr' or ad in LISTESIZ or 'noindex' in y[:y.index('</head>')] or re.search(rf'href="(?:{SITE}|/)?{re.escape(ad)}["#]', govde): continue
            h1 = html.escape(T.duz(re.search(r'<h1[^>]*>(.*?)</h1>', y, re.S)[1]), quote=False)
            ozet = re.search(r'<meta name="description" content="([^"]*)"', y)
            yeni, n = re.subn(bas.format(re.escape(konu(ad, y))), lambda m: m[1] + satir.format(ad, h1, ozet[1] if ozet else ''), t, count=1)
            if n: t = yeni; print('listeye eklendi:', liste, ad, '->', konu(ad, y))
        S[liste] = ('tr', t)

def yazilar(dil):
    """[(adres, başlık)]: menüdeki sıra, sonra menüde olmayanlar."""
    tam = {'/' + f: re.sub(r'\s*\([^()]*2\d{3}\)\s*$', '', T.duz(re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S)[1])) for f, (d, t) in S.items() if d == dil and f not in DISI}
    ilk = {u: b.split(':')[0] for u, b in tam.items()}
    kisa = {u: ilk[u] if len(ilk[u]) >= 35 and list(ilk.values()).count(ilk[u]) == 1 else b for u, b in tam.items()}
    sira = [u for u, _ in T.L[dil]['hizmet'] + T.L[dil]['link'] if u in kisa]
    return [(u, kisa[u]) for u in sira + [u for u in kisa if u not in sira]]

def ogeler(o): return ''.join(f'<li>{T.A(u, html.escape(b, quote=False))}</li>' for u, b in o)

def isle(ad, dil, t):
    bas = t[:t.index('</head>')]
    for u, _, ek in T.esler(bas, dil, ad):
        k = re.search(r'lang="(\w\w)"', ek)[1]
        def yaz(m): return re.sub(rf'<a href="[^"]*" lang="{k}" hreflang="{k}"( aria-current="page")?>', T.A(u, '', ek)[:-4].replace('\\', ''), m[0])
        t = re.sub(r'<details class="dil">.*?</details>|<footer class="son">.*?</footer>', yaz, t, flags=re.S)
    t = re.sub(r'<p class="baska">.*?</p>', '', t)
    if ad not in T.BURO and (s := T.baska(bas, dil, ad)):
        t = re.sub(r'(<div class="article-head">(?:(?!</div>).)*)</div>', lambda m: m[1] + s + '</div>', t, count=1, flags=re.S)
    if dil != 'tr' and '/' + ad == T.KARSILAMA[dil]:
        o = yazilar(dil) + [(u, b) for u, b in T.L[dil]['hizmet'] if not u.startswith(f'/{dil}/')]
        t = re.sub(r'<section class="yazilar".*?</section>', '', t, flags=re.S)
        t = t.replace('<div class="sayfa', f'<section class="yazilar" id="yazilar"><h2>{BASLIK[dil]}</h2><ul class="liste">{ogeler(o)}</ul></section><div class="sayfa', 1)
    if ad == 'makaleler.html':
        t = re.sub(r'<section class="kume" id="k-diger-diller">.*?</section>|<a href="#k-diger-diller">.*?</a>', '', t, flags=re.S)
        ic = ''.join(f'<div class="dilde" data-ad="{TR_AD[k]}"><h3 lang="{k}">{b}</h3><ul class="liste" lang="{k}"{" dir=" + chr(34) + "rtl" + chr(34) if k == "ar" else ""}>{ogeler(yazilar(k))}</ul></div>' for k, b, _ in T.DIL if k != 'tr')
        t = t.replace('<p id="araBos"', f'<section class="kume" id="k-diger-diller"><h2>Diğer dillerde</h2><div>{ic}</div></section><p id="araBos"', 1)
        t = re.sub(r'(<nav class="konular".*?)</nav>', r'\1<a href="#k-diger-diller">Diğer dillerde</a></nav>', t, count=1, flags=re.S)
    return t

def calistir():
    eski = {ad: t for ad, (_, t) in S.items()}
    hreflang_tamamla(); hreflang_tamamla()  # ikinci tur, yeni eklenen eşlerin kendi etiketini tamamlar
    tr_listeleri()
    n = 0
    for ad, (dil, t) in list(S.items()):
        try: y = isle(ad, dil, t)
        except Exception as e: print('atlandı:', ad, repr(e)); continue
        if y != eski[ad]: (KOK / ad).write_bytes(y.encode('utf-8')); n += 1
    print(len(S), 'sayfa tarandı,', n, 'sayfa güncellendi;', ', '.join(f'{k} {len(yazilar(k))}' for k in BASLIK))

if __name__ == '__main__': calistir()
