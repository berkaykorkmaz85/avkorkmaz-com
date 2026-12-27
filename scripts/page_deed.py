"""Blog 1 of the property series: checking the land register before buying. Language versions: page_deed_{ru,de,ar}.py."""
import json
SLUG = 'en/check-title-deed-before-buying-property-in-turkey.html'
URL = 'https://avkorkmaz.com/' + SLUG
TITLE = 'How to Check a Title Deed in Turkey Before You Buy'
H1 = 'How to Check a Title Deed in Turkey Before You Buy: Mortgages, Attachments and Annotations'
DESC = 'Before paying a deposit in Turkey, check the land register: mortgages, attachments (haciz), annotations, building permit and unpaid dues. Sample letter.'
DATE = '2026-12-04'
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
DILEKCE_CSS = '\n'.join(dict.fromkeys(re.findall(r'\.dilekce[^{]*\{[^}]*\}', (ROOT / 'istifa-edersem-kidem-alir-miyim.html').read_text(encoding='utf-8')))) + '\n.dilekce ol{margin:4px 0 12px 0; padding-left:20px;}\n[dir="rtl"] .dilekce p{text-align:right;}\n[dir="rtl"] .dilekce ol{padding-left:0; padding-right:20px;}'

def faq_html(faq):
    return ''.join(f'    <h3>{q}</h3>\n    <p>{a}</p>\n' for q, a in faq)

