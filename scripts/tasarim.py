"""Sitenin ortak iskeleti: üst bölüm, iletişim alanı, alt bölüm, çerez bandı ve makale düzeni.

sayfa() bir makale gövdesini alıp tam sayfa üretir; build_property_pages.py bunu kullanır.
"""
import re, html
from urllib.parse import quote

def no(dil): return '0507 194 55 50' if dil == 'tr' else '+90 507 194 55 50'
def tel(dil, sinif='tel'): return f'<a class="{sinif}" href="tel:+905071945550" dir="ltr">{no(dil)}</a>'
FOTO = {'tapinak': 'laodikeia-tapinak', 'cadde': 'laodikeia-cadde', 'pamukkale': 'pamukkale'}
OLCU = {'tapinak': (1920, 1285), 'cadde': (1920, 1200), 'pamukkale': (1920, 577)}
VARLIK = '''<meta name="theme-color" content="#232A45">
%s<link rel="stylesheet" href="/korkmaz.css">
'''
ONYUK = '''<link rel="preload" href="/fonts/Brygada1918-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/AlbertSans-latin.woff2" as="font" type="font/woff2" crossorigin>
'''
# (dil kodu, dilin adı, o dildeki karşılama sayfası)
DIL = [('tr', 'Türkçe', '/'), ('en', 'English', '/english-speaking-lawyer-denizli.html'), ('de', 'Deutsch', '/anwalt-denizli-tuerkei.html'),
       ('fr', 'Français', '/fr/avocat-denizli-turquie.html'), ('ru', 'Русский', '/ru/advokat-v-turtsii.html'), ('ar', 'العربية', '/ar/muhami-fi-turkiya.html')]
KARSILAMA = {k: u for k, _, u in DIL}

