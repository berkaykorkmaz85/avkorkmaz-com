SLUG = 'en/thank-you.html'

ARTICLE = r'''  <div class="wrap article-head">
    <p class="eyebrow">Consultation request · English</p>
    <h1>Thank you, we have received your message</h1>
    <p class="meta">Korkmaz Hukuk Bürosu — Att. Berkay Korkmaz</p>
  </div>
  <div class="wrap prose">
    <p class="lead">We will reply to you in writing, in English, within one day at the latest.</p>
    <p>Our reply comes to the e-mail address you entered in the form. If you do not see it, please check your spam or junk folder.</p>
    <p>Please do not send case documents, health data or criminal records by e-mail yet. After the initial consultation we agree on a secure way to share them.</p>
    <p>If your matter is urgent, you can also write to us on <a class="inline" href="https://wa.me/905071945550" rel="noopener">WhatsApp</a> or by e-mail at <a class="inline" href="mailto:info@avkorkmaz.com">info@avkorkmaz.com</a>.</p>
    <p><a class="btn btn-primary" href="/en/property-cost-calculator.html">Back to the calculator</a> &nbsp; <a class="inline" href="/english-speaking-lawyer-denizli.html">About our office</a></p>
  </div>'''

# GA4 conversion: fires only if analytics consent loaded gtag
JS = r'''if(typeof window.gtag==='function'){window.gtag('event','danisma_formu_gonderildi',{form:'consultation-en'});}'''

PAGE = dict(
    slug=SLUG,
    title='Thank You | Korkmaz Law',
    desc='We have received your consultation request and will reply in writing, in English, within one day at the latest.',
    ldjson=[{"@context": "https://schema.org", "@type": "WebPage", "name": "Thank you", "url": "https://avkorkmaz.com/" + SLUG, "inLanguage": "en"}],
    article=ARTICLE,
    extra_js=JS,
)

if __name__ == '__main__':
    import sys, pathlib
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from build_property_pages import page, ROOT
    page(**PAGE)
    p = ROOT / SLUG
    t = p.read_text(encoding='utf-8')
    assert t.count('<meta name="robots" content="index, follow">') == 1
    p.write_text(t.replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex, follow">'), encoding='utf-8')
