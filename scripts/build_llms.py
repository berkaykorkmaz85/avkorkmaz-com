import re,html,sys
import os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# Yeni sayfa eklenince: sitemap'e ekle, aşağıdaki gruplardan birine yaz (icra grubu kalanları otomatik toplar), sonra: python3 scripts/build_llms.py
NAME={'':'Korkmaz Hukuk Bürosu — Denizli Avukat (ana sayfa)','hakkimizda.html':'Hakkımızda','av-berkay-korkmaz.html':'Av. Berkay Korkmaz — Denizli Barosu'}
locs=[l.replace('https://avkorkmaz.com/','') for l in re.findall(r'<loc>([^<]*)',open(root+'sitemap.xml').read())]
def meta(p):
    s=open(root+(p or 'index.html'),encoding='utf-8').read()
    t=html.unescape(re.search(r'<title>(.*?)</title>',s,re.S).group(1)).strip()
    t=re.sub(r'\s*\|.*$','',t) if not t.startswith('Av. Berkay') else t.split(' | Korkmaz')[0]
    d=re.search(r'<meta name="description" content="([^"]*)"',s)
    return t, html.unescape(d.group(1)) if d else ''
G=[('Büro ve avukat',['','hakkimizda.html','av-berkay-korkmaz.html','iletisim.html','calisma-alanlari.html','makaleler.html','hesaplama-araclari.html','denizli-icra-avukati.html','denizli-bosanma-aile-avukati.html','denizli-is-avukati.html','denizli-miras-avukati.html','denizli-ceza-avukati.html','denizli-sirket-ticaret-avukati.html','denizli-tevkil-avukati.html','denizli-ilcelerinde-avukat.html','online-hukuki-danismanlik.html','sozlesme-hazirlama-inceleme.html','yurt-disindaki-vatandaslar-icin-hukuki-hizmet.html']),
 ('İş hukuku',['maasimi-odemeyen-isveren-ne-yapabilirim.html','isten-cikarildim-haklarim-nelerdir.html','kidem-tazminati-nasil-hesaplanir.html','istifa-edersem-kidem-alir-miyim.html','ise-iade-davasi.html','izin-gunumde-ise-gitmedim-kovuldum.html']),
 ('Aile hukuku',['bosanma-davasi-nedir.html','bosanmada-mal-paylasimi.html','bosanmada-velayet.html','bosanmada-ziynet-altin-iadesi.html','nafaka-turleri-ve-hesabi.html','nafaka-odenmiyor-icra-ile-tahsil.html','tanima-ve-tenfiz-davasi.html','yurt-disinda-yasayan-turkiyede-bosanma.html']),
 ('Ceza hukuku',['hakaret-sucu-ve-cezasi.html','supheli-sanik-haklari-ifade-verme.html','uzlasma-nedir-hangi-suclarda.html','adli-kontrol-ve-tutukluluk.html']),
 ('Kira, tüketici ve borçlar',['kira-artis-orani-tufe.html','depozito-iade-edilmiyor-ne-yapmaliyim.html','tahliye-taahhutnamesi-gecerli-mi.html','ihtarname-nasil-cekilir-ornek.html','senetsiz-verilen-borc-geri-alinir-mi.html','kefil-sorumlulugu-borclu-odemiyor.html','zorla-imzalatilan-senet-iptal-edilir-mi.html','ikinci-el-aracta-gizli-ayip-hasar-kaydi.html','internetten-alinan-urun-iade-edilmiyor.html','yeni-dairede-gizli-ayip-muteahhit.html','trafik-cezasina-itiraz-nasil-yapilir.html','spk-fon-tasfiyesi-tera-pusula-yatirimci-haklari.html']),
 ('Miras',['mirascilik-belgesi-veraset-ilami-nasil-alinir.html','yurt-disinda-yasarken-turkiyedeki-miras.html','yurt-disindan-mirasin-reddi.html']),
]
used=set(sum([g[1] for g in G],[]))
icra=[l for l in locs if '/' not in l and l not in used and l.endswith('.html')]
G.insert(1,('İcra ve alacak',icra))
G.append(('Other languages / Diğer diller',['english-speaking-lawyer-denizli.html','anwalt-denizli-tuerkei.html']+[l for l in locs if '/' in l]))
missing=[l for l in locs if l not in sum([g[1] for g in G],[])]
assert not missing, missing
out=['# Korkmaz Hukuk Bürosu','',
'> Denizli (Merkezefendi) merkezli avukatlık bürosu. Av. Berkay Korkmaz, Denizli Barosu, sicil no 3530. Sitedeki makaleler Türk hukukuna ilişkin genel bilgilendirme amaçlıdır; somut olay için hukuki danışmanlık yerine geçmez.','',
'- Adres: Saraylar Mahallesi 496 Sokak No:13 D:15 Sağlıkhan İşhanı, 20020 Merkezefendi/Denizli',
'- Telefon: +90 507 194 55 50 · E-posta: info@avkorkmaz.com',
'- Çalışma saatleri: Pazartesi–Cumartesi 09:00–18:00',
'- Diller: Türkçe; yazışma İngilizce ve Almanca da yapılabilir.','']
for name,pages in G:
    out.append('## '+name); out.append('')
    for p in pages:
        t,d=meta(p); t=NAME.get(p,t)
        out.append(f'- [{t}](https://avkorkmaz.com/{p})'+(f': {d}' if d else ''))
    out.append('')
open(root+'llms.txt','w',encoding='utf-8').write('\n'.join(out).rstrip()+'\n')
print(len(locs),'url')
