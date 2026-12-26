"""Diller arası geçişleri yeniden kurar. Yabancı dilde bir sayfa eklenince veya silinince çalıştırın:

    python scripts/diller.py

- Üst menü ve alt bölümdeki dil bağlantıları: aynı yazı o dilde varsa ona, yoksa o dildeki yazı listesine.
- Karşılama sayfalarında o dildeki yazıların listesi (#yazilar).
- Yazı başlığının altında "bu yazı şu dillerde de var" satırı (kaynağı <head> içindeki hreflang).
- makaleler.html içinde "Diğer dillerde" bölümü.
"""
import re, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import tasarim as T
KOK = pathlib.Path(__file__).resolve().parent.parent
DISI = {u.lstrip('/') for u in T.KARSILAMA.values()} | T.BURO
BASLIK = {'en': 'Guides and calculators in English', 'de': 'Ratgeber und Rechner auf Deutsch', 'fr': 'Guides en français et en anglais', 'ru': 'Статьи и калькулятор на русском', 'ar': 'مقالات وحاسبة باللغة العربية'}
TR_AD = {'en': 'İngilizce', 'de': 'Almanca', 'fr': 'Fransızca', 'ru': 'Rusça', 'ar': 'Arapça'}

def oku(p): return p.read_bytes().decode('utf-8')
S = {}
for p in sorted([*KOK.glob('*.html'), *(q for d in T.KARSILAMA for q in (KOK / d).glob('*.html'))]):
    t = oku(p)
    m = re.search(r'<html[^>]*lang="(\w\w)', t)
    if m and '<main id="icerik">' in t: S[p.relative_to(KOK).as_posix()] = (m[1], t)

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
        t, n = re.subn(r'(<div class="article-head">(?:(?!</div>).)*)</div>', lambda m: m[1] + s + '</div>', t, count=1, flags=re.S)
        assert n, ad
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

if __name__ == '__main__':
    n = 0
    for ad, (dil, t) in S.items():
        y = isle(ad, dil, t)
        assert isle(ad, dil, y) == y, ad
        if y != t: (KOK / ad).write_bytes(y.encode('utf-8')); n += 1
    print(len(S), 'sayfa tarandı,', n, 'sayfa güncellendi')
    for k in BASLIK: print(k, len(yazilar(k)), [b for _, b in yazilar(k)])
