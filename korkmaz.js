/* Korkmaz Hukuk Bürosu: bütün sayfaların ortak davranışları */
(function(){
  var d=document;

  // Yenilemede başa dön, geri/ileri gezinmede konumu koru
  try{if('scrollRestoration' in history){var n=performance.getEntriesByType('navigation')[0];history.scrollRestoration=n&&n.type==='reload'?'manual':'auto'}}catch(e){}

  // Çerez onayı; Google Analytics yalnızca onaydan sonra yüklenir
  (function(){
    var GID='G-V2X00GQCW3',c=null,b=d.getElementById('cookieBanner');
    function oku(){try{return localStorage.getItem('cookieConsent')}catch(e){return null}}
    function yaz(v){try{localStorage.setItem('cookieConsent',v)}catch(e){}if(b)b.hidden=true}
    function ga(){
      if(window.__gaLoaded)return;window.__gaLoaded=true;
      var s=d.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GID;d.head.appendChild(s);
      window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};
      gtag('js',new Date());gtag('config',GID);
    }
    c=oku();
    if(c==='accepted'){ga();return}
    if(c==='rejected'||!b)return;
    b.hidden=false;
    d.getElementById('cookieAccept').onclick=function(){yaz('accepted');ga()};
    d.getElementById('cookieReject').onclick=function(){yaz('rejected')};
  })();

  // Telefon ve WhatsApp tıklamalarını ölç (yalnızca onay varsa gtag tanımlıdır)
  d.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="tel:"],a[href*="wa.me"]');
    if(a&&typeof window.gtag==='function')gtag('event','iletisim_tikla',{yontem:a.getAttribute('href').indexOf('tel:')===0?'telefon':'whatsapp'});
  });

  // Üst bölüm ve menü
  var menu=d.querySelector('.menu'),b=d.querySelector('.menu-dug'),ac=b.textContent;
  function kay(){d.body.classList.toggle('kaydi',scrollY>40)}
  addEventListener('scroll',kay,{passive:true});kay();
  function ayar(v){d.body.classList.toggle('menu-acik',v);b.setAttribute('aria-expanded',v);b.textContent=v?b.dataset.kapat:ac}
  b.onclick=function(){ayar(!d.body.classList.contains('menu-acik'))};
  d.addEventListener('click',function(e){
    menu.querySelectorAll('details[open]').forEach(function(x){if(!x.contains(e.target)||e.target.closest('details>div a'))x.open=false});
    if(e.target.closest('.menu a'))ayar(false);
  });
  d.addEventListener('keydown',function(e){
    if(e.key!=='Escape')return;
    var x=menu.querySelector('details[open]');
    if(x){x.open=false;x.querySelector('summary').focus()}
    else if(d.body.classList.contains('menu-acik')){ayar(false);b.focus()}
  });

  // Ana sayfadaki sekmeler
  var s=d.getElementById('sek');
  if(s){
    var B=[].slice.call(s.children),P=B.map(function(x){return d.getElementById(x.getAttribute('aria-controls'))});
    var sec=function(n,f){B.forEach(function(x,i){x.setAttribute('aria-selected',i===n);x.tabIndex=i===n?0:-1;P[i].hidden=i!==n});if(f)B[n].focus()};
    B.forEach(function(x,i){
      x.onclick=function(){sec(i)};
      x.onkeydown=function(e){var y=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(y){e.preventDefault();sec((i+y+B.length)%B.length,true)}};
    });
    sec(0);
  }

  // Talep formu: yalnızca sunucu kabul ederse başarı mesajı gösterilir
  var f=d.querySelector('form.talep');
  if(f)f.onsubmit=function(e){
    e.preventDefault();
    var o=f.querySelector('[role=status]'),t=f.querySelector('button'),et=t.textContent,ad=f.elements.ad.value.trim();
    f.elements.subject.value='Yeni İletişim Talebi'+(ad?' — '+ad:'');
    t.disabled=true;t.textContent=f.dataset.bekle;o.textContent='';
    fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()})
      .then(function(y){if(!y.ok)throw 0;o.textContent=f.dataset.oldu;f.reset();if(window.gtag)gtag('event','danisma_formu_gonderildi',{form:'iletisim'})})
      .catch(function(){o.textContent=f.dataset.hata})
      .then(function(){t.disabled=false;t.textContent=et});
  };

  // İçindekiler: okunan bölümü işaretle
  var L=[].slice.call(d.querySelectorAll('.toc-rail a[href^="#"]'));
  if(L.length){
    var H=L.map(function(a){return d.getElementById(decodeURIComponent(a.hash.slice(1)))}),bek=0;
    var isle=function(){bek=0;var k=0;H.forEach(function(h,i){if(h&&h.getBoundingClientRect().top<140)k=i});
      L.forEach(function(a,i){a.classList.toggle('active',i===k);if(i===k)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')})};
    addEventListener('scroll',function(){if(!bek)bek=requestAnimationFrame(isle)},{passive:true});isle();
  }

  // Dipnot: tıklanınca metnin yanında açılır
  if(d.querySelector('.prose sup a[href^="#dn-"]')){
    var pop=d.createElement('div');pop.className='fn-pop';pop.hidden=true;d.body.appendChild(pop);
    var gizle=function(){pop.hidden=true};
    d.addEventListener('click',function(e){
      var a=e.target.closest('.prose sup a[href^="#dn-"]'),k=a&&d.getElementById(a.hash.slice(1));
      if(!k){if(!e.target.closest('.fn-pop'))gizle();return}
      e.preventDefault();
      var t=k.cloneNode(true),g=t.querySelector('a[href^="#dnref"]');if(g)g.remove();
      pop.innerHTML=t.innerHTML.trim();pop.hidden=false;
      var r=a.getBoundingClientRect();
      pop.style.top=scrollY+r.bottom+6+'px';
      pop.style.left=Math.max(8,Math.min(scrollX+r.left,scrollX+d.documentElement.clientWidth-pop.offsetWidth-12))+'px';
    });
    addEventListener('scroll',gizle,{passive:true});addEventListener('resize',gizle);
    d.addEventListener('keydown',function(e){if(e.key==='Escape')gizle()});
  }

  // Hukuk rehberi: yazılarda arama
  var q=d.getElementById('ara');
  if(q){
    var kucuk=function(x){return x.toLocaleLowerCase('tr').replace(/\s+/g,' ').trim()};
    var ES={haciz:['hacz'],haczi:['haciz','hacz'],bosanma:['boşanma'],veraset:['miras'],miras:['veraset'],kira:['kiracı'],isci:['işçi'],isveren:['işveren'],fesih:['feshi'],itiraz:['itirazı'],kidem:['kıdem'],icra:['icra']};
    var I=[].slice.call(d.querySelectorAll('.kume li')).map(function(l){return{l:l,t:kucuk(l.textContent+' '+l.closest('.kume').firstChild.textContent+' '+(l.closest('.dilde')?l.closest('.dilde').dataset.ad:'')+' '+l.querySelector('a').getAttribute('href'))}});
    q.addEventListener('input',function(){
      var K=kucuk(q.value).split(' ').filter(Boolean),n=0;
      I.forEach(function(x){var v=K.every(function(w){return[w].concat(ES[w]||[]).some(function(y){return x.t.indexOf(y)>-1})});x.l.hidden=!v;if(v)n++});
      d.querySelectorAll('.dilde').forEach(function(k){k.hidden=!k.querySelector('li:not([hidden])')});
      d.querySelectorAll('.kume').forEach(function(k){k.hidden=!k.querySelector('li:not([hidden])')});
      d.getElementById('araSonuc').textContent=K.length?n+' yazı bulundu':'';
      d.getElementById('araBos').hidden=n>0;
    });
  }
})();
