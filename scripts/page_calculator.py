SLUG = 'en/property-cost-calculator.html'

FORM = r'''    <form class="calc consult" name="consultation-en" method="POST" data-netlify="true" netlify-honeypot="bot-field">
      <input type="hidden" name="form-name" value="consultation-en">
      <p hidden><label>Do not fill this in: <input name="bot-field"></label></p>
      <div class="calc-grid">
        <label>Name<input name="name" type="text" autocomplete="name" required></label>
        <label>E-mail<input name="email" type="email" autocomplete="email" required></label>
        <label>Nationality<input name="nationality" type="text" autocomplete="country-name"></label>
        <label>Subject
          <select name="subject">
            <option>Buying property</option><option>Citizenship by investment</option><option>Residence permit</option><option>Other</option>
          </select>
        </label>
      </div>
      <label>Message<textarea name="message" rows="5" required></textarea></label>
      <label class="consent"><input type="checkbox" name="consent" value="yes" required> I have read the <a class="inline" href="/en/privacy-notice.html">privacy notice</a> and consent to the processing of my personal data, including its transfer abroad, for the purpose of answering my request.</label>
      <button class="btn btn-primary" type="submit">Send</button>
    </form>'''

# shortcut: consultation form disabled until the English privacy notice text is provided; then set USE_FORM = True
USE_FORM = False
CONTACT_LINKS = r'''    <p><a class="btn btn-primary" href="mailto:info@avkorkmaz.com">Write by e-mail</a> &nbsp; <a class="inline" href="https://wa.me/905071945550" rel="noopener">or on WhatsApp</a></p>'''

ARTICLE = r'''  <div class="wrap article-head">
    <p class="eyebrow">Real Estate · English</p>
    <h1>Buying Property in Turkey as a Foreigner: Cost and Process Calculator</h1>
    <p class="lead">Estimate the official costs of buying property in Turkey, see the conditions that apply to citizenship and residence permit purchases, and get a document checklist and a step-by-step timeline.</p>
    <p class="meta">Att. Berkay Korkmaz — Denizli Bar Association (Reg. No: 3530)<span class="dot"></span>Figures last reviewed: <span data-cfg="lastReviewed">—</span></p>
  </div>

  <div class="wrap prose">
    <form class="calc" id="calc" novalidate>
      <div class="calc-grid">
        <label>Nationality
          <select id="c-nat" required><option value="">Select a country</option></select>
        </label>
        <label>Province
          <select id="c-prov" required><option value="">Select a province</option></select>
        </label>
        <label>Purchase price
          <span class="calc-price">
            <input id="c-price" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 250000" required>
            <select id="c-cur" aria-label="Currency"><option>USD</option><option>TRY</option></select>
          </span>
        </label>
        <label>Purpose
          <select id="c-purpose">
            <option value="purchase">Purchase only</option>
            <option value="investment">Investment</option>
            <option value="residence">Residence permit</option>
            <option value="citizenship">Turkish citizenship</option>
          </select>
        </label>
        <label class="calc-fx">USD/TRY exchange rate
          <input id="c-fx" type="number" inputmode="decimal" min="0" step="any">
          <small>Default: <span data-cfg="fxLabel">—</span>. You can enter your own rate.</small>
        </label>
      </div>
      <button class="btn btn-primary" type="submit">Calculate</button>
    </form>

    <div id="calc-out" hidden aria-live="polite">
      <h2 id="costs">Estimated costs</h2>
      <table class="data calc-table"><thead><tr><th>Item</th><th>Estimate</th></tr></thead><tbody id="o-costs"></tbody></table>
      <p class="calc-total" id="o-total"></p>

      <h2 id="conditions">Conditions for your purpose</h2>
      <div id="o-purpose"></div>
      <h3>Restrictions that apply to all foreign buyers</h3>
      <ul id="o-restr"></ul>

      <h2 id="documents">Document checklist</h2>
      <ul class="checklist" id="o-docs"></ul>

      <h2 id="timeline">Step-by-step process</h2>
      <ol class="calc-steps" id="o-steps"></ol>

      <p class="calc-disclaimer" data-cfg="disclaimer"></p>
    </div>

    <h2 id="how">How does this calculator work?</h2>
    <p>The calculator uses the official fee rates and amounts that apply to property transfers in Turkey. The title deed fee is calculated on the purchase price you enter; in practice the Land Registry calculates it on the declared price, which may not be lower than the property's municipal tax value. Items whose cost is set by a private provider, such as the valuation report or the earthquake insurance premium, are shown as "varies" rather than with an invented figure.</p>
    <p>Prices in US dollars are converted at the exchange rate shown in the form. The rate does not update automatically; enter the current rate if you want a more precise estimate.</p>
    <p>For a full explanation of the rules, see our guide <a class="inline" href="/en/buying-property-in-turkey.html">Buying Property in Turkey as a Foreigner</a>.</p>

    <h2 id="consultation">Request a consultation</h2>
    <p>If you would like information from a lawyer about your purchase, you can send a short message below. We reply in English, in writing.</p>
{CONTACT}

    <p class="disclaimer"><em data-cfg="disclaimer"></em></p>

    <div class="related">
      <h2>Related</h2>
      <ul>
        <li><a href="/en/buying-property-in-turkey.html">Buying Property in Turkey as a Foreigner: Legal Guide</a></li>
        <li><a href="/en/selling-inherited-property-in-turkey-from-abroad.html">Selling Inherited Property in Turkey from Abroad</a></li>
        <li><a href="/en/legal-calculators.html">All Legal Calculators</a></li>
        <li><a href="/english-speaking-lawyer-denizli.html">English-Speaking Lawyer in Denizli</a></li>
      </ul>
    </div>
  </div>
'''

