import json, importlib.util, pathlib
_spec = importlib.util.spec_from_file_location('en', pathlib.Path(__file__).with_name('page_calculator.py'))
EN = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(EN)

SLUG = 'ar/hasibat-takalif-shiraa-aqar.html'

ARTICLE = r'''  <div class="wrap article-head">
    <p class="eyebrow">العقارات · العربية</p>
    <h1>شراء العقار في تركيا للأجانب: حاسبة التكاليف وخطوات المعاملة</h1>
    <p class="lead">احسبوا التكاليف الرسمية لشراء عقار في تركيا، وتعرّفوا على شروط الحصول على الجنسية أو الإقامة، واحصلوا على قائمة بالمستندات وخطوات المعاملة.</p>
    <p class="meta">المحامي بيركاي كوركماز — نقابة محامي دنيزلي (رقم القيد 3530)<span class="dot"></span>آخر مراجعة للأرقام: <span data-cfg="lastReviewed">—</span></p>
  </div>

  <div class="wrap prose">
    <form class="calc" id="calc" novalidate>
      <div class="calc-grid">
        <label>الجنسية
          <select id="c-nat" required><option value="">اختاروا الدولة</option></select>
        </label>
        <label>الولاية
          <select id="c-prov" required><option value="">اختاروا الولاية</option></select>
        </label>
        <label>سعر الشراء
          <span class="calc-price">
            <input id="c-price" type="number" inputmode="decimal" min="0" step="any" placeholder="مثال: 250000" required>
            <select id="c-cur" aria-label="العملة"><option>USD</option><option>TRY</option></select>
          </span>
        </label>
        <label>الغرض
          <select id="c-purpose">
            <option value="purchase">الشراء فقط</option>
            <option value="investment">الاستثمار</option>
            <option value="residence">الإقامة</option>
            <option value="citizenship">الجنسية التركية</option>
          </select>
        </label>
        <label class="calc-fx">سعر صرف الدولار مقابل الليرة
          <input id="c-fx" type="number" inputmode="decimal" min="0" step="any">
          <small>القيمة الافتراضية: <span data-cfg="fxLabel">—</span>. يمكنكم إدخال سعر آخر.</small>
        </label>
      </div>
      <button class="btn btn-primary" type="submit">احسب</button>
    </form>

    <div id="calc-out" hidden aria-live="polite">
      <h2 id="costs">التكاليف التقديرية</h2>
      <table class="data calc-table"><thead><tr><th>البند</th><th>المبلغ</th></tr></thead><tbody id="o-costs"></tbody></table>
      <p class="calc-total" id="o-total"></p>

      <h2 id="conditions">الشروط الخاصة بغرضكم</h2>
      <div id="o-purpose"></div>
      <h3>القيود المفروضة على جميع المشترين الأجانب</h3>
      <ul id="o-restr"></ul>

      <h2 id="documents">قائمة المستندات</h2>
      <ul class="checklist" id="o-docs"></ul>

      <h2 id="timeline">خطوات المعاملة</h2>
      <ol class="calc-steps" id="o-steps"></ol>

      <p class="calc-disclaimer" data-cfg="disclaimer"></p>
    </div>

    <h2 id="how">كيف تعمل الحاسبة؟</h2>
    <p>تعتمد الحاسبة على النسب والمبالغ الرسمية المطبَّقة على نقل ملكية العقارات في تركيا. تُحسب رسوم الطابو على السعر الذي تدخلونه؛ أما في التطبيق العملي فتحسبها مديرية الطابو على السعر المصرَّح به، ولا يجوز أن يقل عن القيمة المعتمدة للضريبة العقارية. أما البنود التي يحدد قيمتها مقدّم خدمة خاص، مثل تقرير التقييم أو قسط التأمين ضد الزلازل، فتظهر بعبارة «متغيّر» دون أرقام مفترضة.</p>
    <p>تُحوَّل الأسعار بالدولار وفق سعر الصرف المذكور في النموذج. ولا يُحدَّث السعر تلقائيًا؛ فأدخلوا السعر الحالي للحصول على تقدير أدق.</p>
    <p>للاطلاع على شرح مفصّل للقواعد، راجعوا دليلنا <a class="inline" href="/ar/shiraa-aqar-fi-turkiya.html">شراء العقار في تركيا للأجانب</a>.</p>

    <h2 id="consultation">طلب استشارة</h2>
    <p>إذا رغبتم في الحصول على معلومات من محامٍ بشأن عملية الشراء، فاكتبوا لنا رسالة قصيرة. يمكنكم مراسلتنا باللغة العربية، ونتابع المراسلات بدعم من الترجمة.</p>
    <p><a class="btn btn-primary" href="mailto:info@avkorkmaz.com">راسلونا بالبريد الإلكتروني</a> &nbsp; <a class="inline" href="https://wa.me/905071945550" rel="noopener">أو عبر واتساب</a></p>

    <p class="disclaimer"><em data-cfg="disclaimer"></em></p>

    <div class="related">
      <h2>اقرأ أيضًا</h2>
      <ul>
        <li><a href="/ar/shiraa-aqar-fi-turkiya.html">شراء العقار في تركيا للأجانب: دليل قانوني</a></li>
        <li><a href="/ar/muhami-fi-turkiya.html">محامٍ في تركيا: خدمات قانونية باللغة العربية</a></li>
        <li><a href="/en/property-cost-calculator.html">English: Property Cost Calculator</a></li>
      </ul>
    </div>
  </div>
'''

