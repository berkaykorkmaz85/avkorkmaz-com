import json, pathlib, html
ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / 'data/property-config.json').read_text(encoding='utf-8'))
SLUG = 'en/buying-property-in-turkey.html'

def _verify_gate(x, path=''):
    if isinstance(x, dict):
        assert x.get('status') != 'VERIFY', f'config value not verified: {path}'
        for k, v in x.items(): _verify_gate(v, path + '/' + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): _verify_gate(v, f'{path}[{i}]')
_verify_gate(CFG)

c, p = CFG['costs'], CFG['purposes']
tl = lambda n: f'{n:,.0f} TL'
usd = lambda n: f'{n:,.0f} USD'
FEE = f"{c['titleDeedFeeBuyer']['value']*100:g}%"
DS_MIN = tl(c['revolvingFundFee']['base'] * c['revolvingFundFee']['coefMin'])
DS_MAX = tl(c['revolvingFundFee']['base'] * c['revolvingFundFee']['coefMax'])
SUR = tl(c['revolvingFundForeignSurcharge']['value'])
CIT = usd(p['citizenship']['minInvestmentUSD']['value'])
NOSALE = p['citizenship']['noSaleYears']['value']
RES = usd(p['residence']['minValueUSD']['value'])
REV = CFG['lastReviewed']
e = html.escape
DOCS = ''.join(f'<li>{e(d["text"])}</li>' for d in CFG['documents'])
STEPS = ''.join(f'<li><strong>{e(s["title"])}.</strong> {e(s["text"])}</li>' for s in CFG['steps'])

FAQ = [
    ('Can foreigners buy property in Turkey?', 'Yes. Nationals of the countries determined by the President may acquire property in Turkey, within the area limits and outside restricted zones (Land Registry Law No. 2644, Art. 35). The list of countries is not published; the Land Registry confirms eligibility for each nationality.'),
    ('How much is the title deed fee in Turkey?', f'The title deed fee is {FEE} of the declared sale price for the buyer and the same rate for the seller. The declared price may not be lower than the municipal tax value of the property.'),
    ('Is a valuation report required for foreigners?', 'Only for purchases aimed at Turkish citizenship. For other purchases the Land Registry no longer requires a valuation report (TKGM Circular 2024/4).'),
    ('How much do I need to invest for Turkish citizenship?', f'At least {CIT} in qualifying property, with an annotation that the property will not be sold for {NOSALE} years.'),
    ('Does buying property give me a residence permit?', f'It can support an application if the property is residential and worth at least {RES}. The permit is not automatic; the migration authority decides.'),
    ('Can I buy property in Turkey without travelling?', 'Yes. A representative can sign at the Land Registry under a power of attorney issued at a Turkish consulate, or before a notary abroad with an apostille and a sworn Turkish translation.'),
]
FAQ_HTML = ''.join(f'\n    <h3>{e(q)}</h3>\n    <p>{e(a)}</p>' for q, a in FAQ)

