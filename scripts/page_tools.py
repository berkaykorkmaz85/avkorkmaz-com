import importlib.util, pathlib
_spec = importlib.util.spec_from_file_location('b', pathlib.Path(__file__).with_name('build_property_pages.py'))
B = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(B)

SLUG = 'en/legal-calculators.html'
TITLE = 'Free Legal Calculators for Turkey | Korkmaz Law'
DESC = 'Free calculators for foreigners dealing with Turkish law: estimate the official costs of buying property in Turkey, in English, Russian, German and Arabic.'

ARTICLE = r'''  <div class="wrap article-head">
    <p class="eyebrow">Tools · English</p>
    <h1>Legal Calculators</h1>
    <p class="lead">Free tools that turn the official rates and rules of Turkish law into a quick estimate. Each tool links to the guide that explains the rules behind it.</p>
    <p class="meta">Att. Berkay Korkmaz — Denizli Bar Association (Reg. No: 3530)</p>
  </div>

  <div class="wrap prose">
    <h2 id="property-cost">How much does it cost to buy property in Turkey?</h2>
    <p>The <a class="inline" href="/en/property-cost-calculator.html">property cost calculator</a> estimates the title deed fee and the other official costs of a purchase. It also shows the conditions for citizenship and residence permit purchases, a document checklist and the steps of the transaction. The calculator is available in four languages:</p>
    <ul>
      <li><a class="inline" href="/en/property-cost-calculator.html">English: Property Cost Calculator</a></li>
      <li><a class="inline" href="/ru/kalkulyator-pokupki-nedvizhimosti.html" lang="ru">Русский: калькулятор расходов на покупку недвижимости</a></li>
      <li><a class="inline" href="/de/kostenrechner-immobilienkauf-tuerkei.html" lang="de">Deutsch: Kostenrechner für den Immobilienkauf</a></li>
      <li><a class="inline" href="/ar/hasibat-takalif-shiraa-aqar.html" lang="ar" dir="rtl">العربية: حاسبة تكاليف شراء العقار</a></li>
    </ul>
    <p>Before you pay a deposit, read our guides <a class="inline" href="/en/buying-property-in-turkey.html">Buying Property in Turkey as a Foreigner</a> and <a class="inline" href="/en/check-title-deed-before-buying-property-in-turkey.html">How to Check a Title Deed in Turkey Before You Buy</a>.</p>

    <h2 id="how-reliable">How reliable are the results?</h2>
    <p>The tools use the official rates and amounts in force on the date shown on each tool. They give an estimate, not legal advice: the Land Registry, the tax office or the court applies the rules to the facts of your case. Items that depend on a private provider, such as a valuation report, appear as “varies” without an assumed amount.</p>

    <h2 id="more-tools">Will more calculators be added?</h2>
    <p>Yes. We add new tools to this page as we publish them. If you need help with a specific case, write to us at <a class="inline" href="mailto:info@avkorkmaz.com">info@avkorkmaz.com</a> or <a class="inline" href="https://wa.me/905071945550" rel="noopener">on WhatsApp</a>.</p>

    <div class="related">
      <h2>Related</h2>
      <ul>
        <li><a href="/en/buying-property-in-turkey.html">Buying Property in Turkey as a Foreigner</a></li>
        <li><a href="/en/selling-inherited-property-in-turkey-from-abroad.html">Selling Inherited Property in Turkey from Abroad</a></li>
        <li><a href="/english-speaking-lawyer-denizli.html">English-Speaking Lawyer in Denizli</a></li>
        <li><a href="/hesaplama-araclari.html" lang="tr">Türkçe: Hesaplama Araçları</a></li>
      </ul>
    </div>
  </div>
'''

PAGE = dict(slug=SLUG, title=TITLE, desc=DESC, article=ARTICLE, lang='en',
    ldjson=[{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Legal Calculators", "url": "https://avkorkmaz.com/" + SLUG, "inLanguage": "en",
             "hasPart": [{"@type": "WebApplication", "name": "Property Cost Calculator", "url": "https://avkorkmaz.com/en/property-cost-calculator.html", "applicationCategory": "FinanceApplication", "operatingSystem": "Any"}]},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://avkorkmaz.com/english-speaking-lawyer-denizli.html"},
                {"@type": "ListItem", "position": 2, "name": "Legal Calculators", "item": "https://avkorkmaz.com/" + SLUG}]}])