L = {
'tr': dict(atla='İçeriğe geç', menu='Menü', kapat='Kapat', ana='Ana menü', konular='Çalışma alanları', dil='Dil', diller='Diller', buro='Büro', konum='Konum', icindekiler='İçindekiler', iletisim='İletişim',
  hizmet=[('/denizli-icra-avukati.html', 'İcra ve iflas'), ('/denizli-bosanma-aile-avukati.html', 'Aile'), ('/denizli-is-avukati.html', 'İş'), ('/denizli-ceza-avukati.html', 'Ceza'), ('/denizli-miras-avukati.html', 'Miras'), ('/denizli-sirket-ticaret-avukati.html', 'Şirket ve ticaret'), ('/calisma-alanlari.html', 'Bütün alanlar')],
  link=[('/av-berkay-korkmaz.html', 'Avukat'), ('/makaleler.html', 'Hukuk rehberi'), ('/hesaplama-araclari.html', 'Hesaplama')],
  alt=[('/hakkimizda.html', 'Hakkımızda'), ('/av-berkay-korkmaz.html', 'Av. Berkay Korkmaz'), ('/makaleler.html', 'Hukuk rehberi'), ('/hukuk-bulteni.html', 'Hukuk bülteni'), ('/hesaplama-araclari.html', 'Hesaplama araçları'), ('/iletisim.html', 'İletişim')],
  yasal=[('/kvkk-aydinlatma-metni.html', 'KVKK'), ('/gizlilik-politikasi.html', 'Gizlilik'), ('/cerez-politikasi.html', 'Çerezler')],
  kim='Av. Berkay Korkmaz<br>Denizli Barosu, sicil 3530', foto='Fotoğraflar (düzenlenerek kullanıldı)', ara='Telefonla arayın', wa='WhatsApp’tan yazın', anlat='Durumunuzu anlatın',
  adres='Saraylar Mahallesi 496 Sokak No:13 D:15<br>Sağlıkhan İşhanı, 20020 Merkezefendi/Denizli', harita='Haritada açın', saat='Pazartesi–Cumartesi, 09:00–18:00',
  uyari='<b>Dolandırıcılık uyarısı:</b> Büromuz telefonla veya mesajla ödeme istemez, IBAN göndermez. Adımızı kullanan böyle bir arama alırsanız ödeme yapmayın ve durumu Cumhuriyet Başsavcılığına bildirin.',
  ad='Ad soyad', tel='Telefon veya e-posta', mesaj='Kısaca konunuz', gonder='Talebi gönder', bos='Bu alanı boş bırakın', kvkk='Bilgilerinizi yalnızca talebinizi yanıtlamak için kullanırız. Bu formda belge veya hassas bilgi paylaşmayın.', kvkkl=('/kvkk-aydinlatma-metni.html', 'KVKK Aydınlatma Metni'),
  bekle='Gönderiliyor', oldu='Talebiniz bize ulaştı. En kısa sürede size döneceğiz.', hata='Talebiniz gönderilemedi, yazdıklarınız duruyor. Lütfen 0507 194 55 50 numarasını arayın veya WhatsApp’tan yazın.',
  selam='Merhaba, {} hakkında bilgi almak istiyorum.', okudum='Merhaba, sitenizdeki “{}” yazısını okudum. Bu konuda bilgi almak istiyorum.',
  cerez='Bu sitede, ziyaret istatistiklerini anlamak için yalnızca <strong>onayınızla</strong> Google Analytics çerezleri kullanmak istiyoruz. Tercihiniz cihazınızda saklanır, dilediğinizde değiştirebilirsiniz. <a href="/cerez-politikasi.html">Çerez Politikası</a>', ret='Reddet', kabul='Kabul et', cad='Çerez tercihi'),
'en': dict(atla='Skip to content', menu='Menu', kapat='Close', ana='Main menu', konular='Legal guides', dil='Language', diller='Languages', buro='Office', konum='Breadcrumb', icindekiler='Contents', iletisim='Contact',
  hizmet=[('/en/buying-property-in-turkey.html', 'Buying property'), ('/en/check-title-deed-before-buying-property-in-turkey.html', 'Title deed check'), ('/en/selling-inherited-property-in-turkey-from-abroad.html', 'Inherited property'), ('/en/divorce-in-turkey-for-foreigners.html', 'Divorce in Turkey'), ('/en/foreign-divorce-recognition-turkey.html', 'Recognising a foreign divorce'), ('/en/using-a-turkish-divorce-abroad.html', 'Using a Turkish divorce abroad'), ('/en/turkish-company-not-paying-debt-collection.html', 'Debt collection')],
  link=[('/english-speaking-lawyer-denizli.html', 'Our office'), ('/en/legal-calculators.html', 'Calculators')],
  alt=[('/english-speaking-lawyer-denizli.html', 'Lawyer in Denizli'), ('/en/legal-calculators.html', 'Legal calculators')], yasal=[('/en/privacy-notice.html', 'Privacy notice'), ('/cerez-politikasi.html', 'Cookies (Turkish)')],
  kim='Att. Berkay Korkmaz<br>Denizli Bar Association, Reg. No. 3530', foto='Photos (edited)', ara='Call us', wa='Write on WhatsApp', anlat='Tell us about your case',
  adres='Saraylar Mahallesi 496 Sokak No:13 D:15<br>Sağlıkhan İşhanı, 20020 Merkezefendi/Denizli, Türkiye', harita='Open in Google Maps', saat='Monday to Saturday, 09:00–18:00 (GMT+3)', uyari='',
  ad='Full name', tel='E-mail or phone', mesaj='Your matter in brief', gonder='Send request', bos='Leave this field empty', kvkk='We use your details only to answer your request. Please do not send documents or sensitive information in this form.', kvkkl=('/en/privacy-notice.html', 'Privacy notice'),
  bekle='Sending', oldu='We have received your request and will reply as soon as we can.', hata='Your request could not be sent; your text is still here. Please write to info@avkorkmaz.com or contact us on WhatsApp.',
  selam='Hello, I would like information about {}.', okudum='Hello, I read “{}” on your website. I would like information about my case.',
  cerez='With <strong>your consent only</strong>, we would like to use Google Analytics cookies to understand how this site is visited. Your choice is stored on your device and you can change it at any time. <a href="/cerez-politikasi.html" hreflang="tr">Cookie policy (Turkish)</a>', ret='Reject', kabul='Accept', cad='Cookie choice'),
'de': dict(atla='Zum Inhalt', menu='Menü', kapat='Schließen', ana='Hauptmenü', konular='Themen', dil='Sprache', diller='Sprachen', buro='Kanzlei', konum='Pfad', icindekiler='Inhalt', iletisim='Kontakt',
  hizmet=[('/de/immobilienkauf-tuerkei-auslaender.html', 'Immobilienkauf'), ('/de/grundbuch-pruefen-vor-immobilienkauf-tuerkei.html', 'Grundbuch prüfen'), ('/de/geerbte-immobilie-tuerkei-verkaufen-aus-dem-ausland.html', 'Geerbte Immobilie'), ('/de/scheidung-in-der-tuerkei-von-deutschland-aus.html', 'Scheidung in der Türkei'), ('/de/deutsche-scheidung-in-der-tuerkei-anerkennen-lassen.html', 'Anerkennung der Scheidung'), ('/de/tuerkische-firma-zahlt-nicht-forderungseinzug.html', 'Forderungseinzug')],
  link=[('/anwalt-denizli-tuerkei.html', 'Kanzlei'), ('/de/kostenrechner-immobilienkauf-tuerkei.html', 'Kostenrechner')],
  alt=[('/anwalt-denizli-tuerkei.html', 'Anwalt in Denizli'), ('/de/kostenrechner-immobilienkauf-tuerkei.html', 'Kostenrechner')], yasal=[('/en/privacy-notice.html', 'Datenschutz (Englisch)'), ('/cerez-politikasi.html', 'Cookies (Türkisch)')],
  kim='Rechtsanwalt Berkay Korkmaz<br>Anwaltskammer Denizli, Reg.-Nr. 3530', foto='Fotos (bearbeitet)', ara='Anrufen', wa='Per WhatsApp schreiben', anlat='Schildern Sie Ihren Fall',
  adres='Saraylar Mahallesi 496 Sokak No:13 D:15<br>Sağlıkhan İşhanı, 20020 Merkezefendi/Denizli, Türkei', harita='In Google Maps öffnen', saat='Montag bis Samstag, 09:00–18:00 Uhr (GMT+3)', uyari='',
  ad='Vor- und Nachname', tel='E-Mail oder Telefon', mesaj='Ihr Anliegen in Kürze', gonder='Anfrage senden', bos='Dieses Feld bitte leer lassen', kvkk='Wir verwenden Ihre Angaben nur, um Ihre Anfrage zu beantworten. Bitte senden Sie über dieses Formular keine Unterlagen oder sensiblen Daten.', kvkkl=('/en/privacy-notice.html', 'Datenschutzhinweis (Englisch)'),
  bekle='Wird gesendet', oldu='Ihre Anfrage ist bei uns eingegangen. Wir melden uns so bald wie möglich.', hata='Ihre Anfrage konnte nicht gesendet werden; Ihr Text ist noch da. Bitte schreiben Sie an info@avkorkmaz.com oder per WhatsApp.',
  selam='Guten Tag, ich hätte gern Informationen zum Thema {}.', okudum='Guten Tag, ich habe auf Ihrer Website „{}“ gelesen und hätte gern Informationen zu meinem Fall.',
  cerez='Nur <strong>mit Ihrer Einwilligung</strong> möchten wir Google-Analytics-Cookies verwenden, um die Nutzung dieser Website zu verstehen. Ihre Wahl wird auf Ihrem Gerät gespeichert und kann jederzeit geändert werden. <a href="/cerez-politikasi.html" hreflang="tr">Cookie-Richtlinie (Türkisch)</a>', ret='Ablehnen', kabul='Akzeptieren', cad='Cookie-Auswahl'),
'fr': dict(atla='Aller au contenu', menu='Menu', kapat='Fermer', ana='Menu principal', konular='Guides', dil='Langue', diller='Langues', buro='Cabinet', konum='Fil d’Ariane', icindekiler='Sommaire', iletisim='Contact',
  hizmet=[('/fr/litige-societe-turque-impaye-non-livraison.html', 'Litige avec une société turque'), ('/en/buying-property-in-turkey.html', 'Achat immobilier (en anglais)'), ('/en/divorce-in-turkey-for-foreigners.html', 'Divorce (en anglais)')],
  link=[('/fr/avocat-denizli-turquie.html', 'Le cabinet')], alt=[('/fr/avocat-denizli-turquie.html', 'Avocat à Denizli')], yasal=[('/en/privacy-notice.html', 'Confidentialité (en anglais)'), ('/cerez-politikasi.html', 'Cookies (en turc)')],
  kim='Av. Berkay Korkmaz<br>Barreau de Denizli, n° 3530', foto='Photos (retouchées)', ara='Appeler', wa='Écrire sur WhatsApp', anlat='Exposez-nous votre situation',
  adres='Saraylar Mahallesi 496 Sokak No:13 D:15<br>Sağlıkhan İşhanı, 20020 Merkezefendi/Denizli, Turquie', harita='Ouvrir dans Google Maps', saat='Du lundi au samedi, 9 h–18 h (GMT+3)', uyari='',
  ad='Nom et prénom', tel='E-mail ou téléphone', mesaj='Votre demande en quelques mots', gonder='Envoyer la demande', bos='Laissez ce champ vide', kvkk='Nous utilisons vos données uniquement pour répondre à votre demande. N’envoyez ni documents ni informations sensibles par ce formulaire.', kvkkl=('/en/privacy-notice.html', 'Notice de confidentialité (en anglais)'),
  bekle='Envoi en cours', oldu='Nous avons bien reçu votre demande et vous répondrons dès que possible.', hata='Votre demande n’a pas pu être envoyée ; votre texte est conservé. Écrivez-nous à info@avkorkmaz.com ou sur WhatsApp.',
  selam='Bonjour, je souhaite des informations concernant {}.', okudum='Bonjour, j’ai lu « {} » sur votre site. Je souhaite des informations sur mon dossier.',
  cerez='Uniquement <strong>avec votre accord</strong>, nous souhaitons utiliser les cookies Google Analytics pour comprendre la fréquentation du site. Votre choix est conservé sur votre appareil et peut être modifié à tout moment. <a href="/cerez-politikasi.html" hreflang="tr">Politique de cookies (en turc)</a>', ret='Refuser', kabul='Accepter', cad='Choix des cookies'),
'ru': dict(atla='Перейти к содержанию', menu='Меню', kapat='Закрыть', ana='Главное меню', konular='Темы', dil='Язык', diller='Языки', buro='Бюро', konum='Навигация', icindekiler='Содержание', iletisim='Контакты',
  hizmet=[('/ru/pokupka-nedvizhimosti-v-turtsii.html', 'Покупка недвижимости'), ('/ru/proverka-tapu-pered-pokupkoy.html', 'Проверка тапу'), ('/ru/razvod-v-turtsii.html', 'Развод в Турции')],
  link=[('/ru/advokat-v-turtsii.html', 'Адвокат'), ('/ru/kalkulyator-pokupki-nedvizhimosti.html', 'Калькулятор')],
  alt=[('/ru/advokat-v-turtsii.html', 'Адвокат в Денизли'), ('/ru/kalkulyator-pokupki-nedvizhimosti.html', 'Калькулятор расходов')], yasal=[('/en/privacy-notice.html', 'Конфиденциальность (на английском)'), ('/cerez-politikasi.html', 'Cookie (на турецком)')],
  kim='Адвокат Беркай Коркмаз<br>Коллегия адвокатов Денизли, рег. № 3530', foto='Фотографии (обработаны)', ara='Позвонить', wa='Написать в WhatsApp', anlat='Опишите вашу ситуацию',
  adres='Saraylar Mahallesi 496 Sokak No:13 D:15<br>Sağlıkhan İşhanı, 20020 Merkezefendi/Denizli, Турция', harita='Открыть на карте', saat='Понедельник–суббота, 09:00–18:00 (GMT+3)', uyari='',
  ad='Имя и фамилия', tel='E-mail или телефон', mesaj='Коротко о вашем вопросе', gonder='Отправить запрос', bos='Не заполняйте это поле', kvkk='Мы используем ваши данные только для ответа на запрос. Не отправляйте через эту форму документы и конфиденциальную информацию.', kvkkl=('/en/privacy-notice.html', 'Уведомление о конфиденциальности (на английском)'),
  bekle='Отправка', oldu='Мы получили ваш запрос и ответим как можно скорее.', hata='Не удалось отправить запрос, ваш текст сохранён. Напишите на info@avkorkmaz.com или в WhatsApp.',
  selam='Здравствуйте, мне нужна информация по теме: {}.', okudum='Здравствуйте, я читаю на вашем сайте «{}» и хочу получить информацию по моему делу.',
  cerez='Только <strong>с вашего согласия</strong> мы используем cookie Google Analytics, чтобы понимать посещаемость сайта. Ваш выбор хранится на вашем устройстве, его можно изменить в любое время. <a href="/cerez-politikasi.html" hreflang="tr">Политика cookie (на турецком)</a>', ret='Отклонить', kabul='Принять', cad='Выбор cookie'),
'ar': dict(atla='انتقل إلى المحتوى', menu='القائمة', kapat='إغلاق', ana='القائمة الرئيسية', konular='المواضيع', dil='اللغة', diller='اللغات', buro='المكتب', konum='المسار', icindekiler='المحتويات', iletisim='اتصل بنا',
  hizmet=[('/ar/shiraa-aqar-fi-turkiya.html', 'شراء عقار'), ('/ar/fahs-sanad-al-tabu-qabl-al-shiraa.html', 'فحص سند الطابو')],
  link=[('/ar/muhami-fi-turkiya.html', 'المحامي'), ('/ar/hasibat-takalif-shiraa-aqar.html', 'حاسبة التكاليف')],
  alt=[('/ar/muhami-fi-turkiya.html', 'محامٍ في دنيزلي'), ('/ar/hasibat-takalif-shiraa-aqar.html', 'حاسبة التكاليف')], yasal=[('/en/privacy-notice.html', 'الخصوصية (بالإنجليزية)'), ('/cerez-politikasi.html', 'ملفات تعريف الارتباط (بالتركية)')],
  kim='المحامي بيركاي كوركماز<br>نقابة محامي دنيزلي، رقم القيد 3530', foto='الصور (معدّلة)', ara='اتصل هاتفيًا', wa='راسلنا عبر واتساب', anlat='اشرح لنا قضيتك',
  adres='<bdi>Saraylar Mahallesi 496 Sokak No:13 D:15</bdi><br><bdi>Sağlıkhan İşhanı, 20020 Merkezefendi/Denizli</bdi>', harita='افتح على الخريطة', saat='من الاثنين إلى السبت، 09:00–18:00 بتوقيت تركيا', uyari='',
  ad='الاسم الكامل', tel='البريد الإلكتروني أو الهاتف', mesaj='موضوعك باختصار', gonder='إرسال الطلب', bos='اترك هذا الحقل فارغًا', kvkk='نستخدم بياناتك للرد على طلبك فقط. يُرجى عدم إرسال وثائق أو معلومات حساسة عبر هذا النموذج.', kvkkl=('/en/privacy-notice.html', 'إشعار الخصوصية (بالإنجليزية)'),
  bekle='جارٍ الإرسال', oldu='وصلنا طلبك وسنرد عليك في أقرب وقت ممكن.', hata='تعذّر إرسال الطلب، وما كتبته ما زال موجودًا. يُرجى مراسلتنا على info@avkorkmaz.com أو عبر واتساب.',
  selam='مرحبًا، أرغب في الحصول على معلومات حول {}.', okudum='مرحبًا، قرأت «{}» على موقعكم وأرغب في الحصول على معلومات حول قضيتي.',
  cerez='<strong>بموافقتك فقط</strong> نودّ استخدام ملفات تعريف الارتباط الخاصة بـ Google Analytics لفهم زيارات الموقع. يُحفظ اختيارك على جهازك ويمكنك تغييره في أي وقت. <a href="/cerez-politikasi.html" hreflang="tr">سياسة ملفات تعريف الارتباط (بالتركية)</a>', ret='رفض', kabul='قبول', cad='اختيار ملفات تعريف الارتباط'),
}

