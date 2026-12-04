import importlib.util, pathlib
_spec = importlib.util.spec_from_file_location('en', pathlib.Path(__file__).with_name('page_deed.py'))
EN = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(EN)

SLUG = 'de/grundbuch-pruefen-vor-immobilienkauf-tuerkei.html'
URL = 'https://avkorkmaz.com/' + SLUG
TITLE = 'Grundbuch in der Türkei vor dem Immobilienkauf prüfen'
H1 = 'Grundbuch in der Türkei vor dem Kauf prüfen: Hypotheken, Pfändungen und Vormerkungen'
DESC = 'Vor der Anzahlung den Grundbuchauszug prüfen: Hypothek, Pfändung (haciz), Vormerkungen, Nutzungsgenehmigung und offenes Hausgeld. Mit Musterschreiben.'

FAQ = [
 ('Kann ich den Grundbuchauszug einer Immobilie sehen, die mir noch nicht gehört?',
  'Das Grundbuch ist öffentlich, den vollständigen Auszug erhält aber nur, wer ein Interesse glaubhaft macht (türkisches ZGB, Art. 1020). In der Praxis lädt der Verkäufer einen aktuellen Auszug über e-Devlet herunter und gibt ihn weiter oder ermächtigt Sie über e-Devlet, die Belastungen der Immobilie in Web Tapu einzusehen; beim Termin im Grundbuchamt wird der Auszug erneut geprüft.'),
 ('Kann eine Immobilie mit Hypothek in der Türkei verkauft werden?',
  'Ja. Die Hypothek hindert den Verkauf nicht, bleibt aber nach der Übertragung auf der Immobilie. Der Verkäufer sollte den Kredit ablösen und die Hypothek vor oder beim Termin im Grundbuch löschen lassen.'),
 ('Was bedeutet haciz im Grundbuch?',
  'Haciz ist eine Pfändung, die ein Vollstreckungsamt für einen Gläubiger des Eigentümers eintragen lässt. Sie beschränkt die Verfügungsbefugnis des Eigentümers (Vollstreckungs- und Konkursgesetz, Art. 91). Die Immobilie kann trotzdem übertragen werden, die Pfändung bleibt aber bestehen, und der Käufer trägt das Risiko einer Zwangsversteigerung.'),
 ('Hafte ich für das offene Hausgeld des Verkäufers?',
  'Grundsätzlich ist das Hausgeld eine persönliche Schuld des Verkäufers. Haben die übrigen Eigentümer dafür aber eine gesetzliche Hypothek eintragen lassen (Wohnungseigentumsgesetz, Art. 22), bleibt diese auf der Wohnung. Lassen Sie sich vor der Zahlung eine schriftliche Bestätigung des Verwalters geben.'),
 ('Kann ich mich auf das Grundbuch verlassen?',
  'Wer sich gutgläubig auf das Grundbuch verlässt, wird geschützt (türkisches ZGB, Art. 1023). Niemand kann sich aber darauf berufen, eine Eintragung im Grundbuch nicht gekannt zu haben (Art. 1020); jede dort eingetragene Vormerkung wirkt also auch gegen Sie.'),
 ('Kann ich mit Ihnen auf Deutsch kommunizieren?',
  'Ja, schriftlich per E-Mail oder WhatsApp. Wir antworten schriftlich auf Deutsch.'),
]

