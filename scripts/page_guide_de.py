import json, pathlib, html, importlib.util, re
_spec = importlib.util.spec_from_file_location('g', pathlib.Path(__file__).with_name('page_guide.py'))
G = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(G)  # runs the VERIFY gate
ROOT = pathlib.Path(__file__).resolve().parent.parent
DE = json.loads((ROOT / 'data/property-text-de.json').read_text(encoding='utf-8'))
CFG, c, p = G.CFG, G.CFG['costs'], G.CFG['purposes']
SLUG = 'de/immobilienkauf-tuerkei-auslaender.html'
dot = lambda n: f'{n:,.0f}'.replace(',', '.')
FEE = f"{c['titleDeedFeeBuyer']['value']*100:g} %"
DS_MIN = dot(c['revolvingFundFee']['base'] * c['revolvingFundFee']['coefMin']) + ' TL'
DS_MAX = dot(c['revolvingFundFee']['base'] * c['revolvingFundFee']['coefMax']) + ' TL'
SUR = dot(c['revolvingFundForeignSurcharge']['value']) + ' TL'
CIT = dot(p['citizenship']['minInvestmentUSD']['value']) + ' USD'
NOSALE = p['citizenship']['noSaleYears']['value']
RES = dot(p['residence']['minValueUSD']['value']) + ' USD'
REV = CFG['lastReviewed']
e = html.escape
DOCS = ''.join(f'<li>{e(d["text"])}</li>' for d in DE['documents'])
STEPS = ''.join(f'<li><strong>{e(s["title"])}.</strong> {e(s["text"])}</li>' for s in DE['steps'])
CITC = ''.join(f'<li>{e(x["text"])}</li>' for x in DE['purposes']['citizenship']['conditions'])
RESC = ''.join(f'<li>{e(x["text"])}</li>' for x in DE['purposes']['residence']['conditions'])
DILEKCE_CSS = '\n'.join(dict.fromkeys(re.findall(r'\.dilekce[^{]*\{[^}]*\}', (ROOT / 'istifa-edersem-kidem-alir-miyim.html').read_text(encoding='utf-8'))))

FAQ = [
    ('Dürfen Ausländer in der Türkei eine Immobilie kaufen?', 'Ja. Staatsangehörige der vom Präsidenten bestimmten Staaten dürfen in der Türkei Immobilien erwerben, innerhalb der Flächengrenzen und außerhalb der Sperrzonen (Grundbuchgesetz Nr. 2644, Art. 35). Die Liste der Staaten wird nicht veröffentlicht; das Grundbuchamt bestätigt dies für jede Staatsangehörigkeit.'),
    ('Gelten für Inhaber der Blauen Karte (Mavi Kart) die Regeln für Ausländer?', 'Grundsätzlich nicht. Inhaber der Blauen Karte genießen nach Art. 28 des türkischen Staatsangehörigkeitsgesetzes Nr. 5901 die Rechte türkischer Staatsbürger, von gesetzlich genannten Ausnahmen abgesehen, und erwerben Immobilien wie türkische Staatsbürger.'),
    ('Wie hoch ist die Grundbuchgebühr in der Türkei?', f'Die Grundbuchgebühr beträgt {FEE} des angegebenen Kaufpreises für den Käufer und ebenso viel für den Verkäufer. Der angegebene Preis darf nicht unter dem Grundsteuerwert der Immobilie liegen.'),
    ('Brauche ich als Ausländer ein Wertgutachten?', 'Nur beim Kauf zum Erwerb der Staatsbürgerschaft. Bei anderen Käufen verlangt das Grundbuchamt kein Wertgutachten mehr (Rundschreiben TKGM 2024/4).'),
    ('Wie viel muss ich für die türkische Staatsbürgerschaft investieren?', f'Mindestens {CIT} in eine geeignete Immobilie, verbunden mit einer Eintragung im Grundbuch, dass die Immobilie {NOSALE} Jahre lang nicht veräußert werden darf.'),
    ('Kann ich eine Immobilie in der Türkei kaufen, ohne anzureisen?', 'Ja. Ein Vertreter kann die amtliche Urkunde im Grundbuchamt aufgrund einer Vollmacht unterzeichnen, die bei einem türkischen Konsulat oder vor einem Notar im Ausland mit Apostille und beglaubigter Übersetzung ins Türkische erteilt wurde.'),
]
FAQ_HTML = ''.join(f'\n    <h3>{e(q)}</h3>\n    <p>{e(a)}</p>' for q, a in FAQ)