def duz(s): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s))).strip()
def A(u, t, ek=''): return f'<a href="{u}"{ek}>{t}</a>'
def wa(metin): return 'https://wa.me/905071945550?text=' + quote(metin)
def liste(o, ek=''): return '<ul class="liste">' + ''.join(f'<li>{A(u, t, ek)}</li>' for u, t in o) + '</ul>'
MARKA = '<img src="/gorseller/tasarim/bk-logo-beyaz.png" alt="" width="172" height="160">Korkmaz Hukuk Bürosu'

# Yazı olmayan sayfalar: dil menüsü bunlardan karşılama sayfasının başına gider.
BURO = {'index.html', 'hakkimizda.html', 'av-berkay-korkmaz.html', 'iletisim.html', '404.html', 'en/privacy-notice.html', 'en/thank-you.html'}
BASKA = {'tr': 'Bu sayfa şu dillerde de var:', 'en': 'Also available in:', 'de': 'Auch verfügbar in:', 'fr': 'Aussi disponible :', 'ru': 'Также на других языках:', 'ar': 'متاح أيضًا باللغات:'}
def baska(bas, dil, ad):
    """Yazının öteki dillerdeki karşılıklarına giden satır; karşılığı yoksa boş."""
    h = dict(re.findall(r'<link rel="alternate" hreflang="(\w\w)" href="https://avkorkmaz\.com([^"]*)"', bas))
    o = [A(h[k], t, f' lang="{k}" hreflang="{k}"') for k, t, _ in DIL if k != dil and k in h]
    return f'<p class="baska"><span>{BASKA[dil]}</span> {" ".join(o)}</p>' if o and '/' + ad not in KARSILAMA.values() else ''

