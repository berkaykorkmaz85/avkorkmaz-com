import json, importlib.util, pathlib
_spec = importlib.util.spec_from_file_location('en', pathlib.Path(__file__).with_name('page_calculator.py'))
EN = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(EN)

SLUG = 'de/kostenrechner-immobilienkauf-tuerkei.html'

ARTICLE = r'''  <div class="wrap article-head">
    <p class="eyebrow">Immobilien · Deutsch</p>
    <h1>Immobilienkauf in der Türkei als Ausländer: Kosten- und Ablaufrechner</h1>
    <p class="lead">Berechnen Sie die amtlichen Kosten eines Immobilienkaufs in der Türkei, prüfen Sie die Voraussetzungen für Staatsbürgerschaft und Aufenthaltserlaubnis und erhalten Sie eine Dokumentenliste sowie einen Ablaufplan.</p>
    <p class="meta">Rechtsanwalt Berkay Korkmaz — Anwaltskammer Denizli (Reg.-Nr. 3530)<span class="dot"></span>Werte geprüft: <span data-cfg="lastReviewed">—</span></p>
  </div>

  <div class="wrap prose">
    <p class="calc-disclaimer"><strong>Türkischstämmig mit Blauer Karte (Mavi Kart)?</strong> Inhaber der Blauen Karte erwerben Immobilien wie türkische Staatsbürger; die Sonderregeln für Ausländer gelten für sie grundsätzlich nicht. Details in unserem <a class="inline" href="/de/immobilienkauf-tuerkei-auslaender.html#blaue-karte">Leitfaden</a>.</p>
    <form class="calc" id="calc" novalidate>
      <div class="calc-grid">
        <label>Staatsangehörigkeit
          <select id="c-nat" required><option value="">Land auswählen</option></select>
        </label>
        <label>Provinz
          <select id="c-prov" required><option value="">Provinz auswählen</option></select>
        </label>
        <label>Kaufpreis
          <span class="calc-price">
            <input id="c-price" type="number" inputmode="decimal" min="0" step="any" placeholder="z. B. 250000" required>
            <select id="c-cur" aria-label="Währung"><option>USD</option><option>TRY</option></select>
          </span>
        </label>
        <label>Zweck
          <select id="c-purpose">
            <option value="purchase">Nur Kauf</option>
            <option value="investment">Investition</option>
            <option value="residence">Aufenthaltserlaubnis</option>
            <option value="citizenship">Türkische Staatsbürgerschaft</option>
          </select>
        </label>
        <label class="calc-fx">Wechselkurs USD/TRY
          <input id="c-fx" type="number" inputmode="decimal" min="0" step="any">
          <small>Voreinstellung: <span data-cfg="fxLabel">—</span>. Sie können einen eigenen Kurs eingeben.</small>
        </label>
      </div>
      <button class="btn btn-primary" type="submit">Berechnen</button>
    </form>

    <div id="calc-out" hidden aria-live="polite">
      <h2 id="costs">Geschätzte Kosten</h2>
      <table class="data calc-table"><thead><tr><th>Posten</th><th>Betrag</th></tr></thead><tbody id="o-costs"></tbody></table>
      <p class="calc-total" id="o-total"></p>

      <h2 id="conditions">Voraussetzungen für Ihren Zweck</h2>
      <div id="o-purpose"></div>
      <h3>Beschränkungen für alle ausländischen Käufer</h3>
      <ul id="o-restr"></ul>

      <h2 id="documents">Dokumentenliste</h2>
      <ul class="checklist" id="o-docs"></ul>

      <h2 id="timeline">Ablauf Schritt für Schritt</h2>
      <ol class="calc-steps" id="o-steps"></ol>

      <p class="calc-disclaimer" data-cfg="disclaimer"></p>
    </div>

    <h2 id="how">Wie funktioniert der Rechner?</h2>
    <p>Der Rechner verwendet die amtlichen Sätze und Beträge, die bei einer Eigentumsübertragung in der Türkei gelten. Die Grundbuchgebühr wird auf den von Ihnen eingegebenen Preis berechnet; in der Praxis berechnet das Grundbuchamt sie auf den angegebenen Kaufpreis, der nicht unter dem Grundsteuerwert der Immobilie liegen darf. Posten, deren Höhe ein privater Anbieter festlegt, etwa das Wertgutachten oder die Prämie der Erdbebenversicherung, erscheinen als „variiert“ statt mit erfundenen Zahlen.</p>
    <p>Preise in US-Dollar werden zu dem im Formular angegebenen Kurs umgerechnet. Der Kurs wird nicht automatisch aktualisiert; für eine genauere Schätzung geben Sie den aktuellen Kurs ein.</p>
    <p>Eine ausführliche Darstellung der Regeln finden Sie in unserem Leitfaden <a class="inline" href="/de/immobilienkauf-tuerkei-auslaender.html">Immobilienkauf in der Türkei als Ausländer</a>.</p>

    <h2 id="consultation">Beratung</h2>
    <p>Wenn Sie Informationen von einem Anwalt zu Ihrem Kauf wünschen, schreiben Sie uns kurz. Wir antworten schriftlich auf Deutsch.</p>
    <p><a class="btn btn-primary" href="mailto:info@avkorkmaz.com">Per E-Mail schreiben</a> &nbsp; <a class="inline" href="https://wa.me/905071945550" rel="noopener">oder per WhatsApp</a></p>

    <p class="disclaimer"><em data-cfg="disclaimer"></em></p>

    <div class="related">
      <h2>Weitere Informationen</h2>
      <ul>
        <li><a href="/de/immobilienkauf-tuerkei-auslaender.html">Immobilienkauf in der Türkei als Ausländer: Rechtlicher Leitfaden</a></li>
        <li><a href="/de/geerbte-immobilie-tuerkei-verkaufen-aus-dem-ausland.html">Geerbte Immobilie in der Türkei aus dem Ausland verkaufen</a></li>
        <li><a href="/anwalt-denizli-tuerkei.html">Anwalt in Denizli: Korrespondenz auf Deutsch</a></li>
        <li><a href="/en/property-cost-calculator.html">English: Property Cost Calculator</a></li>
      </ul>
    </div>
  </div>
'''