CSS = r'''
.calc{background:var(--paper-high); border:1px solid var(--paper-line); border-radius:4px; padding:24px; margin:28px 0;}
.calc-grid{display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:16px 20px; margin-bottom:20px;}
.calc label{display:flex; flex-direction:column; gap:6px; font-size:14px; font-weight:500; color:var(--text);}
.calc input,.calc select,.calc textarea{font:inherit; font-size:15px; padding:10px 12px; border:1px solid var(--paper-line); border-radius:4px; background:#fff; color:var(--text); width:100%; box-sizing:border-box;}
.calc input:focus-visible,.calc select:focus-visible,.calc textarea:focus-visible{outline:2px solid var(--ink); outline-offset:1px;}
.calc-price{display:flex; gap:8px;} .calc-price select{width:96px; flex:none;}
.calc-fx small{font-weight:400; color:var(--text-muted); font-size:13px;}
.calc textarea{resize:vertical;}
.calc .consent{flex-direction:row; align-items:flex-start; gap:10px; font-weight:400; margin:16px 0 20px;}
.calc .consent input{width:auto; margin-top:3px;}
.calc-table td:last-child{text-align:right; font-variant-numeric:tabular-nums; white-space:nowrap;}
.calc-total{font-weight:600; margin-top:12px;}
.calc-note{display:block; font-size:13px; color:var(--text-muted); font-weight:400;}
.calc-ok{color:#2f6b45;} .calc-no{color:#9a2f2f;}
.calc-steps li{margin-bottom:10px;}
.calc-disclaimer{border-left:3px solid var(--ink); padding:10px 14px; background:var(--paper-high); font-size:14px;}
@media (max-width:640px){ .calc{padding:18px;} .calc-grid{grid-template-columns:1fr;} .calc-table thead{display:none;} .calc-table td{display:block; border:0;} .calc-table tr{display:block; border-bottom:1px solid var(--paper-line); padding:8px 0;} .calc-table td:last-child{text-align:left; padding-top:0; font-weight:600;} }
'''