def esler(bas, dil, ad):
    """Dil menüsü: aynı yazı o dilde varsa ona, yoksa o dilde yayınlanmış yazıların listesine gider."""
    h = dict(re.findall(r'hreflang="(\w\w)" href="https://avkorkmaz\.com([^"]*)"', bas))
    h[dil] = '/' if ad == 'index.html' else '/' + ad
    liste_ = lambda k, u: u if ad in BURO else '/makaleler.html' if k == 'tr' else u + '#yazilar'
    return [(h.get(k) or liste_(k, u), t, f' lang="{k}" hreflang="{k}"' + (' aria-current="page"' if k == dil else '')) for k, t, u in DIL]

def ust(dil, diller, ilet_href='#iletisim'):
    d = L[dil]
    return f'''<a class="skip-link" href="#icerik">{d['atla']}</a>
<header class="ust"><a class="marka" href="{'/' if dil == 'tr' else KARSILAMA[dil]}">{MARKA}</a>
<button class="menu-dug" type="button" aria-expanded="false" aria-controls="menu" data-kapat="{d['kapat']}">{d['menu']}</button>
<nav class="menu" id="menu" aria-label="{d['ana']}"><details><summary>{d['konular']}</summary><div>{''.join(A(*h) for h in d['hizmet'])}</div></details>{''.join(A(*h) for h in d['link'])}{A(ilet_href, d['iletisim'])}<details class="dil"><summary aria-label="{d['dil']}: {dict((k, t) for k, t, _ in DIL)[dil]}">{dil.upper()}</summary><div>{''.join(A(*x) for x in diller)}</div></details></nav>
{tel(dil)}</header>'''

