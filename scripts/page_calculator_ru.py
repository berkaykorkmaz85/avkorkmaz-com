import json, importlib.util, pathlib
_spec = importlib.util.spec_from_file_location('en', pathlib.Path(__file__).with_name('page_calculator.py'))
EN = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(EN)

SLUG = 'ru/kalkulyator-pokupki-nedvizhimosti.html'

ARTICLE = r'''  <div class="wrap article-head">
    <p class="eyebrow">Недвижимость · Русский</p>
    <h1>Покупка недвижимости в Турции иностранцем: калькулятор расходов и этапов</h1>
    <p class="lead">Рассчитайте официальные расходы на покупку недвижимости в Турции, узнайте условия для получения гражданства и ВНЖ, получите список документов и пошаговый план сделки.</p>
    <p class="meta">Адвокат Беркай Коркмаз — Коллегия адвокатов Денизли (рег. № 3530)<span class="dot"></span>Данные проверены: <span data-cfg="lastReviewed">—</span></p>
  </div>

  <div class="wrap prose">
    <form class="calc" id="calc" novalidate>
      <div class="calc-grid">
        <label>Гражданство
          <select id="c-nat" required><option value="">Выберите страну</option></select>
        </label>
        <label>Провинция
          <select id="c-prov" required><option value="">Выберите провинцию</option></select>
        </label>
        <label>Цена покупки
          <span class="calc-price">
            <input id="c-price" type="number" inputmode="decimal" min="0" step="any" placeholder="например, 250000" required>
            <select id="c-cur" aria-label="Валюта"><option>USD</option><option>TRY</option></select>
          </span>
        </label>
        <label>Цель
          <select id="c-purpose">
            <option value="purchase">Только покупка</option>
            <option value="investment">Инвестиции</option>
            <option value="residence">ВНЖ</option>
            <option value="citizenship">Гражданство Турции</option>
          </select>
        </label>
        <label class="calc-fx">Курс USD/TRY
          <input id="c-fx" type="number" inputmode="decimal" min="0" step="any">
          <small>По умолчанию: <span data-cfg="fxLabel">—</span>. Вы можете ввести свой курс.</small>
        </label>
      </div>
      <button class="btn btn-primary" type="submit">Рассчитать</button>
    </form>

    <div id="calc-out" hidden aria-live="polite">
      <h2 id="costs">Ориентировочные расходы</h2>
      <table class="data calc-table"><thead><tr><th>Статья</th><th>Сумма</th></tr></thead><tbody id="o-costs"></tbody></table>
      <p class="calc-total" id="o-total"></p>

      <h2 id="conditions">Условия для выбранной цели</h2>
      <div id="o-purpose"></div>
      <h3>Ограничения для всех иностранных покупателей</h3>
      <ul id="o-restr"></ul>

      <h2 id="documents">Список документов</h2>
      <ul class="checklist" id="o-docs"></ul>

      <h2 id="timeline">Этапы сделки</h2>
      <ol class="calc-steps" id="o-steps"></ol>

      <p class="calc-disclaimer" data-cfg="disclaimer"></p>
    </div>

    <h2 id="how">Как работает калькулятор?</h2>
    <p>Калькулятор использует официальные ставки и суммы, которые применяются при регистрации перехода права собственности на недвижимость в Турции. Пошлина рассчитывается от введённой вами цены; на практике управление земельного кадастра исчисляет её от заявленной цены, которая не может быть ниже стоимости объекта для целей налога на имущество. Расходы, размер которых определяет частный исполнитель, например отчёт об оценке или взнос по страхованию от землетрясений, указаны как «варьируется», без выдуманных цифр.</p>
    <p>Цены в долларах США пересчитываются по курсу, указанному в форме. Курс не обновляется автоматически; для более точного расчёта введите актуальный курс.</p>
    <p>Подробное объяснение правил — в нашем руководстве <a class="inline" href="/ru/pokupka-nedvizhimosti-v-turtsii.html">Покупка недвижимости в Турции иностранцем</a>.</p>

    <h2 id="consultation">Консультация</h2>
    <p>Если вы хотите получить информацию от адвоката о вашей покупке, напишите нам коротко. Вы можете писать нам по-русски; переписку мы ведём с помощью перевода.</p>
    <p><a class="btn btn-primary" href="mailto:info@avkorkmaz.com">Написать по e-mail</a> &nbsp; <a class="inline" href="https://wa.me/905071945550" rel="noopener">или в WhatsApp</a></p>

    <p class="disclaimer"><em data-cfg="disclaimer"></em></p>

    <div class="related">
      <h2>Читайте также</h2>
      <ul>
        <li><a href="/ru/pokupka-nedvizhimosti-v-turtsii.html">Покупка недвижимости в Турции иностранцем: юридическое руководство</a></li>
        <li><a href="/ru/advokat-v-turtsii.html">Адвокат в Турции, переписка на русском</a></li>
        <li><a href="/en/property-cost-calculator.html">English: Property Cost Calculator</a></li>
      </ul>
    </div>
  </div>
'''

UI = dict(locale='ru-RU', noFee='Бесплатно', variable='Зависит от объёма', varies='Варьируется', total1='Ориентировочные фиксированные расходы: ', total2=' (около ', total3='), плюс статьи с пометкой «варьируется».', atLeast=': не менее ', yourPrice='. Ваша цена — около ', meets=', что соответствует этой сумме.', below=', что ниже этой суммы.', minInvestment='Минимальная сумма инвестиций', minValue='Минимальная стоимость объекта', noSale1='Объект нельзя продавать ', noSale2=' года (отметка в реестре).', noExtra='Дополнительных условий, кроме общих правил ниже, нет.', prov1='Выбранная провинция: ', prov2='. Находится ли конкретный участок в ограниченной зоне, управление земельного кадастра проверяет для этого участка.')

PAGE = dict(
    group='calc', lang='ru',
    slug=SLUG,
    title='Калькулятор расходов на покупку недвижимости в Турции',
    desc='Рассчитайте пошлину и официальные расходы на покупку недвижимости в Турции, условия гражданства и ВНЖ, список документов и этапы сделки.',
    ldjson=[
        {"@context": "https://schema.org", "@type": "WebApplication", "name": "Калькулятор расходов на покупку недвижимости в Турции",
         "url": "https://avkorkmaz.com/" + SLUG, "applicationCategory": "FinanceApplication", "operatingSystem": "Any", "inLanguage": "ru",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "author": {"@type": "Person", "name": "Av. Berkay Korkmaz", "url": "https://avkorkmaz.com/av-berkay-korkmaz.html", "@id": "https://avkorkmaz.com/av-berkay-korkmaz.html#person"}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Главная", "item": "https://avkorkmaz.com/ru/advokat-v-turtsii.html"},
            {"@type": "ListItem", "position": 2, "name": "Калькулятор расходов", "item": "https://avkorkmaz.com/" + SLUG}]}],
    article=ARTICLE, extra_css=EN.CSS, extra_js='window.CALC_UI=' + json.dumps(UI, ensure_ascii=False) + ';\n' + EN.JS)
