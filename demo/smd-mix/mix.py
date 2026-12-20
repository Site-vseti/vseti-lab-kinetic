import sys
MOLF = sys.argv[1] if len(sys.argv) > 1 else "../smd-anim/l/135736.json"
MOLN = sys.argv[2] if len(sys.argv) > 2 else "«Молекула со связями» (замена №3)"
# «СМД+»: варианты 1 и 3 вместе — полный сайт на основе демо smd-site (тот не трогаем). Собирает index.html.
s = open('../smd-site/index.html', encoding='utf-8').read()
s = s.replace('assets/', '../smd-site/assets/')
a = s.index('<div class="scroller" id="scroller">'); b = s.index('<main id="top">')
HERO = '''<section class="mx" id="hero" aria-label="«СМД+» — запись к врачу">
  <div class="mx-bg sbg" data-l="../smd-anim/l/97068.json" aria-hidden="true"></div>
  <div class="wrap mx-in">
    <div class="mx-t">
      <span class="eb">Санкт-Петербург · м.&nbsp;«Пионерская» · ежедневно <span class="nw">9:00–21:00</span></span>
      <h1>Запишитесь к&nbsp;нужному врачу <em>за&nbsp;1&nbsp;минуту</em></h1>
      <p class="lead">«СМД+» — стоматология и медицинская диагностика: лечение зубов, имплантация, протезирование и ортодонтия, а также УЗИ, анализы и урология.</p>
      <div class="mx-b"><a class="btn mx-go" href="#bk" data-rec>Записаться за 1 минуту</a><a class="btn ghost" href="#prices">Посмотреть цены</a></div>
      <p class="mx-n">Выберите направление, врача, день и время — администратор подтвердит запись по телефону.</p>
    </div>
    <div class="mx-ph"><img src="../smd-site/assets/woman-600.webp" srcset="../smd-site/assets/woman-420.webp 420w, ../smd-site/assets/woman-600.webp 600w" sizes="(min-width:900px) 34vw, 70vw" width="600" height="692" alt="Улыбающаяся девушка — пациентка клиники" fetchpriority="high">
      <a class="chip c1" href="#implant"><b>от 25&nbsp;000&nbsp;₽</b>имплант + операция</a><a class="chip c2" href="#doctors"><b>до 30 лет</b>стаж врачей</a></div>
  </div>
  <div class="wrap"><div class="mx-pr">
    <div class="mx-ph2"><b>Цены — открыто</b><span>Как в прайсе клиники, 133 услуги с поиском по слову</span></div>
    <div class="mx-rows"><div><span>Имплант «Ленмириот», Россия</span><i>от 25&nbsp;000&nbsp;₽</i></div><div><span>Имплант «Осстем», Южная Корея</span><i>35&nbsp;500&nbsp;₽</i></div><div><span>Имплант «Дентиум», Южная Корея</span><i>35&nbsp;700&nbsp;₽</i></div><div><span>Имплант «Импро», Германия</span><i>43&nbsp;900&nbsp;₽</i></div></div>
    <p class="mx-sm">Имплант вместе с операцией. Коронки и абатменты оплачиваются отдельно — это тоже есть в прайсе.</p>
    <a class="btn ghost mx-all" href="#prices">Все цены и поиск по услугам</a>
  </div></div>
</section>
'''
s = s[:a] + HERO + s[b:]
s = s.replace('<section class="blk" id="implant">', '<section class="blk" id="implant"><div class="s-mol sbg" data-l="' + MOLF + '" aria-hidden="true"></div>', 1)
s = s.replace('<section class="blk alt" id="booking">', '<section class="blk alt" id="booking"><div class="s-net sbg" data-v="net" aria-hidden="true"></div>', 1)

# Сценки с врачами из витрины /demo/smd-anim/vrachi.html (20.12): в каждом разделе своя, по смыслу; грузятся, только когда раздел на виду
def scn(f, cls=''):
    return '<div class="scn%s sbg" data-l="../smd-anim/l/%s.json" aria-hidden="true"></div>' % (cls, f)
def after_in(s, anchor, start, html):
    i = s.index(start); j = s.index(anchor, i) + len(anchor)
    return s[:j] + html + s[j:]