def ilet(dil, konu, mesaj, baslik=None, form=True):
    d = L[dil]
    f = f'''<form class="talep" name="iletisim" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-bekle="{d['bekle']}" data-oldu="{d['oldu']}" data-hata="{d['hata']}"><input type="hidden" name="form-name" value="iletisim"><input type="hidden" name="subject" value="Yeni İletişim Talebi"><input type="hidden" name="ilgili_alan" value="{html.escape(konu)}"><p class="gizle"><label>{d['bos']} <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<label>{d['ad']}<input name="ad" autocomplete="name" required></label><label>{d['tel']}<input name="telefon" required></label><label>{d['mesaj']}<textarea name="mesaj" rows="5"></textarea></label>
<small>{d['kvkk']} {A(*d['kvkkl'])}</small><div><button class="dug" type="submit">{d['gonder']}</button></div><p role="status"></p></form>''' if form else ''
    return f'''<section class="ilet" id="iletisim"><div><h2>{baslik or d['anlat']}</h2>{tel(dil, 'no')}<a class="dug" href="{wa(mesaj)}" rel="noopener">{d['wa']}</a>
<p class="adres">{d['adres']}<br><a href="https://maps.google.com/?cid=2048531758667420710" rel="noopener">{d['harita']}</a></p><p>{d['saat']}<br><a href="mailto:info@avkorkmaz.com">info@avkorkmaz.com</a></p>{f'<p class="uyari">{d["uyari"]}</p>' if d['uyari'] else ''}</div>
{f}</section>'''