JS = r'''
(function(){
  var U=window.CALC_UI, LANG=document.documentElement.lang||'en';
  function merge(a,b){for(var k in b){if(b[k]&&typeof b[k]==='object'&&a[k]&&typeof a[k]==='object')merge(a[k],b[k]);else a[k]=b[k];}}
  var ISO='AF AL DZ AD AO AG AR AM AU AT AZ BS BH BD BB BY BE BZ BJ BT BO BA BW BR BN BG BF BI CV KH CM CA CF TD CL CN CO KM CG CD CR CI HR CU CY CZ DK DJ DM DO EC EG SV GQ ER EE SZ ET FJ FI FR GA GM GE DE GH GR GD GT GN GW GY HT HN HU IS IN ID IR IQ IE IL IT JM JP JO KZ KE KI XK KW KG LA LV LB LS LR LY LI LT LU MG MW MY MV ML MT MH MR MU MX FM MD MC MN ME MA MZ MM NA NR NP NL NZ NI NE NG KP MK NO OM PK PW PS PA PG PY PE PH PL PT QA RO RU RW KN LC VC WS SM ST SA SN RS SC SL SG SK SI SB SO ZA KR SS ES LK SD SR SE CH SY TW TJ TZ TH TL TG TO TT TN TM TV UG UA AE GB US UY UZ VU VA VE VN YE ZM ZW'.split(' ');
  var PROV='Adana Adıyaman Afyonkarahisar Ağrı Aksaray Amasya Ankara Antalya Ardahan Artvin Aydın Balıkesir Bartın Batman Bayburt Bilecik Bingöl Bitlis Bolu Burdur Bursa Çanakkale Çankırı Çorum Denizli Diyarbakır Düzce Edirne Elazığ Erzincan Erzurum Eskişehir Gaziantep Giresun Gümüşhane Hakkari Hatay Iğdır Isparta İstanbul İzmir Kahramanmaraş Karabük Karaman Kars Kastamonu Kayseri Kilis Kırıkkale Kırklareli Kırşehir Kocaeli Konya Kütahya Malatya Manisa Mardin Mersin Muğla Muş Nevşehir Niğde Ordu Osmaniye Rize Sakarya Samsun Şanlıurfa Siirt Sinop Şırnak Sivas Tekirdağ Tokat Trabzon Tunceli Uşak Van Yalova Yozgat Zonguldak'.split(' ');
  var $=function(id){return document.getElementById(id)};
  var names=(window.Intl&&Intl.DisplayNames)?new Intl.DisplayNames([LANG],{type:'region'}):null;
  var countries=ISO.map(function(c){return {c:c,n:names?names.of(c):c}}).sort(function(a,b){return a.n.localeCompare(b.n)});
  countries.forEach(function(x){var o=document.createElement('option');o.value=x.c;o.textContent=x.n;$('c-nat').appendChild(o)});
  PROV.forEach(function(p){var o=document.createElement('option');o.value=p;o.textContent=p;$('c-prov').appendChild(o)});
  var tl=new Intl.NumberFormat(U.locale,{style:'currency',currency:'TRY',maximumFractionDigits:0});
  var usd=new Intl.NumberFormat(U.locale,{style:'currency',currency:'USD',maximumFractionDigits:0});
  function li(text,cls){var e=document.createElement('li');e.textContent=text;if(cls)e.className=cls;return e}
  function row(label,value,note){var tr=document.createElement('tr');var a=document.createElement('td');a.textContent=label;if(note){var s=document.createElement('span');s.className='calc-note';s.textContent=note;a.appendChild(s)}var b=document.createElement('td');b.textContent=value;tr.appendChild(a);tr.appendChild(b);return tr}
  Promise.all([fetch('/data/property-config.json').then(function(r){return r.json()}), LANG==='en'?null:fetch('/data/property-text-'+LANG+'.json').then(function(r){return r.json()})]).then(function(res){var cfg=res[0]; if(res[1])merge(cfg,res[1]);
    var fx=cfg.fx.USDTRY;
    function showFx(){ $('c-fx').value=fx.value;
      document.querySelectorAll('[data-cfg]').forEach(function(el){var k=el.getAttribute('data-cfg');
        el.textContent=k==='lastReviewed'?cfg.lastReviewed:k==='fxLabel'?(fx.value+' TRY ('+fx.label+', '+fx.date+')'):cfg[k]}); }
    showFx();
    // live CBRT rate arrives later; never overwrite a rate the user has typed
    var typed=false; $('c-fx').addEventListener('input',function(){typed=true});
    fetch('/api/fx').then(function(r){return r.ok?r.json():null}).then(function(l){ if(l&&l.value>0&&!typed){fx.value=l.value; fx.date=l.date; showFx();} }).catch(function(){});
    $('calc').addEventListener('submit',function(ev){
      ev.preventDefault();
      if(!$('calc').reportValidity())return;
      var rate=parseFloat($('c-fx').value)||fx.value, price=parseFloat($('c-price').value);
      var priceTRY=$('c-cur').value==='USD'?price*rate:price, priceUSD=priceTRY/rate;
      var c=cfg.costs, body=$('o-costs'); body.innerHTML='';
      var fee=priceTRY*c.titleDeedFeeBuyer.value;
      body.appendChild(row(c.titleDeedFeeBuyer.label,tl.format(fee),c.titleDeedFeeBuyer.basis+' '+c.titleDeedFeeBuyer.note));
      var f=c.revolvingFundFee, fmin=f.base*f.coefMin, fmax=f.base*f.coefMax;
      body.appendChild(row(f.label,tl.format(fmin)+' – '+tl.format(fmax),f.note));
      body.appendChild(row(c.revolvingFundForeignSurcharge.label,tl.format(c.revolvingFundForeignSurcharge.value)));
      ['valuationReport','earthquakeInsurance','swornTranslator','notaryTranslation','taxNumber','legalServices'].forEach(function(k){
        var x=c[k]; body.appendChild(row(x.label,x.type==='free'?U.noFee:(x.type==='variable'?U.variable:U.varies),x.note))});
      var add=c.revolvingFundForeignSurcharge.value;
      $('o-total').textContent=U.total1+tl.format(fee+fmin+add)+' – '+tl.format(fee+fmax+add)+U.total2+usd.format((fee+fmin+add)/rate)+' – '+usd.format((fee+fmax+add)/rate)+U.total3;
      var p=cfg.purposes[$('c-purpose').value], box=$('o-purpose'); box.innerHTML='';
      var h=document.createElement('h3');h.textContent=p.label;box.appendChild(h);
      var ul=document.createElement('ul');
      function threshold(t,what){if(!t)return;var ok=priceUSD>=t.value;
        ul.appendChild(li(what+U.atLeast+usd.format(t.value)+U.yourPrice+usd.format(priceUSD)+(ok?U.meets:U.below),ok?'calc-ok':'calc-no'))}
      threshold(p.minInvestmentUSD,U.minInvestment);
      threshold(p.minValueUSD,U.minValue);
      if(p.noSaleYears)ul.appendChild(li(U.noSale1+p.noSaleYears.value+U.noSale2));
      (p.conditions||[]).forEach(function(x){ul.appendChild(li(x.text))});
      if(!ul.children.length)ul.appendChild(li(U.noExtra));
      box.appendChild(ul);
      var nat=cfg.restrictions.nationalityNotes.countries[$('c-nat').value];
      if(nat){var w=document.createElement('p');w.className='calc-no';w.textContent=nat;box.appendChild(w)}
      var r=$('o-restr'); r.innerHTML=''; cfg.restrictions.general.forEach(function(x){r.appendChild(li(x.text))});
      r.appendChild(li(U.prov1+$('c-prov').value+U.prov2));
      var d=$('o-docs'); d.innerHTML=''; cfg.documents.forEach(function(x){d.appendChild(li(x.text))});
      var s=$('o-steps'); s.innerHTML=''; cfg.steps.forEach(function(x){var e=li('');var b=document.createElement('strong');b.textContent=x.title+'. ';e.appendChild(b);e.appendChild(document.createTextNode(x.text));s.appendChild(e)});
      $('calc-out').hidden=false; $('calc-out').scrollIntoView({behavior:'smooth',block:'start'});
    });
  });
})();
'''