UI = dict(locale='de-DE', noFee='Kostenlos', variable='Je nach Umfang', varies='Variiert', total1='Geschätzte feste Kosten: ', total2=' (etwa ', total3='), zuzüglich der Posten mit „variiert“.', atLeast=': mindestens ', yourPrice='. Ihr Preis beträgt etwa ', meets=' und erreicht damit diesen Betrag.', below=' und liegt damit unter diesem Betrag.', minInvestment='Mindestinvestition', minValue='Mindestwert der Immobilie', noSale1='Die Immobilie darf ', noSale2=' Jahre lang nicht veräußert werden (Vermerk im Grundbuch).', noExtra='Über die allgemeinen Regeln unten hinaus gelten keine weiteren Voraussetzungen.', prov1='Gewählte Provinz: ', prov2='. Ob ein bestimmtes Grundstück in einer Sperrzone liegt, prüft das Grundbuchamt für dieses Grundstück.')

PAGE = dict(
    group='calc', lang='de',
    slug=SLUG,
    title='Kostenrechner Immobilienkauf Türkei für Ausländer',
    desc='Grundbuchgebühr und amtliche Kosten eines Immobilienkaufs in der Türkei berechnen, Voraussetzungen für Staatsbürgerschaft und Aufenthalt prüfen.',
    ldjson=[
        {"@context": "https://schema.org", "@type": "WebApplication", "name": "Kosten- und Ablaufrechner Immobilienkauf Türkei",
         "url": "https://avkorkmaz.com/" + SLUG, "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": "de",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "author": {"@type": "Person", "name": "Av. Berkay Korkmaz", "url": "https://avkorkmaz.com/av-berkay-korkmaz.html", "@id": "https://avkorkmaz.com/av-berkay-korkmaz.html#person"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Startseite", "item": "https://avkorkmaz.com/anwalt-denizli-tuerkei.html"},
            {"@type": "ListItem", "position": 2, "name": "Kostenrechner Immobilienkauf", "item": "https://avkorkmaz.com/" + SLUG}]}],
    article=ARTICLE, extra_css=EN.CSS, extra_js='window.CALC_UI=' + json.dumps(UI, ensure_ascii=False) + ';\n' + EN.JS)