KAYNAK = [('Haluk Comertel', 'https://commons.wikimedia.org/wiki/File:Laodikeia_-_Denizli_-_panoramio_(3).jpg', 'CC BY 3.0', 'https://creativecommons.org/licenses/by/3.0/'),
          ('A. Savin', 'https://commons.wikimedia.org/wiki/File:TR_Pamukkale_Laodicea_asv2020-02_img11.jpg', 'FAL', 'https://artlibre.org/licence/lal/en/'),
          ('Vadim Istratov', 'https://commons.wikimedia.org/wiki/File:Pamukkale_sunset1.jpg', 'CC BY 2.0', 'https://creativecommons.org/licenses/by/2.0/')]

def alt(dil, mesaj, diller):
    d = L[dil]
    foto = ', '.join(f'<a href="{u}" rel="nofollow noopener">{a}</a> (<a href="{lu}" rel="license nofollow noopener">{l}</a>)' for a, u, l, lu in KAYNAK)
    hizmet = liste(d['hizmet'])
    if dil == 'tr':
        hizmet = hizmet.replace('</ul>', ''.join(f'<li>{A(u, t)}</li>' for u, t in [('/sozlesme-hazirlama-inceleme.html', 'Sözleşme hazırlama'), ('/online-hukuki-danismanlik.html', 'Online danışmanlık'), ('/yurt-disindaki-vatandaslar-icin-hukuki-hizmet.html', 'Yurt dışından işlemler'), ('/denizli-tevkil-avukati.html', 'Meslektaşlara tevkil'), ('/denizli-ilcelerinde-avukat.html', 'Denizli ilçeleri')]) + '</ul>')
    return f'''<footer class="son"><div class="alt"><div><a class="marka" href="{'/' if dil == 'tr' else KARSILAMA[dil]}">{MARKA}</a><p>{d['kim']}</p></div>
<div><h2>{d['konular']}</h2>{hizmet}</div>
<div><h2>{d['buro']}</h2>{liste(d['alt'])[:-5]}<li><a href="https://instagram.com/korkmazhukukdenizli" rel="noopener">Instagram</a></li></ul></div>
<div><h2>{d['diller']}</h2><ul class="liste">{''.join('<li>' + A(*x) + '</li>' for x in diller)}</ul></div></div>
<div class="kunye"><span class="yasal"><span>© 2026 Korkmaz Hukuk Bürosu</span>{''.join(A(*x) for x in d['yasal'])}</span><span>{d['foto']}: {foto}</span></div></footer>
<div class="cubuk"><a href="tel:+905071945550">{d['ara']}</a><a href="{wa(mesaj)}" rel="noopener">WhatsApp</a></div>
<div id="cookieBanner" hidden role="dialog" aria-label="{d['cad']}"><p>{d['cerez']}</p><div class="cookie-actions"><button id="cookieReject" type="button">{d['ret']}</button><button id="cookieAccept" type="button">{d['kabul']}</button></div></div>
<script src="/korkmaz.js" defer></script>'''