ARTICLE = f'''  <div class="wrap article-head">
    <p class="eyebrow">Real Estate · English</p>
    <h1>Buying Property in Turkey as a Foreigner: Complete Legal Guide</h1>
    <p class="lead">Who may buy, which areas are restricted, what the official costs are, how the title deed transfer works, and what applies if you buy for citizenship or a residence permit.</p>
    <p class="meta">Att. Berkay Korkmaz — Denizli Bar Association (Reg. No: 3530)<span class="dot"></span>Figures last reviewed: {REV}</p>
  </div>

  <div class="wrap prose">
    <nav class="toc" aria-label="Contents">
    <p class="toc-baslik">Contents</p>
    <ol>
      <li><a href="#who">Can foreigners buy property in Turkey?</a></li>
      <li><a href="#restricted">Which areas are restricted for foreign buyers?</a></li>
      <li><a href="#costs">What does it cost to buy property in Turkey?</a></li>
      <li><a href="#process">How does the title deed transfer work?</a></li>
      <li><a href="#documents">Which documents do you need?</a></li>
      <li><a href="#citizenship">Can you get Turkish citizenship by buying property?</a></li>
      <li><a href="#residence">Can you get a residence permit through property?</a></li>
      <li><a href="#remote">Can you buy property in Turkey from abroad?</a></li>
      <li><a href="#faq">Frequently Asked Questions</a></li>
    </ol>
  </nav>

    <p>Turkey allows foreign individuals to own property, but the rules differ from a purchase by a Turkish citizen: there are limits on area and location, an additional service fee, and special conditions if the purchase is meant to support a citizenship or residence permit application. This guide explains the legal framework step by step. To estimate the costs for a specific property, use our <a class="inline" href="/en/property-cost-calculator.html">cost and process calculator</a>.</p>

    <h2 id="who">Can foreigners buy property in Turkey?</h2>
    <p>Yes. Under Article 35 of the Land Registry Law No. 2644, nationals of the countries determined by the President may acquire property and limited real rights in Turkey. The list of these countries is not published; the Land Registry confirms, for each transaction, whether nationals of the buyer's country are eligible.</p>
    <p>Companies established under foreign law may acquire property only under special laws. A company established in Turkey with foreign capital is subject to separate rules and may acquire property to carry out the activities listed in its articles of association (Law No. 2644, Art. 36).</p>

    <h2 id="restricted">Which areas are restricted for foreign buyers?</h2>
    <ul>
      <li><strong>Area limits.</strong> The total area acquired by foreign individuals may not exceed 10% of the privately owned land in a district, and 30 hectares per person nationwide. The President may increase the per-person limit up to twice that amount.</li>
      <li><strong>Military and security zones.</strong> Military forbidden zones, military security zones, strategic zones and special security zones are restricted. The Land Registry checks the location of the specific parcel during the transaction.</li>
      <li><strong>Undeveloped land.</strong> A foreign buyer of an undeveloped plot must submit the project to be built to the relevant ministry for approval within two years.</li>
    </ul>
    <p>Property acquired in breach of these rules, or not used for its approved purpose, may be liquidated by the state and its price paid to the owner (Law No. 2644, Art. 35).</p>

    <h2 id="costs">What does it cost to buy property in Turkey?</h2>
    <table class="data"><thead><tr><th>Item</th><th>Amount</th></tr></thead><tbody>
      <tr><td>Title deed fee (tapu harcı), buyer</td><td>{FEE} of the declared price</td></tr>
      <tr><td>Title deed fee, seller</td><td>{FEE} of the declared price</td></tr>
      <tr><td>Land Registry service fee</td><td>{DS_MIN} – {DS_MAX}, depending on the district</td></tr>
      <tr><td>Additional service fee for foreign buyers</td><td>{SUR} per property</td></tr>
      <tr><td>Compulsory earthquake insurance (DASK)</td><td>Varies with floor area and risk zone</td></tr>
      <tr><td>Valuation report</td><td>Varies; required only for citizenship</td></tr>
      <tr><td>Sworn translator, notary and translations</td><td>Varies</td></tr>
      <tr><td>Turkish tax number</td><td>No fee</td></tr>
    </tbody></table>
    <p>The title deed fee is calculated on the declared sale price, which may not be lower than the municipal tax value of the property (Law No. 492 on Fees, Art. 63 and Tariff (4), item 20/a). The declared price should reflect the real price; declaring a lower amount can lead to tax penalties. Who pays which share of the fees can be agreed between buyer and seller.</p>

    <h2 id="process">How does the title deed transfer work?</h2>
    <ol class="calc-steps">{STEPS}</ol>
    <p>Ownership passes only on registration in the land register, which takes place at the Land Registry appointment after the official deed is signed (Turkish Civil Code, Art. 705); a private sale contract alone does not transfer ownership. Before paying any significant amount, check the land register record for mortgages, attachments and annotations.</p>

    <h2 id="documents">Which documents do you need?</h2>
    <ul class="checklist">{DOCS}</ul>

    <h2 id="citizenship">Can you get Turkish citizenship by buying property?</h2>
    <p>Yes. Under Article 20(2)(b) of the Regulation on the Implementation of the Turkish Citizenship Law, a foreigner who acquires property worth at least <strong>{CIT}</strong> may apply for citizenship, provided that an annotation is entered in the land register that the property will not be sold for <strong>{NOSALE} years</strong>.</p>
    <ul>{''.join(f'<li>{e(x["text"])}</li>' for x in p['citizenship']['conditions'])}</ul>

    <h2 id="residence">Can you get a residence permit through property?</h2>
    <p>Owning property in Turkey is one of the grounds for a short-term residence permit (Law No. 6458 on Foreigners and International Protection, Art. 31). In current practice the property must be residential and worth at least <strong>{RES}</strong> at the date of acquisition, in every province.</p>
    <ul>{''.join(f'<li>{e(x["text"])}</li>' for x in p['residence']['conditions'])}</ul>

    <h2 id="remote">Can you buy property in Turkey from abroad?</h2>
    <p>Yes. You can authorise a representative to complete the purchase on your behalf. The power of attorney can be issued at a Turkish consulate, or before a notary in your country with an apostille and a sworn Turkish translation. It should expressly cover the specific transaction. A power of attorney for a property purchase typically includes:</p>
    <div class="dilekce">
      <p class="mahkeme">SCOPE OF A POWER OF ATTORNEY FOR A PROPERTY PURCHASE (OUTLINE)</p>
      <p>1. To purchase in my name the property located at <span class="blank">province, district, neighbourhood, block, parcel, independent unit no.</span>, and to sign the official deed at the Land Registry.</p>
      <p>2. To obtain a Turkish tax number in my name, to exchange foreign currency at a bank and obtain the Foreign Currency Purchase Certificate (DAB), and to pay the title deed fee, the service fee and other charges.</p>
      <p>3. To take out the compulsory earthquake insurance policy and, if required, to order a valuation report.</p>
      <p>4. <span class="opt">To apply on my behalf for the annotations and documents required for a citizenship application.</span></p>
      <p>5. To represent me before the Land Registry, tax offices, municipalities and utility companies in connection with this purchase.</p>
    </div>
    <p>If you have inherited property in Turkey, the procedure is different; see <a class="inline" href="/en/selling-inherited-property-in-turkey-from-abroad.html">Selling Inherited Property in Turkey from Abroad</a>.</p>

    <h2 id="faq">Frequently Asked Questions</h2>{FAQ_HTML}

    <p class="disclaimer"><em>{e(CFG['disclaimer'])}</em></p>

    <div class="cta">
      <h3>Questions about a purchase in Turkey?</h3>
      <p>If you would like information from a lawyer, you can send a short message by e-mail or WhatsApp. We reply in English, in writing.</p>
      <a class="btn btn-primary" href="mailto:info@avkorkmaz.com">Write by e-mail</a>
    </div>

    <div class="related">
      <h2>Related</h2>
      <ul>
        <li><a href="/en/property-cost-calculator.html">Property Purchase Cost and Process Calculator</a></li>
        <li><a href="/en/check-title-deed-before-buying-property-in-turkey.html">How to Check a Title Deed in Turkey Before You Buy</a></li>
        <li><a href="/en/selling-inherited-property-in-turkey-from-abroad.html">Selling Inherited Property in Turkey from Abroad</a></li>
        <li><a href="/english-speaking-lawyer-denizli.html">English-Speaking Lawyer in Denizli</a></li>
      </ul>
    </div>
  </div>
'''