def into_center(s, sid, f):
    i = s.index('id="%s"' % sid); c = s.index('<div class="center">', i); j = s.index('</div>', c)
    return s[:j] + scn(f) + s[j:]
s = after_in(s, '</p>', '<section class="after" id="about">', scn('119294', ' scn-l'))
s = after_in(s, 'Записаться на консультацию</a>', '<section class="blk" id="implant">', scn('146041', ' scn-l'))
for sid, f in (('doctors', '128356'), ('prices', '88284'), ('booking', '40183'), ('reviews', '114372'), ('contacts', '1047191')):
    s = into_center(s, sid, f)
s = s.replace('<h2 class="ph3">Акции</h2>', '<h2 class="ph3">Акции</h2>' + scn('1046973'), 1)
CSS = '''
/* варианты 1 + 3 (20.12): первый экран без параллакса, запись за минуту и цены на виду */
.mx{position:relative;overflow:hidden;padding:calc(var(--hh) + 18px) 0 34px;background:linear-gradient(180deg,#f4f9fc 0%,#fff 70%)}
.mx-bg{position:absolute;left:0;right:0;top:calc(var(--hh) - 30px);height:min(420px,60vw);opacity:.55;pointer-events:none}
.mx-bg svg{width:100%!important;height:100%!important}
.mx-in{position:relative;display:grid;gap:22px;align-items:center}
.mx h1 em{font-style:normal;color:var(--b)}
.mx-b{display:flex;gap:10px;flex-wrap:wrap}.mx-b .btn{flex:1 1 auto}
.mx-go{box-shadow:0 10px 24px rgba(42,127,184,.35)}
.mx-n{font-size:.88rem;color:#51636f;margin-top:10px;max-width:44ch}
.mx-ph{position:relative;border-radius:220px 220px 28px 28px;background:linear-gradient(160deg,#cfe9f7,#D7EFCF);overflow:hidden;aspect-ratio:1/1.02;max-width:430px;width:100%;justify-self:center}
.mx-ph img{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:96%;width:auto;max-width:none}
.mx .chip{position:absolute;background:#fff;border-radius:16px;padding:10px 14px;box-shadow:0 10px 26px rgba(20,60,90,.16);font-size:.8rem;line-height:1.25;color:#51636f;text-decoration:none}
.mx .chip b{display:block;font-size:1.05rem;color:var(--t)}.mx .c1{left:10px;bottom:22px}.mx .c2{right:10px;top:46%}
.mx-pr{position:relative;margin-top:22px;background:#fff;border:1px solid var(--ln);border-radius:24px;padding:18px;box-shadow:0 14px 40px rgba(30,90,140,.08)}
.mx-ph2 b{display:block;font:700 1.25rem var(--fh)}.mx-ph2 span{color:#51636f;font-size:.9rem}
.mx-rows{margin:12px 0 6px}.mx-rows div{display:flex;justify-content:space-between;gap:10px;align-items:baseline;padding:9px 0;border-bottom:1px dashed var(--ln);font-size:.95rem}
.mx-rows i{font-style:normal;font-weight:800;color:var(--bdd);white-space:nowrap}
.mx-sm{font-size:.82rem;color:#6b7c88;margin:6px 0 14px}.mx-all{width:100%}
.after{margin-top:0!important;min-height:0!important;background:var(--g2)!important;pointer-events:auto!important}.after .wrap{opacity:1!important;transform:none!important}
.mx-demo{font-size:.78rem;color:#6b7c88;text-align:center;padding:10px 16px 0}
@media(min-width:900px){.mx-in{grid-template-columns:1.1fr .9fr}.mx-pr{display:grid;grid-template-columns:1fr 1.4fr;gap:8px 28px;align-items:center}.mx-pr .mx-sm,.mx-pr .mx-all{grid-column:2}}
#implant,#booking{position:relative;overflow:hidden}#implant>.wrap,#booking>.wrap{position:relative;z-index:1}
.s-mol{position:absolute;right:-6%;top:-4%;width:min(560px,80vw);aspect-ratio:1;opacity:.55;pointer-events:none}.s-mol svg,.mx-bg svg{width:100%!important;height:100%!important}
.s-net{position:absolute;inset:0;pointer-events:none;opacity:1}
@media (prefers-reduced-motion:reduce){.mx-bg{opacity:.5}}
.scn{width:min(320px,84%);height:180px;margin:14px auto 0;pointer-events:none}.scn svg{width:100%!important;height:100%!important}
.scn-l{margin:18px 0 0;width:min(300px,92%)}#promoBox .scn{margin:4px auto 12px}#booking .scn{margin-bottom:16px}
@media(min-width:900px){.scn{height:210px}}
'''
s = s.replace('</style>', CSS + '</style>', 1)
i = s.index('/* ---------- параллакс ---------- */'); j = s.index('/* ---------- данные ---------- */')
s = s[:i] + "document.documentElement.classList.add('ready');\n\n" + s[j:]
LOT = '''<script src="../smd-anim/lottie_svg.min.js" defer></script>
<script>
/* Фоны: первый экран — №1 «Кардиограмма», раздел «Имплантация» — ''' + MOLN + ''', «Запись» — №8 «Сеть нейронов» (Vanta.js) из витрины /demo/smd-anim/.
   Грузятся после страницы и только когда раздел на виду; при «уменьшить движение» — неподвижный кадр, сеть не включается */
addEventListener('load',function(){
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches,live=new Map(),vis=new Set(),three=null;
  function lib(src,cb){var s=document.createElement('script');s.src=src;s.onload=cb;document.head.appendChild(s);}
  function start(el){
    if(el.dataset.l){var a=live.get(el);
      if(!a&&window.lottie){a=lottie.loadAnimation({container:el,renderer:'svg',loop:true,autoplay:false,path:el.dataset.l,rendererSettings:{preserveAspectRatio:'xMidYMid meet',progressiveLoad:true}});
        a.addEventListener('DOMLoaded',function(){if(still||!vis.has(el))a.goToAndStop(Math.floor(a.totalFrames*.35),true);else a.play();});live.set(el,a);}
      else if(a&&a.isLoaded&&!still)a.play();
    }else if(!still&&!live.get(el)){
      var go=function(){if(!vis.has(el)||live.get(el))return;live.set(el,VANTA.NET({el:el,mouseControls:true,touchControls:false,gyroControls:false,scale:1,scaleMobile:1,color:0x3f97cf,backgroundColor:0xeaf7e6,points:7,maxDistance:18,spacing:20}));};
      if(window.VANTA&&VANTA.NET)go();else if(!three){three=1;lib('../smd-anim/three.r134.min.js',function(){lib('../smd-anim/vanta.net.min.js',go);});}
    }
  }
  function stop(el){var a=live.get(el);if(!a)return;if(el.dataset.l)a.pause();else{a.destroy();live.delete(el);}}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){vis.add(e.target);start(e.target);}else{vis.delete(e.target);stop(e.target);}});},{rootMargin:'100px 0px'});
  document.querySelectorAll('.sbg').forEach(function(el){io.observe(el);});
  var pb=document.getElementById('promoBox');if(pb)new MutationObserver(function(){pb.querySelectorAll('.sbg').forEach(function(el){io.observe(el);});}).observe(pb,{childList:true});
});
</script>
'''
s = s.replace('</body>', LOT + '</body>', 1)
DEMO = '<p class="mx-demo">Фоны из витрины анимаций: первый экран — №1 «Кардиограмма», «Имплантация» — ' + MOLN + ', «Запись на приём» — №8 «Сеть нейронов». Сценки из витрины врачей: «О клинике» — №4 «Семья под защитой», «Имплантация» — №8 «Беседа с врачом», «Наши врачи» — №1 «Врачи клиники», «Цены» — №3 «Врач с картой пациента», «Акции» — №7 «Доктор», «Запись» — №5 «Медсестра», «Отзывы» — №2 «Приём ребёнка», «Контакты» — №6 «Врач на связи».</p>'
k = s.rindex('</footer>')
s = s[:k] + DEMO + s[k:]
s = s.replace('<title>', '<title>Варианты 1 + 3 — ', 1)
open('index.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