def resim(foto, alt_='', boyut='(min-width:821px) 62vw, 100vw', sinif='foto', onde=True):
    a = '/gorseller/tasarim/' + FOTO[foto]; w, h = OLCU[foto]
    return f'''<picture><source media="(max-width:820px)" srcset="{a}-1000.webp"><img class="{sinif}" src="{a}-1920.webp" srcset="{a}-1000.webp 1000w, {a}-1920.webp 1920w" sizes="{boyut}" alt="{alt_}" width="{w}" height="{h}" {'fetchpriority="high"' if onde else 'loading="lazy"'}></picture>'''

def yolu(dil, parcalar):
    if not parcalar: return ''
    return f'<nav class="yol" aria-label="{L[dil]["konum"]}">' + '<span aria-hidden="true">/</span>'.join(A(*p) for p in parcalar) + '</nav>'

def bas_temizle(bas):
    """<head> içinden eski stil ve betikleri çıkarır; başlık, açıklama, canonical, hreflang ve JSON-LD aynen kalır."""
    bas = re.sub(r'<style\b.*?</style>|<link[^>]*rel="(?:stylesheet|preload|preconnect)"[^>]*>|<script(?![^>]*ld\+json)[^>]*>.*?</script>|<!--.*?-->|<meta name="theme-color"[^>]*>', '', bas, flags=re.S)
    bas = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")https://avkorkmaz\.com/favicon-512\.png"', r'\1https://avkorkmaz.com/gorseller/tasarim/paylasim.jpg"', bas)
    if 'paylasim.jpg' in bas: bas = bas.replace('name="twitter:card" content="summary"', 'name="twitter:card" content="summary_large_image"')
    return re.sub(r'\n[ \t]*(?:\n[ \t]*)+', '\n', bas).strip() + '\n'

FAQ = r'(?:Sık [Ss]orulan|Sıkça|Frequently|FAQ|Häufige Fragen|Häufig gestellte|Questions|Част|الأسئلة|أسئلة)'
def sss(metin):
    """Soru-cevap bölümünü açılır kutulara çevirir (h3+p veya <p><strong>Soru?</strong> cevap</p>)."""
    m = re.search(r'(<h2[^>]*>\s*' + FAQ + r'[^<]*</h2>)(.*?)(?=<h2\b|<aside|<div class="|<footer|<p class="disclaimer|</section>|</div>|$)', metin, flags=re.S)
    if not m: return metin
    b = m.group(2)
    if len(re.findall(r'<h3', b)) > 1:
        p = re.split(r'<h3([^>]*)>(.*?)</h3>', b, flags=re.S)
        once, ciftler = p[0], [(p[i], p[i + 1], p[i + 2].strip()) for i in range(1, len(p), 3)]
    else:
        q = r'<p[^>]*>\s*<strong>([^<]*(?:<(?!/strong)[^<]*)*)</strong>(.*?)</p>'
        ilk = re.search(q, b, flags=re.S)
        if not ilk: return metin
        once = b[:ilk.start()]
        p = re.split(q, b[ilk.start():], flags=re.S)
        ciftler = [('', p[i].strip(), f'<p>{p[i + 1].strip()}</p>' + p[i + 2].strip()) for i in range(1, len(p), 3)]
    k = once + '<div class="sss">' + ''.join(f'<details{o}><summary>{s}</summary><div>{c}</div></details>\n' for o, s, c in ciftler) + '</div>\n'
    return metin[:m.start()] + m.group(1) + k + metin[m.end():]

def govde(metin, dil, ilet_var=True):
    """Eski işaretlemeyi yeni bileşenlere çevirir; metin değişmez."""
    metin = re.sub(r'<nav class="toc"[^>]*>\s*<p[^>]*>.*?</p>(.*?)</nav>', lambda m: f'<details class="icin"><summary>{L[dil]["icindekiler"]}</summary>{m.group(1)}</details>', metin, flags=re.S)
    metin = re.sub(r'<p style="font-style:italic">', '<p class="not">', metin)
    betik = []
    metin = re.sub(r'<script\b.*?</script>', lambda m: betik.append(m.group(0)) or f'\0{len(betik) - 1}\0', metin, flags=re.S)
    metin = re.sub(r'(<[a-z][^>]*?) style="([^"]*)"', lambda m: m.group(1) + (f' style="{m.group(2)}"' if re.fullmatch(r'width:\d+%', m.group(2)) else ''), metin)
    metin = re.sub(r'(<table\b.*?</table>)', r'<div class="tablo">\1</div>', metin, flags=re.S)
    metin = re.sub(r'class="btn(?: btn-[a-z]+)?"', 'class="dug"', metin)
    metin = sss(metin)
    metin = re.sub(r'\0(\d+)\0', lambda m: betik[int(m.group(1))], metin)
    return baglar(metin, ilet_var)

