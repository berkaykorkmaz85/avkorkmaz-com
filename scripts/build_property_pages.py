"""Builds the English property pages from the site's English article template.
Copies <head> from a page in the same language; header, contact area, footer and article layout come from tasarim.py.
extra_css is no longer used: component styles live in /korkmaz.css.
Most published pages were edited by hand after they were built, so an existing file is only replaced with --uzerine-yaz."""
import re, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tasarim as T
ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATES = {'en': 'en/divorce-in-turkey-for-foreigners.html', 'ru': 'ru/razvod-v-turtsii.html', 'de': 'de/geerbte-immobilie-tuerkei-verkaufen-aus-dem-ausland.html', 'ar': 'ar/muhami-fi-turkiya.html'}
# language versions of each page, for hreflang (x-default = en)
VERSIONS = {
    'guide': {'en': 'en/buying-property-in-turkey.html', 'ru': 'ru/pokupka-nedvizhimosti-v-turtsii.html', 'de': 'de/immobilienkauf-tuerkei-auslaender.html', 'ar': 'ar/shiraa-aqar-fi-turkiya.html'},
    'deed': {'en': 'en/check-title-deed-before-buying-property-in-turkey.html', 'ru': 'ru/proverka-tapu-pered-pokupkoy.html', 'de': 'de/grundbuch-pruefen-vor-immobilienkauf-tuerkei.html', 'ar': 'ar/fahs-sanad-al-tabu-qabl-al-shiraa.html'},
    'calc': {'en': 'en/property-cost-calculator.html', 'ru': 'ru/kalkulyator-pokupki-nedvizhimosti.html', 'de': 'de/kostenrechner-immobilienkauf-tuerkei.html', 'ar': 'ar/hasibat-takalif-shiraa-aqar.html'},
}

def page(slug, title, desc, ldjson, article, extra_css='', extra_js='', lang='en', group=None):
    tpl_path = TEMPLATES[lang]
    t = (ROOT / tpl_path).read_text(encoding='utf-8')
    url = f'https://avkorkmaz.com/{slug}'
    assert len(title) <= 65 and len(desc) <= 160, (len(title), len(desc))
    t = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', t, count=1)
    t = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + desc, t, count=1)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, t, count=1)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, t, count=1)
    t = t.replace('https://avkorkmaz.com/' + tpl_path, url)
    t = re.sub(r'<link rel="alternate" hreflang="[^"]+"[^>]*>\n', '', t)
    if group:
        v = VERSIONS[group]
        alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="https://avkorkmaz.com/{u}">\n' for l, u in v.items())
        alts += f'<link rel="alternate" hreflang="x-default" href="https://avkorkmaz.com/{v["en"]}">\n'
        t = t.replace('<link rel="canonical"', alts + '<link rel="canonical"', 1)
    # replace all JSON-LD blocks with the page's own
    blocks = re.findall(r'<script type="application/ld\+json">.*?</script>\n?', t, flags=re.S)
    first = t.index(blocks[0])
    for b in blocks: t = t.replace(b, '', 1)
    ld = ''.join(f'<script type="application/ld+json">\n{json.dumps(x, ensure_ascii=False, indent=2)}\n</script>\n' for x in ldjson)
    t = t[:first] + ld + t[first:]
    bas = T.bas_temizle(re.search(r'<head>(.*?)</head>', t, flags=re.S).group(1))
    betik = f'<script>\n{extra_js}\n</script>\n' if extra_js else ''
    yasal = slug in ('en/privacy-notice.html', 'en/thank-you.html')
    t = T.sayfa(slug, lang, bas, article, yol=[(T.KARSILAMA[lang], T.L[lang]['alt'][0][1])], foto='pamukkale', betik=betik,
                form='name="consultation-' not in article, ilet_var=not yasal)
    hedef = ROOT / slug
    if hedef.exists() and '--uzerine-yaz' not in sys.argv:
        raise SystemExit(f'{slug} zaten var ve elle düzenlenmiş olabilir. Üzerine yazmak için --uzerine-yaz ekleyin.')
    hedef.write_text(t, encoding='utf-8')
    [json.loads(x) for x in re.findall(r'ld\+json">(.*?)</script>', t, re.S)]
    print('wrote', slug)

def crumbs(name, slug):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://avkorkmaz.com/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"https://avkorkmaz.com/{slug}"}]}

if __name__ == '__main__':
    import importlib.util
    for mod in [a for a in sys.argv[1:] if not a.startswith('--')]:
        spec = importlib.util.spec_from_file_location('m', ROOT / 'scripts' / mod); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        page(**m.PAGE)