ARTICLE = f'''  <div class="wrap article-head">
    <p class="eyebrow">Immobilien · Deutsch</p>
    <h1>Immobilienkauf in der Türkei als Ausländer: Rechtlicher Leitfaden</h1>
    <p class="lead">Wer darf kaufen, welche Gebiete sind gesperrt, welche amtlichen Kosten fallen an, wie läuft die Eigentumsübertragung ab, was gilt beim Kauf zur Staatsbürgerschaft oder Aufenthaltserlaubnis – und was gilt für Inhaber der Blauen Karte?</p>
    <p class="meta">Rechtsanwalt Berkay Korkmaz — Anwaltskammer Denizli (Reg.-Nr. 3530)<span class="dot"></span>Werte geprüft: {REV}</p>
  </div>

  <div class="wrap prose">
    <nav class="toc" aria-label="Inhalt">
    <p class="toc-baslik">Inhalt</p>
    <ol>
      <li><a href="#who">Dürfen Ausländer in der Türkei eine Immobilie kaufen?</a></li>
      <li><a href="#blaue-karte">Was gilt für türkischstämmige Käufer mit Blauer Karte (Mavi Kart)?</a></li>
      <li><a href="#restricted">Welche Gebiete sind für Ausländer gesperrt?</a></li>
      <li><a href="#costs">Was kostet ein Immobilienkauf in der Türkei?</a></li>
      <li><a href="#process">Wie läuft die Eigentumsübertragung (Tapu) ab?</a></li>
      <li><a href="#documents">Welche Unterlagen werden benötigt?</a></li>
      <li><a href="#citizenship">Türkische Staatsbürgerschaft durch Immobilienkauf?</a></li>
      <li><a href="#residence">Aufenthaltserlaubnis durch Immobilienbesitz?</a></li>
      <li><a href="#remote">Kann man eine Immobilie in der Türkei aus dem Ausland kaufen?</a></li>
      <li><a href="#faq">Häufige Fragen</a></li>
    </ol>
  </nav>

    <p>Die Türkei erlaubt Ausländern den Erwerb von Immobilien, doch es gelten andere Regeln als für türkische Staatsbürger: Flächen- und Ortsbeschränkungen, eine zusätzliche Gebühr und besondere Voraussetzungen, wenn der Kauf einem Antrag auf Staatsbürgerschaft oder Aufenthaltserlaubnis dienen soll. Dieser Leitfaden erklärt den rechtlichen Rahmen Schritt für Schritt. Die Kosten für eine konkrete Immobilie können Sie mit unserem <a class="inline" href="/de/kostenrechner-immobilienkauf-tuerkei.html">Kosten- und Ablaufrechner</a> schätzen.</p>

    <h2 id="who">Dürfen Ausländer in der Türkei eine Immobilie kaufen?</h2>
    <p>Ja. Nach Art. 35 des Grundbuchgesetzes Nr. 2644 dürfen Staatsangehörige der vom Präsidenten bestimmten Staaten in der Türkei Immobilien und beschränkte dingliche Rechte erwerben. Die Liste dieser Staaten wird nicht veröffentlicht; das Grundbuchamt bestätigt bei jedem Rechtsgeschäft, ob Staatsangehörige des betreffenden Staates zum Immobilienerwerb berechtigt sind.</p>
    <p>Nach ausländischem Recht gegründete Gesellschaften dürfen Immobilien nur nach besonderen Gesetzen erwerben. Für eine in der Türkei gegründete Gesellschaft mit ausländischem Kapital gelten eigene Regeln: Sie darf Immobilien im Rahmen der in ihrer Satzung festgelegten Tätigkeitsbereiche erwerben (Gesetz Nr. 2644, Art. 36).</p>

    <h2 id="blaue-karte">Was gilt für türkischstämmige Käufer mit Blauer Karte (Mavi Kart)?</h2>
    <p>Die <strong>Blaue Karte (Mavi Kart)</strong> erhalten Personen, die von Geburt an türkische Staatsangehörige waren und die türkische Staatsangehörigkeit mit Genehmigung aufgegeben haben, sowie deren Abkömmlinge bis zum dritten Grad. Sie ist nicht zu verwechseln mit der „Blauen Karte EU“, dem europäischen Aufenthaltstitel für Fachkräfte.</p>
    <p>Nach Art. 28 Abs. 1 des türkischen Staatsangehörigkeitsgesetzes Nr. 5901 genießen Inhaber der Blauen Karte weiterhin die Rechte türkischer Staatsbürger, von gesetzlich genannten Ausnahmen wie dem Wahlrecht abgesehen. Beim Immobilienerwerb sind sie daher türkischen Staatsangehörigen gleichgestellt; auch das Grundbuchgesetz nimmt sie ausdrücklich von den Regeln für ausländisch beherrschte Gesellschaften aus (Gesetz Nr. 2644, Art. 36 Abs. 1). Die Beschränkungen für Ausländer, etwa die Länderliste und die Flächengrenzen, gelten für sie grundsätzlich nicht. Vorschriften zur nationalen Sicherheit und öffentlichen Ordnung bleiben allerdings vorbehalten (Art. 28 Abs. 1 Satz 2).</p>
    <p>In der Praxis wird von Inhabern der Blauen Karte keine Devisenankaufsbescheinigung (DAB) verlangt. Eine ausdrückliche amtliche Regelung hierzu ist uns jedoch nicht bekannt, und das Grundbuchamt kann im Einzelfall einen Nachweis über die Herkunft der Mittel anfordern. Klären Sie dies daher vor dem Termin mit dem zuständigen Grundbuchamt.</p>
    <p>Wer neben der deutschen auch die türkische Staatsangehörigkeit besitzt, kauft in der Türkei als türkischer Staatsbürger.</p>

    <h2 id="restricted">Welche Gebiete sind für Ausländer gesperrt?</h2>
    <ul>
      <li><strong>Flächenbeschränkungen.</strong> Die von ausländischen natürlichen Personen erworbene Gesamtfläche darf 10 % der in Privateigentum stehenden Fläche eines Bezirks und landesweit 30 Hektar je Person nicht überschreiten. Der Präsident kann die Grenze je Person bis auf das Doppelte erhöhen.</li>
      <li><strong>Militär- und Sicherheitszonen.</strong> Militärische Sperrgebiete, militärische Sicherheitszonen sowie strategische und besondere Sicherheitszonen sind für den Erwerb durch Ausländer gesperrt. Das Grundbuchamt prüft die Lage des konkreten Grundstücks beim Rechtsgeschäft.</li>
      <li><strong>Unbebaute Grundstücke.</strong> Ein ausländischer Käufer eines unbebauten Grundstücks muss das geplante Bauprojekt innerhalb von zwei Jahren dem zuständigen Ministerium zur Genehmigung vorlegen.</li>
    </ul>
    <p>Immobilien, die unter Verstoß gegen diese Regeln erworben oder nicht für den genehmigten Zweck genutzt werden, kann der Staat verwerten und den Erlös dem Eigentümer auszahlen (Gesetz Nr. 2644, Art. 35).</p>

    <h2 id="costs">Was kostet ein Immobilienkauf in der Türkei?</h2>
    <table class="data"><thead><tr><th>Posten</th><th>Betrag</th></tr></thead><tbody>
      <tr><td>Grundbuchgebühr (tapu harcı), Käufer</td><td>{FEE} des angegebenen Preises</td></tr>
      <tr><td>Grundbuchgebühr, Verkäufer</td><td>{FEE} des angegebenen Preises</td></tr>
      <tr><td>Dienstleistungsgebühr des Grundbuchamts</td><td>{DS_MIN} – {DS_MAX}, je nach Bezirk</td></tr>
      <tr><td>Zusätzliche Gebühr für ausländische Käufer</td><td>{SUR} je Immobilie</td></tr>
      <tr><td>Pflicht-Erdbebenversicherung (DASK)</td><td>Variiert je nach Fläche und Risikozone</td></tr>
      <tr><td>Wertgutachten</td><td>Variiert; nur beim Kauf zum Erwerb der Staatsbürgerschaft vorgeschrieben</td></tr>
      <tr><td>Vereidigter Dolmetscher, Notar und Übersetzungen</td><td>Variiert</td></tr>
      <tr><td>Türkische Steuernummer</td><td>Kostenlos</td></tr>
    </tbody></table>
    <p>Die Grundbuchgebühr bemisst sich nach dem angegebenen Kaufpreis, der nicht unter dem Grundsteuerwert der Immobilie liegen darf (Gebührengesetz Nr. 492, Art. 63 und Tarif (4), Nr. 20/a). Der angegebene Preis muss dem tatsächlichen Preis entsprechen; eine zu niedrige Angabe kann Steuerstrafen nach sich ziehen. Wer welchen Teil der Gebühren trägt, können Käufer und Verkäufer vereinbaren.</p>

    <h2 id="process">Wie läuft die Eigentumsübertragung (Tapu) ab?</h2>
    <ol class="calc-steps">{STEPS}</ol>
    <p>Das Eigentum geht erst mit der Eintragung im Grundbuch über, die beim Termin im Grundbuchamt nach Unterzeichnung der amtlichen Urkunde erfolgt (türkisches ZGB, Art. 705); ein privater Kaufvertrag allein bewirkt keinen Eigentumsübergang. Prüfen Sie den Grundbuchauszug auf Hypotheken, Pfändungen und sonstige Belastungen, bevor Sie einen größeren Betrag zahlen.</p>

    <h2 id="documents">Welche Unterlagen werden benötigt?</h2>
    <ul class="checklist">{DOCS}</ul>

    <h2 id="citizenship">Türkische Staatsbürgerschaft durch Immobilienkauf?</h2>
    <p>Ja. Nach Art. 20 Abs. 2 Buchst. b der Verordnung zur Durchführung des türkischen Staatsangehörigkeitsgesetzes kann ein Ausländer, der eine Immobilie im Wert von mindestens <strong>{CIT}</strong> erwirbt, die türkische Staatsangehörigkeit beantragen, sofern im Grundbuch vermerkt wird, dass die Immobilie <strong>{NOSALE} Jahre</strong> lang nicht veräußert werden darf.</p>
    <ul>{CITC}</ul>

    <h2 id="residence">Aufenthaltserlaubnis durch Immobilienbesitz?</h2>
    <p>Der Besitz einer Immobilie in der Türkei ist ein möglicher Grund für die Erteilung einer kurzfristigen Aufenthaltserlaubnis (Gesetz Nr. 6458 über Ausländer und internationalen Schutz, Art. 31). Nach der derzeitigen Verwaltungspraxis muss die Immobilie einen Wert von mindestens <strong>{RES}</strong> aufweisen. Dabei gilt:</p>
    <ul>{RESC}</ul>

    <h2 id="remote">Kann man eine Immobilie in der Türkei aus dem Ausland kaufen?</h2>
    <p>Ja. Sie können einen Vertreter bevollmächtigen, den Kauf in Ihrem Namen abzuschließen. Die Vollmacht wird bei einem türkischen Konsulat oder vor einem Notar in Ihrem Land erteilt; im zweiten Fall sind eine Apostille und eine beglaubigte Übersetzung ins Türkische erforderlich. Die Vollmacht sollte ausdrücklich zur Durchführung des konkreten Rechtsgeschäfts berechtigen. Eine Vollmacht zum Immobilienkauf enthält in der Regel folgende Befugnisse:</p>
    <div class="dilekce">
      <p class="mahkeme">MUSTER: BEFUGNISSE IN EINER VOLLMACHT ZUM IMMOBILIENKAUF</p>
      <p>1. In meinem Namen die Immobilie in <span class="blank">Provinz (İl), Bezirk (İlçe), Stadtteil (Mahalle), Block (Ada), Parzelle (Parsel), Einheit Nr. (Bağımsız Bölüm)</span> zu erwerben und die amtliche Urkunde beim Grundbuchamt zu unterzeichnen.</p>
      <p>2. In meinem Namen eine türkische Steuernummer zu beantragen, Devisen bei einer Bank umzutauschen und die Devisenankaufsbescheinigung (DAB) zu erhalten sowie die Grundbuchgebühr, die Dienstleistungsgebühr und sonstige Zahlungen zu leisten.</p>
      <p>3. Die Pflicht-Erdbebenversicherung abzuschließen und gegebenenfalls ein Wertgutachten zu beauftragen.</p>
      <p>4. <span class="opt">In meinem Namen die für die Staatsbürgerschaft erforderlichen Eintragungen und Unterlagen zu beantragen.</span></p>
      <p>5. Mich im Zusammenhang mit diesem Kauf beim Grundbuchamt, bei Finanzämtern, Gemeinden und Versorgungsunternehmen zu vertreten.</p>
    </div>
    <p>Wenn Sie eine Immobilie in der Türkei geerbt haben, gilt ein anderes Verfahren; siehe <a class="inline" href="/de/geerbte-immobilie-tuerkei-verkaufen-aus-dem-ausland.html">Geerbte Immobilie in der Türkei aus dem Ausland verkaufen</a>.</p>

    <h2 id="faq">Häufige Fragen</h2>{FAQ_HTML}

    <p class="disclaimer"><em>Dieser Beitrag dient ausschließlich der allgemeinen Information und ersetzt keine Rechtsberatung. Die Beträge sind Schätzungen und können sich ändern.</em></p>

    <div class="cta">
      <h3>Fragen zu einem Kauf in der Türkei?</h3>
      <p>Wenn Sie Informationen von einem Anwalt wünschen, schreiben Sie uns kurz per E-Mail oder WhatsApp. Wir antworten schriftlich auf Deutsch.</p>
      <a class="btn btn-primary" href="mailto:info@avkorkmaz.com">Per E-Mail schreiben</a>
    </div>

    <div class="related">
      <h2>Weitere Informationen</h2>
      <ul>
        <li><a href="/de/kostenrechner-immobilienkauf-tuerkei.html">Kosten- und Ablaufrechner Immobilienkauf</a></li>
        <li><a href="/de/grundbuch-pruefen-vor-immobilienkauf-tuerkei.html">Grundbuch in der Türkei vor dem Kauf prüfen</a></li>
        <li><a href="/de/geerbte-immobilie-tuerkei-verkaufen-aus-dem-ausland.html">Geerbte Immobilie in der Türkei aus dem Ausland verkaufen</a></li>
        <li><a href="/anwalt-denizli-tuerkei.html">Anwalt in Denizli: Korrespondenz auf Deutsch</a></li>
        <li><a href="/en/buying-property-in-turkey.html">English: Buying Property in Turkey as a Foreigner</a></li>
      </ul>
    </div>
  </div>
'''