def baglar(s, ilet_var=True):
    s = re.sub(r'href="(?:/|/?index\.html)#iletisim"', 'href="#iletisim"' if ilet_var else 'href="/iletisim.html"', s)
    s = re.sub(r'href="/?index\.html(#[^"]*)?"', lambda m: f'href="/{m.group(1) or ""}"', s)
    return re.sub(r'\s*(?:→|&rarr;)(?=\s*</a>)', '', s)

def meta_satiri(h):
    """'Güncelleme: ... · Av. ...' satırını yazar önce, tarih sonra gelecek biçimde kurar."""
    m = re.search(r'<p class="meta">(.*?)</p>', h, flags=re.S)
    if not m: return h
    p = [re.sub(r'\s+(?:—|·)\s+', ', ', x.strip()) for x in re.split(r'<span class="dot"></span>', m.group(1)) if x.strip()]
    tarih = lambda x: bool(re.search(r'20\d\d|data-cfg', x))
    p.sort(key=tarih)
    return h[:m.start()] + '<p class="meta">' + ''.join(f'<span>{x}</span>' for x in p) + '</p>' + h[m.end():]

def ray_uret(metin, dil):
    m = re.search(r'<details class="icin">.*?(<ol>.*?</ol>)', metin, flags=re.S)
    return f'<nav class="toc-rail" aria-label="{L[dil]["icindekiler"]}"><h2 class="rail-h">{L[dil]["icindekiler"]}</h2>{m.group(1)}</nav>' if m else ''

def belge(ad, dil, bas, icerik, mesaj, ilet_href='#iletisim', betik=''):
    """Tam HTML belgesi. bas: bas_temizle çıktısı, <head> etiketi hariç."""
    dd = esler(bas, dil, ad)
    varlik = VARLIK % ('' if dil == 'ar' else ONYUK)
    return f'''<!DOCTYPE html>
<html lang="{dil}"{' dir="rtl"' if dil == 'ar' else ''}>
<head>
{bas}{varlik}</head>
<body>
{ust(dil, dd, ilet_href)}
<main id="icerik">
{icerik}
</main>
{alt(dil, mesaj, dd)}
{betik}</body>
</html>
'''

def sayfa(ad, dil, bas, makale, yol=(), foto='tapinak', konu=None, mesaj=None, ray='', yan='', betik='', form=True, ilet_var=True, ilet_once=False, bant_ek='', ilet_baslik=None):
    """Makale sayfası. makale: '<div class="wrap article-head">…</div><div class="wrap prose">…' işaretlemesi."""
    h = re.match(r'\s*<div class="wrap article-head">(.*?)</div>', makale, flags=re.S)
    kafa, metin = h.group(1), makale[h.end():]
    kafa = re.sub(r'<p class="eyebrow">.*?</p>|<nav class="breadcrumb".*?</nav>|<figure.*?</figure>', '', kafa, flags=re.S)
    kafa = re.sub(r'\n\s*\n', '\n', meta_satiri(kafa)).strip()
    baslik = duz(re.search(r'<h1[^>]*>(.*?)</h1>', kafa, flags=re.S).group(1))
    metin = govde(metin, dil, ilet_var)
    d = L[dil]
    mesaj = mesaj or d['okudum'].format(baslik)
    ray = ray or ray_uret(metin, dil)
    if not yan and ilet_var and not ilet_once:
        yan = f'<aside class="side-rail"><div class="box cta-box"><h2 class="rail-h">{d["anlat"]}</h2>{tel(dil, "no")}<a class="dug" href="#iletisim">{d["iletisim"]}</a></div></aside>'
    il = ilet(dil, konu or baslik, mesaj, ilet_baslik, form) if ilet_var else ''
    bant = f'''<div class="bant koyu{' kisi' if bant_ek else ''}">{bant_ek or resim(foto)}<div class="article-head">{yolu(dil, yol)}{kafa}{baska(bas, dil, ad)}</div></div>'''
    duzen = f'''<div class="sayfa{'' if ray else ' tek'}">{baglar(ray, ilet_var)}<article>{metin.strip()}</article>{baglar(yan, ilet_var)}</div>'''
    icerik = '\n'.join(x for x in ([bant, il, duzen] if ilet_once else [bant, duzen, il]) if x)
    return belge(ad, dil, bas, icerik, mesaj, '#iletisim' if ilet_var else '/iletisim.html', betik)