UI = dict(locale='en-US', noFee='No fee', variable='Variable', varies='Varies', total1='Estimated fixed costs: ', total2=' (about ', total3='), plus the items marked "varies".', atLeast=': at least ', yourPrice='. Your price is about ', meets=', which meets this amount.', below=', which is below this amount.', minInvestment='Minimum investment', minValue='Minimum property value', noSale1='The property may not be sold for ', noSale2=' years (annotation in the land register).', noExtra='No additional conditions apply beyond the general rules below.', prov1='Province selected: ', prov2='. Whether a specific parcel lies in a restricted zone is checked by the Land Registry for that parcel.')

ARTICLE = ARTICLE.replace('{CONTACT}', FORM if USE_FORM else CONTACT_LINKS)

PAGE = dict(
    group='calc',
    slug=SLUG,
    title='Turkey Property Purchase Cost Calculator for Foreigners',
    desc='Estimate title deed fees and official costs of buying property in Turkey, check citizenship and residence permit conditions, and get a document checklist.',
    ldjson=[
        {"@context": "https://schema.org", "@type": "WebApplication", "name": "Buying Property in Turkey as a Foreigner – Cost and Process Calculator",
         "url": "https://avkorkmaz.com/" + SLUG, "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": "en",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "author": {"@type": "Person", "name": "Av. Berkay Korkmaz", "@id": "https://avkorkmaz.com/av-berkay-korkmaz.html#person"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://avkorkmaz.com/"},
            {"@type": "ListItem", "position": 2, "name": "Property Cost Calculator", "item": "https://avkorkmaz.com/" + SLUG}]}],
    article=ARTICLE, extra_css=CSS, extra_js='window.CALC_UI='+__import__('json').dumps(UI,ensure_ascii=False)+';\n'+JS)