RTL_CSS = '''
[dir="rtl"] .calc-table td:last-child{text-align:left;}
[dir="rtl"] .calc-disclaimer{border-left:0; border-right:3px solid var(--ink);}
[dir="rtl"] .calc .consent{flex-direction:row;}
@media (max-width:640px){ [dir="rtl"] .calc-table td:last-child{text-align:right;} }
'''

UI = dict(locale='ar-u-nu-latn', noFee='مجانًا', variable='حسب حجم العمل', varies='متغيّر', total1='التكاليف الثابتة التقديرية: ', total2=' (نحو ', total3=')، إضافة إلى البنود الموسومة بـ«متغيّر».', atLeast=': لا يقل عن ', yourPrice='. سعركم نحو ', meets='، وهو يستوفي هذا المبلغ.', below='، وهو أقل من هذا المبلغ.', minInvestment='الحد الأدنى للاستثمار', minValue='الحد الأدنى لقيمة العقار', noSale1='لا يجوز بيع العقار لمدة ', noSale2=' سنوات (قيد في السجل العقاري).', noExtra='لا توجد شروط إضافية غير القواعد العامة أدناه.', prov1='الولاية المختارة: ', prov2='. وتتحقق مديرية الطابو مما إذا كانت قطعة الأرض المحددة تقع في منطقة محظورة.')

PAGE = dict(
    group='calc', lang='ar',
    slug=SLUG,
    title='حاسبة تكاليف شراء العقار في تركيا للأجانب',
    desc='احسبوا رسوم الطابو والتكاليف الرسمية لشراء عقار في تركيا، وتعرّفوا على شروط الجنسية والإقامة وقائمة المستندات وخطوات المعاملة.',
    ldjson=[
        {"@context": "https://schema.org", "@type": "WebApplication", "name": "حاسبة تكاليف شراء العقار في تركيا",
         "url": "https://avkorkmaz.com/" + SLUG, "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": "ar",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "author": {"@type": "Person", "name": "Av. Berkay Korkmaz", "url": "https://avkorkmaz.com/av-berkay-korkmaz.html", "@id": "https://avkorkmaz.com/av-berkay-korkmaz.html#person"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "الرئيسية", "item": "https://avkorkmaz.com/ar/muhami-fi-turkiya.html"},
            {"@type": "ListItem", "position": 2, "name": "حاسبة تكاليف شراء العقار", "item": "https://avkorkmaz.com/" + SLUG}]}],
    article=ARTICLE, extra_css=EN.CSS + RTL_CSS, extra_js='window.CALC_UI=' + json.dumps(UI, ensure_ascii=False) + ';\n' + EN.JS)