ARTICLE = f'''
  <div class="wrap article-head">
    <p class="eyebrow">Immobilien · Deutsch</p>
    <h1>{H1}</h1>
    <p class="lead">Eine praktische Checkliste für ausländische Käufer: was das türkische Grundbuch zeigt, wie Sie den Auszug vor der Zahlung einsehen und welche Eintragungen Vorsicht erfordern.</p>
    <p class="meta">Rechtsanwalt Berkay Korkmaz — Anwaltskammer Denizli (Reg.-Nr. 3530)<span class="dot"></span>Aktualisiert: 4. Dezember 2026</p>
  </div>

  <div class="wrap prose">
    <nav class="toc" aria-label="Inhalt">
    <p class="toc-baslik">Inhalt</p>
    <ol>
      <li><a href="#short-answer">Kurz gesagt</a></li>
      <li><a href="#what-it-shows">Was der Auszug zeigt</a></li>
      <li><a href="#how-to-see">Einsicht in den Auszug</a></li>
      <li><a href="#mortgage">Hypothek (ipotek)</a></li>
      <li><a href="#haciz">Pfändung (haciz)</a></li>
      <li><a href="#annotations">Weitere Vormerkungen</a></li>
      <li><a href="#permit">Nutzungsgenehmigung (iskân)</a></li>
      <li><a href="#dues">Offenes Hausgeld</a></li>
      <li><a href="#shares">Kauf eines Anteils</a></li>
      <li><a href="#when">Wann prüfen?</a></li>
      <li><a href="#sample-letter">Musterschreiben</a></li>
      <li><a href="#faq">Häufige Fragen</a></li>
    </ol>
  </nav>
    <p>Sie haben in der Türkei eine Wohnung oder ein Haus gefunden, und der Verkäufer oder der Makler verlangt eine Anzahlung. Bevor Sie etwas zahlen, prüfen Sie den Grundbuchauszug (tapu kaydı). Die Eigentumsurkunde (tapu senedi) zeigt den Eigentümer; Schulden, gerichtliche Verfügungsverbote und Verträge stehen aber im Grundbuch selbst. Dieser Beitrag erklärt, worauf Sie achten sollten.</p>

    <h2 id="short-answer">Kurz gesagt</h2>
    <p>Verlangen Sie vom Verkäufer einen aktuellen Grundbuchauszug, der höchstens einige Tage alt ist. Prüfen Sie den Eigentümer, den Anteil und die drei Abschnitte, in denen sich Risiken zeigen: <strong>Grundpfandrechte</strong> (rehin / ipotek), <strong>Vormerkungen</strong> (şerh), etwa eine Pfändung (haciz) oder eine einstweilige Verfügung, und <strong>Anmerkungen</strong> (beyan). Prüfen Sie außerdem die Nutzungsgenehmigung bei der Gemeinde und offenes Hausgeld beim Verwalter. Leisten Sie eine Anzahlung erst nach diesen Prüfungen, und lassen Sie den Auszug am Tag des Termins im Grundbuchamt erneut prüfen.</p>

    <h2 id="what-it-shows">Was zeigt ein türkischer Grundbuchauszug?</h2>
    <p>Das Grundbuchblatt (tapu kütüğü) einer Immobilie zeigt unter anderem:</p>
    <ul>
      <li><strong>Angaben zur Immobilie:</strong> Provinz, Bezirk, Block (ada), Parzelle (parsel), Fläche und Art der Immobilie, etwa eine Wohnung mit eingetragenem Wohnungseigentum (kat mülkiyeti) oder in der Vorstufe zum Wohnungseigentum (kat irtifakı).</li>
      <li><strong>Eigentümer und Anteil:</strong> wem die Immobilie gehört und ob sie einer Person allein oder mehreren Miteigentümern gehört.</li>
      <li><strong>Hypotheken:</strong> durch die Immobilie gesicherte Kredite, mit Gläubiger und Betrag.</li>
      <li><strong>Vormerkungen (şerh):</strong> Rechte und Beschränkungen, die so eingetragen sind, dass sie auch gegen spätere Käufer wirken, etwa ein Kaufvorvertrag, ein Mietvertrag, ein Vorkaufsrecht, eine Pfändung oder eine einstweilige Verfügung (türkisches ZGB, Art. 1009–1010).</li>
      <li><strong>Anmerkungen (beyan):</strong> Hinweise wie öffentlich-rechtliche Beschränkungen der Immobilie (türkisches ZGB, Art. 1012).</li>
    </ul>
    <p>Das Grundbuch ist öffentlich, und niemand kann sich darauf berufen, eine Eintragung nicht gekannt zu haben (türkisches ZGB, Art. 1020). Das wirkt in beide Richtungen: Wer sich gutgläubig auf das Grundbuch verlässt, wird geschützt (Art. 1023), aber jede eingetragene Vormerkung wirkt gegen den Käufer, ob er sie gelesen hat oder nicht.</p>

    <h2 id="how-to-see">Wie kann ein Käufer den Grundbuchauszug vor dem Kauf einsehen?</h2>
    <p>Wer ein Interesse glaubhaft macht, kann beim Grundbuchamt Einsicht in das Grundbuchblatt verlangen (türkisches ZGB, Art. 1020). In der Praxis gibt es folgende Wege:</p>
    <ol>
      <li><strong>Über den Verkäufer:</strong> Der Eigentümer kann die Immobilie über e-Devlet abrufen („Tapu Bilgileri Sorgulama“) und Ihnen einen aktuellen Auszug geben.</li>
      <li><strong>Ermächtigung über e-Devlet:</strong> e-Devlet bietet einen Dienst zur Einsichtsermächtigung („Taşınmaz Yetkilendirme İşlemleri“), mit dem der Eigentümer eine andere Person ermächtigen kann, die Belastungen (takyidat) der Immobilie in Web Tapu, dem Online-System des Grundbuchamts, einzusehen.</li>
      <li><strong>Über Ihren Anwalt:</strong> Ihr Anwalt kann den Auszug anfordern, prüfen und Ihnen jede Eintragung verständlich erklären.</li>
    </ol>
    <p>Die öffentliche Parzellenkarte der Generaldirektion für Grundbuch und Kataster (Parsel Sorgu) zeigt Lage und Fläche einer Parzelle, aber keine Hypotheken oder Vormerkungen. Nutzen Sie sie, um die Lage zu bestätigen, nicht als Ersatz für den Auszug.</p>
    <p>Weigert sich der Verkäufer, den Auszug vorzulegen, ist das ein Warnsignal: Leisten Sie dann keine Anzahlung.</p>

    <h2 id="mortgage">Was gilt, wenn auf der Immobilie eine Hypothek (ipotek) lastet?</h2>
    <p>Eine Hypothek hindert den Verkauf nicht. Sie ist jedoch ein Recht an der Immobilie selbst: Sie bleibt nach der Übertragung bestehen, und der Gläubiger kann weiterhin in die Immobilie vollstrecken. Viele Immobilien in der Türkei werden mit Bankkrediten gekauft; eine Hypothek im Auszug ist daher häufig.</p>
    <p>Üblicherweise löst der Verkäufer den Kredit ab und lässt die Hypothek vor oder beim Termin löschen (ipotek fekki). Wird der Kredit aus dem Kaufpreis selbst abgelöst, müssen Zahlung und Löschung mit der Bank abgestimmt werden. Vor der Unterschrift sollte der Auszug zeigen, dass die Hypothek gelöscht ist, oder es sollte eine schriftliche Vereinbarung über die Löschung vorliegen.</p>

    <h2 id="haciz">Was bedeutet haciz (Pfändung) im Grundbuch?</h2>
    <p>Haciz ist eine Pfändung, die ein Vollstreckungsamt für einen Gläubiger des Eigentümers veranlasst. Mit der Pfändung ist die Verfügungsbefugnis des Eigentümers beschränkt, und die Pfändung wird dem Grundbuch mitgeteilt (Vollstreckungs- und Konkursgesetz, Art. 91). Die Immobilie kann zwar übertragen werden, die Pfändung bleibt jedoch als Belastung bestehen, und der Gläubiger kann weiterhin die Zwangsversteigerung beantragen. Wer eine gepfändete Immobilie kauft, übernimmt also das Risiko der Schulden des Eigentümers.</p>
    <p>Zeigt der Auszug eine Pfändung, muss der Verkäufer die Schuld begleichen und die Pfändung vom Vollstreckungsamt aufheben lassen, bevor Sie zahlen. Verlangen Sie das Schreiben des Vollstreckungsamts und vergewissern Sie sich, dass die Pfändung nicht mehr im Auszug erscheint.</p>

    <h2 id="annotations">Welche weiteren Vormerkungen sollten einen Käufer beunruhigen?</h2>
    <ul>
      <li><strong>Einstweilige Verfügung (ihtiyati tedbir):</strong> Ein Gericht hat die Verfügung über die Immobilie beschränkt, meist wegen eines Rechtsstreits über sie. Solange sie besteht, nimmt das Grundbuchamt die Übertragung in der Regel nicht vor; leisten Sie keine Anzahlung und unterschreiben Sie nichts, bevor sie aufgehoben ist (türkisches ZGB, Art. 1010).</li>
      <li><strong>Kaufvorvertrag (satış vaadi):</strong> Der Eigentümer hat die Immobilie bereits einer anderen Person versprochen, und diese kann seine Rechte aus dem Vorvertrag auch Ihnen gegenüber geltend machen (türkisches ZGB, Art. 1009).</li>
      <li><strong>Mietvertrag (kira):</strong> Ein vorgemerkter Mietvertrag bindet den neuen Eigentümer. Beachten Sie, dass auch ein nicht vorgemerkter Mietvertrag beim Verkauf einer vermieteten Immobilie auf den neuen Eigentümer übergeht (türkisches Obligationenrecht, Art. 310); ein neuer Eigentümer, der die Immobilie selbst benötigt, kann den Mietvertrag nur durch Klage und unter strengen Fristen beenden (Art. 351). Ist die Immobilie vermietet, lassen Sie sich den Mietvertrag vor dem Kauf zeigen.</li>
      <li><strong>Bauvertrag gegen Grundstücksanteil (arsa payı karşılığı inşaat):</strong> bei Neubauten häufig; er zeigt, dass Bauträger und Grundstückseigentümer gegenseitige Pflichten haben.</li>
      <li><strong>Konkurs oder Nachlassverfahren (konkordato):</strong> Gegen den Eigentümer läuft ein Insolvenzverfahren, das die Verfügung beschränkt.</li>
      <li><strong>Anmerkungen:</strong> Hinweise wie Denkmalschutz oder die Einstufung als Risikogebäude (riskli yapı) können einschränken, was Sie mit der Immobilie tun dürfen.</li>
    </ul>
    <p>Im Auszug sind diese Eintragungen oft abgekürzt. Ist eine Eintragung unklar, klären Sie ihre Bedeutung vor der Zahlung.</p>

    <h2 id="permit">Zeigt das Grundbuch, ob das Gebäude eine Nutzungsgenehmigung (iskân) hat?</h2>
    <p>Nicht zuverlässig. Ein fertiggestelltes Gebäude benötigt eine Nutzungsgenehmigung (yapı kullanma izin belgesi, umgangssprachlich iskân) der Gemeinde (türkisches Baugesetz Nr. 3194, Art. 30). Eine Wohnung mit eingetragenem Wohnungseigentum (kat mülkiyeti) deutet in der Regel auf ein fertiggestelltes Gebäude hin, die Vorstufe zum Wohnungseigentum (kat irtifakı) meist auf ein Gebäude, das noch nicht fertig ist oder noch keine Nutzungsgenehmigung hat; manche ältere Gebäude bleiben allerdings in der Vorstufe, obwohl eine Genehmigung vorliegt. Lassen Sie sich die Genehmigung von der Gemeinde oder vom Verkäufer zeigen und vergleichen Sie die Wohnung mit dem genehmigten Projekt: Anbauten und umgenutzte Räume sind ein häufiges Problem.</p>

    <h2 id="dues">Übernehme ich das offene Hausgeld (aidat) des Verkäufers?</h2>
    <p>Grundsätzlich ist das Hausgeld eine persönliche Schuld des Eigentümers, bei dem es entstanden ist. Zahlt der Eigentümer jedoch gerichtlich festgestelltes Hausgeld nicht, können die übrigen Eigentümer für diesen Betrag eine gesetzliche Hypothek auf der Wohnung eintragen lassen (Wohnungseigentumsgesetz Nr. 634, Art. 22); sie bleibt nach dem Verkauf auf der Wohnung. Lassen Sie sich vom Verwalter schriftlich bestätigen, dass kein Hausgeld offen ist, und prüfen Sie den Auszug auf eine solche Hypothek.</p>

    <h2 id="shares">Was gilt, wenn ich nur einen Anteil an der Immobilie kaufe?</h2>
    <p>Steht eine Immobilie im Miteigentum (paylı mülkiyet) und kaufen Sie den Anteil eines Miteigentümers, können die übrigen Miteigentümer ihr <strong>Vorkaufsrecht</strong> (önalım hakkı) ausüben und den Anteil zu denselben Bedingungen von Ihnen übernehmen (türkisches ZGB, Art. 732). Der Verkauf ist ihnen über einen Notar mitzuteilen; ihr Recht erlischt drei Monate nach der Mitteilung, spätestens ein Jahr nach dem Verkauf (Art. 733 in der Fassung des Gesetzes Nr. 7571). Der Kauf eines Grundstücksanteils führt außerdem häufig zu Streit darüber, wer welchen Teil nutzt; prüfen Sie das daher vor dem Kauf sorgfältig.</p>

    <h2 id="when">Wann sollte das Grundbuch geprüft werden?</h2>
    <p>Prüfen Sie den Auszug zweimal:</p>
    <ol>
      <li><strong>Vor der Anzahlung oder einem Vorvertrag:</strong> In dieser Phase geht am häufigsten Geld verloren.</li>
      <li><strong>Am Tag des Termins im Grundbuchamt:</strong> Eine neue Pfändung oder Verfügung kann jederzeit eingetragen werden; der Auszug muss daher im Zeitpunkt der Übertragung aktuell sein. Der Beamte des Grundbuchamts prüft beim Termin das aktuelle Grundbuchblatt; lassen Sie sich jede neue Eintragung vor der Unterschrift erklären.</li>
    </ol>
    <p>Das Eigentum geht erst mit der Eintragung im Grundbuch über (türkisches ZGB, Art. 705). Ein privater Kaufvertrag macht Sie nicht zum Eigentümer; Zahlungen vor der Übertragung sind daher mit einem Risiko verbunden.</p>

    <h2 id="sample-letter">Musterschreiben: Unterlagen beim Verkäufer anfordern</h2>
    <p>Sie können den folgenden Text anpassen und dem Verkäufer oder Makler per E-Mail senden, bevor Sie etwas zahlen:</p>
    <div class="dilekce">
      <p>Sehr geehrte Damen und Herren,</p>
      <p>bezüglich der Immobilie [Provinz, Bezirk, Block (ada) …, Parzelle (parsel) …, Einheit Nr. …] bitte ich Sie, mir vor einer Anzahlung folgende Unterlagen zu übermitteln:</p>
      <ol>
        <li>einen aktuellen Grundbuchauszug (tapu kaydı), höchstens drei Tage alt, mit allen Hypotheken, Vormerkungen und Anmerkungen;</li>
        <li>die Nutzungsgenehmigung (yapı kullanma izin belgesi) des Gebäudes;</li>
        <li>eine schriftliche Bestätigung des Verwalters, dass für die Einheit kein Hausgeld offen ist;</li>
        <li>falls der Auszug eine Hypothek oder Pfändung zeigt: eine schriftliche Bestätigung, wie und wann sie vor der Übertragung gelöscht wird.</li>
      </ol>
      <p>Eine Anzahlung leiste ich erst nach Prüfung dieser Unterlagen.</p>
      <p>Mit freundlichen Grüßen<br>[Ihr Name]</p>
    </div>

    <h2 id="checklist">Checkliste</h2>
    <ul class="checklist">
      <li>Aktueller Grundbuchauszug liegt vor und ist geprüft: Eigentümer, Anteil, Art der Immobilie.</li>
      <li>Keine Hypothek, oder eine schriftliche Löschungsvereinbarung mit der Bank.</li>
      <li>Keine Pfändung (haciz), einstweilige Verfügung oder Kaufvorvertrag vorgemerkt.</li>
      <li>Anmerkungen verstanden.</li>
      <li>Nutzungsgenehmigung (iskân) bei der Gemeinde geprüft.</li>
      <li>Schriftliche Bestätigung zum Hausgeld liegt vor.</li>
      <li>Auszug am Tag des Termins erneut geprüft.</li>
    </ul>

    <h2 id="faq">Häufige Fragen</h2>
''' + EN.faq_html(FAQ) + '''
    <p class="disclaimer"><em>Dieser Beitrag bietet nur allgemeine Informationen und ersetzt keine Rechtsberatung. Die rechtliche Beurteilung hängt stets von den Umständen des Einzelfalls ab.</em></p>

    <div class="cta">
      <h3>Sie kaufen eine Immobilie in der Türkei?</h3>
      <p>Wenn Sie Informationen von einem Anwalt wünschen, senden Sie uns den Grundbuchauszug und eine kurze Schilderung per E-Mail oder WhatsApp. Wir antworten schriftlich auf Deutsch.</p>
      <a class="btn btn-primary" href="mailto:info@avkorkmaz.com">Per E-Mail schreiben</a>
    </div>

    <div class="related">
      <h2>Weitere Informationen</h2>
      <ul>
        <li><a href="/de/immobilienkauf-tuerkei-auslaender.html">Immobilienkauf in der Türkei als Ausländer: Rechtlicher Leitfaden</a></li>
        <li><a href="/de/kostenrechner-immobilienkauf-tuerkei.html">Kosten- und Ablaufrechner Immobilienkauf</a></li>
        <li><a href="/de/geerbte-immobilie-tuerkei-verkaufen-aus-dem-ausland.html">Geerbte Immobilie in der Türkei aus dem Ausland verkaufen</a></li>
        <li><a href="/en/check-title-deed-before-buying-property-in-turkey.html">English: How to Check a Title Deed in Turkey</a></li>
      </ul>
    </div>
  </div>
'''

PAGE = dict(group='deed', lang='de', slug=SLUG, title=TITLE, desc=DESC,
            ldjson=EN.ldjson('de', H1, DESC, FAQ, 'Startseite', 'https://avkorkmaz.com/anwalt-denizli-tuerkei.html', TITLE, URL), article=ARTICLE, extra_css=EN.DILEKCE_CSS)