CSS = '.calc-steps li{margin-bottom:10px;} .disclaimer{font-size:14px;}'

PAGE = dict(
    group='guide',
    slug=SLUG,
    title='Buying Property in Turkey as a Foreigner: Legal Guide',
    desc='Who can buy, restricted areas, title deed fees, the transfer process, documents, and the rules for citizenship and residence permits when buying in Turkey.',
    ldjson=[
        {"@context": "https://schema.org", "@type": "Article", "headline": "Buying Property in Turkey as a Foreigner: Complete Legal Guide",
         "author": {"@type": "Person", "name": "Av. Berkay Korkmaz", "url": "https://avkorkmaz.com/av-berkay-korkmaz.html", "@id": "https://avkorkmaz.com/av-berkay-korkmaz.html#person"},
         "publisher": {"@type": "Organization", "name": "Korkmaz Hukuk Bürosu", "@id": "https://avkorkmaz.com/#buro"},
         "datePublished": REV, "dateModified": REV, "mainEntityOfPage": "https://avkorkmaz.com/" + SLUG, "inLanguage": "en"},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://avkorkmaz.com/"},
            {"@type": "ListItem", "position": 2, "name": "Buying Property in Turkey", "item": "https://avkorkmaz.com/" + SLUG}]}],
    article=ARTICLE, extra_css=CSS)