PAGE = dict(
    group='guide', lang='de',
    slug=SLUG,
    title='Immobilienkauf in der Türkei als Ausländer: Leitfaden',
    desc='Wer darf kaufen, Sperrgebiete, Grundbuchgebühr, Ablauf, Unterlagen, Staatsbürgerschaft und Aufenthalt – und was für Inhaber der Blauen Karte (Mavi Kart) gilt.',
    ldjson=[
        {"@context": "https://schema.org", "@type": "Article", "headline": "Immobilienkauf in der Türkei als Ausländer: Rechtlicher Leitfaden",
         "author": {"@type": "Person", "name": "Av. Berkay Korkmaz", "url": "https://avkorkmaz.com/av-berkay-korkmaz.html", "@id": "https://avkorkmaz.com/av-berkay-korkmaz.html#person"},
         "publisher": {"@type": "Organization", "name": "Korkmaz Hukuk Bürosu", "@id": "https://avkorkmaz.com/#buro"},
         "datePublished": REV, "dateModified": REV, "mainEntityOfPage": "https://avkorkmaz.com/" + SLUG, "inLanguage": "de"},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Startseite", "item": "https://avkorkmaz.com/anwalt-denizli-tuerkei.html"},
            {"@type": "ListItem", "position": 2, "name": "Immobilienkauf in der Türkei", "item": "https://avkorkmaz.com/" + SLUG}]}],
    article=ARTICLE, extra_css=G.CSS + '\n' + DILEKCE_CSS)