def ldjson(lang, h1, desc, faq, home_name, home_url, crumb, url, date=DATE):
    return [
        {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc, "inLanguage": lang,
         "author": {"@type": "Person", "name": "Av. Berkay Korkmaz", "url": "https://avkorkmaz.com/av-berkay-korkmaz.html", "@id": "https://avkorkmaz.com/av-berkay-korkmaz.html#person"},
         "publisher": {"@type": "LegalService", "name": "Korkmaz Hukuk Bürosu", "url": "https://avkorkmaz.com/", "@id": "https://avkorkmaz.com/#buro"},
         "datePublished": date, "dateModified": date, "mainEntityOfPage": url},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": home_name, "item": home_url},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]}]

FAQ = [
 ('Can I see the title deed record of a property I do not own yet?',
  'The land register is public, but a full record is shown only to someone who makes a credible interest plausible (Civil Code Art. 1020). In practice the seller downloads a current record via e-Devlet and shares it, or uses e-Devlet to authorise you to view its encumbrances on Web Tapu; the record is then checked again at the Land Registry appointment.'),
 ('Can a property with a mortgage be sold in Turkey?',
  'Yes. A mortgage does not block the sale, but it stays on the property after the transfer. The seller should pay off the loan and have the mortgage removed from the register before or at the appointment.'),
 ('What does haciz on a title deed mean?',
  'Haciz is an attachment registered by an enforcement office for a creditor of the owner. It restricts the owner’s power of disposal (Enforcement and Bankruptcy Law Art. 91). The property can still change hands, but the attachment stays on it, so the buyer takes the risk of a forced sale.'),
 ('Am I liable for the seller’s unpaid building charges?',
  'As a rule the charges are the seller’s personal debt. If the other owners have registered a statutory mortgage for them (Condominium Law Art. 22), however, it stays on the unit. Ask the building manager for a written statement before you pay.'),
 ('Can I rely on the land register?',
  'A buyer who relies on the register in good faith is protected (Civil Code Art. 1023). No one can claim not to know an entry in the register, though (Art. 1020), so every annotation shown there binds you.'),
 ('Can we communicate in English?',
  'Yes, in writing by e-mail or WhatsApp. Where a call is needed, we can arrange an interpreter.'),
]

ARTICLE = f'''
  <div class="wrap article-head">
    <p class="eyebrow">Real Estate · English</p>
    <h1>{H1}</h1>
    <p class="lead">A practical checklist for foreign buyers: what the Turkish land register shows, how to see it before you pay, and which entries call for caution.</p>
    <p class="meta">Att. Berkay Korkmaz — Denizli Bar Association (Reg. No: 3530)<span class="dot"></span>Updated: 4 December 2026</p>
  </div>

  <div class="wrap prose">
    <nav class="toc" aria-label="Contents">
    <p class="toc-baslik">Contents</p>
    <ol>
      <li><a href="#short-answer">Short answer</a></li>
      <li><a href="#what-it-shows">What the record shows</a></li>
      <li><a href="#how-to-see">How to see the record</a></li>
      <li><a href="#mortgage">Mortgage (ipotek)</a></li>
      <li><a href="#haciz">Attachment (haciz)</a></li>
      <li><a href="#annotations">Other annotations</a></li>
      <li><a href="#permit">Building permit</a></li>
      <li><a href="#dues">Unpaid building charges</a></li>
      <li><a href="#shares">Buying a share</a></li>
      <li><a href="#when">When to check</a></li>
      <li><a href="#sample-letter">Sample request letter</a></li>
      <li><a href="#faq">Frequently Asked Questions</a></li>
    </ol>
  </nav>
    <p>You have found a flat or a house in Turkey, and the seller or the agent asks for a deposit. Before you pay anything, check the land register record (tapu kaydı). A Turkish title deed certificate shows the owner, but debts, court orders and contracts are recorded in the register itself. This guide explains what to look for.</p>

    <h2 id="short-answer">Short answer</h2>
    <p>Ask the seller for a current land register record, dated within the last few days. Check the owner, the share, and the three sections that carry risks: <strong>mortgages</strong> (rehin / ipotek), <strong>annotations</strong> (şerh), such as an attachment (haciz) or a court injunction, and <strong>declarations</strong> (beyan). Separately, check the building use permit at the municipality and the unpaid building charges with the building manager. Pay a deposit only after these checks, and have the record checked again on the day of the Land Registry appointment.</p>

    <h2 id="what-it-shows">What does a Turkish land register record show?</h2>
    <p>The record of a property in the land register (tapu kütüğü) shows, among other things:</p>
    <ul>
      <li><strong>Property details:</strong> province, district, block (ada), parcel, area and the type of property, for example a flat under condominium ownership (kat mülkiyeti) or under construction servitude (kat irtifakı).</li>
      <li><strong>Owner and share:</strong> who owns the property, and whether the property is owned by one person or shared.</li>
      <li><strong>Mortgages:</strong> loans secured on the property, with the creditor and the amount.</li>
      <li><strong>Annotations (şerh):</strong> rights and restrictions registered so that they bind later buyers, for example a sale promise, a lease, a pre-emption right, an attachment or a court injunction (Civil Code Art. 1009–1010).</li>
      <li><strong>Declarations (beyan):</strong> notes such as public-law restrictions on the property (Civil Code Art. 1012).</li>
    </ul>
    <p>The register is public, and no one can claim not to know an entry in it (Civil Code Art. 1020). This works in both directions: a buyer who relies on the register in good faith is protected (Art. 1023), but every annotation shown there binds the buyer, whether the buyer read it or not.</p>

    <h2 id="how-to-see">How can a buyer see the title deed record before buying?</h2>
    <p>Anyone who makes a credible interest plausible may ask to see the record at the Land Registry (Civil Code Art. 1020). In practice, these routes are used:</p>
    <ol>
      <li><strong>From the seller:</strong> the owner can view the property via e-Devlet (“Tapu Bilgileri Sorgulama”) and share a current record with you.</li>
      <li><strong>Authorisation via e-Devlet:</strong> e-Devlet offers a property authorisation service (“Taşınmaz Yetkilendirme İşlemleri”), through which the owner can authorise another person to view the encumbrances (takyidat) on the property through Web Tapu, the Land Registry’s online system.</li>
      <li><strong>Through your lawyer:</strong> your lawyer can request and review the record and explain each entry in plain English.</li>
    </ol>
    <p>The public parcel map of the General Directorate of Land Registry (Parsel Sorgu) shows the location and the area of a parcel, but not the mortgages or annotations. Use it to confirm the location, not as a substitute for the record.</p>
    <p>If the seller refuses to share the record, treat this as a warning sign and do not pay a deposit.</p>

    <h2 id="mortgage">What happens if the property has a mortgage (ipotek)?</h2>
    <p>A mortgage does not prevent the sale. However, a mortgage is a right in the property itself: it stays on the property after the transfer, and the creditor can still enforce it against the property. Many properties in Turkey are bought with bank loans, so a mortgage in the record is common.</p>
    <p>The usual way forward is for the seller to pay off the loan and have the mortgage released (ipotek fekki) before or at the appointment. Where the purchase price itself pays off the loan, the payment and the release should be coordinated with the bank. Before the signature, the record should show that the mortgage has been removed, or a written release arrangement should be in place.</p>

    <h2 id="haciz">What does haciz (attachment) on a title deed mean?</h2>
    <p>Haciz is an attachment that an enforcement office registers for a creditor of the owner. Once a property is attached, the owner’s power of disposal is restricted, and the attachment is notified to the land register (Enforcement and Bankruptcy Law Art. 91). The property can still change hands, but the attachment stays on it and the creditor can still apply for a forced sale. A buyer who buys a property with an attachment therefore takes over the risk of the owner’s debt.</p>
    <p>If the record shows an attachment, the seller must pay the debt and have the attachment lifted by the enforcement office before you pay. Ask for the enforcement office’s letter and check that the attachment no longer appears in the record.</p>

    <h2 id="annotations">Which other annotations should worry a buyer?</h2>
    <ul>
      <li><strong>Court injunction (ihtiyati tedbir):</strong> a court has restricted disposal of the property, usually because of a pending case about it. While it remains, the Land Registry generally will not carry out the transfer; do not pay a deposit or sign anything until it is lifted (Civil Code Art. 1010).</li>
      <li><strong>Sale promise (satış vaadi):</strong> the owner has already promised to sell the property to someone else, and that person can assert the promise against you (Civil Code Art. 1009).</li>
      <li><strong>Lease (kira):</strong> a registered lease binds the new owner. Note that even an unregistered lease passes to the new owner when a let property is sold (Code of Obligations Art. 310); a new owner who needs the property for their own use can end the lease only by a court case and within strict time limits (Art. 351). If the property is let, ask for the lease before you buy.</li>
      <li><strong>Construction-for-land-share contract (arsa payı karşılığı inşaat):</strong> common in new buildings; it shows that the developer and the landowners have obligations to each other.</li>
      <li><strong>Bankruptcy or concordat:</strong> the owner is in insolvency proceedings, which restricts disposal.</li>
      <li><strong>Declarations:</strong> notes such as heritage protection or a risky building designation can affect what you may do with the property.</li>
    </ul>
    <p>The record often abbreviates these entries. If an entry is unclear, ask what it means before you pay.</p>

    <h2 id="permit">Does the title deed show whether the building has a permit (iskan)?</h2>
    <p>Not reliably. A completed building requires a building use permit (yapı kullanma izin belgesi, commonly called iskan) from the municipality (Zoning Law No. 3194, Art. 30). A flat registered under condominium ownership (kat mülkiyeti) usually indicates a completed building, while construction servitude (kat irtifakı) usually indicates a building that is not yet completed or has no use permit yet; some older buildings remain under construction servitude even though they have a permit. Ask the municipality or the seller for the permit and compare the flat with the approved project; extensions and converted spaces are a common problem.</p>

    <h2 id="dues">Will I inherit the seller’s unpaid building charges (aidat)?</h2>
    <p>As a rule, the building charges are the personal debt of the owner who incurred them. However, if the owner does not pay charges that a court has established, the other owners can have a statutory mortgage registered on the flat for that amount (Condominium Law No. 634, Art. 22), and it stays on the flat after the sale. Ask the building manager for a written statement that there are no unpaid charges, and check the record for such a mortgage.</p>

    <h2 id="shares">What if I buy only a share of the property?</h2>
    <p>If a property is owned in shares (paylı mülkiyet) and you buy one co-owner’s share, the other co-owners may exercise their <strong>right of pre-emption</strong> (önalım hakkı) and take the share over from you on the same terms (Civil Code Art. 732). The sale must be notified to them through a notary; their right expires three months after the notification and in any case one year after the sale (Art. 733, as amended by Law No. 7571). Buying a share of land is also a common source of disputes about who uses which part, so check this carefully before buying.</p>

    <h2 id="when">When should the title deed be checked?</h2>
    <p>Check the record twice:</p>
    <ol>
      <li><strong>Before you pay a deposit or sign a preliminary agreement:</strong> this is the stage at which most money is lost.</li>
      <li><strong>On the day of the Land Registry appointment:</strong> a new attachment or injunction can be registered at any time, so the record must be current at the moment of transfer. The Land Registry official reads the current record at the appointment; ask for any new entry to be explained before you sign.</li>
    </ol>
    <p>Ownership passes only on registration in the land register (Civil Code Art. 705). A private sale contract does not make you the owner, so payments made before the transfer carry a risk.</p>

    <h2 id="sample-letter">Sample letter: requesting documents from the seller</h2>
    <p>You can adapt the following text and send it to the seller or the agent by e-mail before paying anything:</p>
    <div class="dilekce">
      <p>Dear [seller / agent],</p>
      <p>Regarding the property at [province, district, block (ada) …, parcel …, independent unit no. …], before paying any deposit I kindly ask you to provide the following documents:</p>
      <ol>
        <li>A current land register record (tapu kaydı) of the property, dated within the last three days, showing all mortgages, annotations and declarations;</li>
        <li>The building use permit (yapı kullanma izin belgesi) of the building;</li>
        <li>A written statement from the building manager that there are no unpaid building charges for the unit;</li>
        <li>If the record shows a mortgage or an attachment, written confirmation of how and when it will be removed before the transfer.</li>
      </ol>
      <p>I will pay a deposit only after reviewing these documents.</p>
      <p>Kind regards,<br>[Your name]</p>
    </div>

    <h2 id="checklist">Checklist</h2>
    <ul class="checklist">
      <li>Current land register record received and checked: owner, share, type of property.</li>
      <li>No mortgage, or a written release arrangement with the bank.</li>
      <li>No attachment (haciz), injunction or sale promise annotated.</li>
      <li>Declarations understood.</li>
      <li>Building use permit (iskan) checked at the municipality.</li>
      <li>Written statement on building charges obtained.</li>
      <li>Record checked again on the day of the appointment.</li>
    </ul>

    <h2 id="faq">Frequently Asked Questions</h2>
''' + faq_html(FAQ) + '''
    <p class="disclaimer"><em>This article provides general information and is not legal advice. Every case depends on its own facts.</em></p>

    <div class="cta">
      <h3>Buying property in Turkey?</h3>
      <p>Send us the land register record and a short summary in writing; we will review the entries and explain them.</p>
      <a class="btn btn-primary" href="https://wa.me/905071945550" rel="noopener">Write to us on WhatsApp</a>
    </div>

    <div class="related">
      <h2>Related</h2>
      <ul>
        <li><a href="/en/buying-property-in-turkey.html">Buying Property in Turkey as a Foreigner: Legal Guide</a></li>
        <li><a href="/en/property-cost-calculator.html">Property Purchase Cost and Process Calculator</a></li>
        <li><a href="/en/selling-inherited-property-in-turkey-from-abroad.html">Selling Inherited Property in Turkey from Abroad</a></li>
        <li><a href="/english-speaking-lawyer-denizli.html">English-Speaking Lawyer in Denizli</a></li>
      </ul>
    </div>

  </div>
'''


PAGE = dict(group='deed', lang='en', slug=SLUG, title=TITLE, desc=DESC,
            ldjson=ldjson('en', H1, DESC, FAQ, 'Home', 'https://avkorkmaz.com/', TITLE, URL), article=ARTICLE, extra_css=DILEKCE_CSS)
