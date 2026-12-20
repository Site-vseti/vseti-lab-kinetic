import sys
MOLF = sys.argv[1] if len(sys.argv) > 1 else "../smd-anim/l/135736.json"
MOLN = sys.argv[2] if len(sys.argv) > 2 else "«Молекула со связями» (замена №3)"
# «СМД+»: варианты 1 и 3 вместе — полный сайт на основе демо smd-site (тот не трогаем). Собирает index.html.
s = open('../smd-site/index.html', encoding='utf-8').read()
s = s.replace('assets/', '../smd-site/assets/')
a = s.index('<div class="scroller" id="scroller">'); b = s.index('<main id="top">')
HERO = '''<section class="mx" id="hero" aria-label="«СМД+» — запись к врачу">
  <div class="mx-bg sbg" data-l="kardio-wide.json" data-lm="kardio-wide-m.json" aria-hidden="true"></div>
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
s = s.replace('<section class="blk" id="implant">', '<section class="blk" id="implant"><div class="s-net sbg" data-v="net" data-bg="ffffff" aria-hidden="true"></div>', 1)
# картинка с челюстями: та же иллюстрация клиники (slider-7-impl.jpg с cmd.spb.ru) в большом размере, обрезана по рисунку
s = s.replace('<div class="cimg"><img src="../smd-site/assets/img/impl.webp" alt="Схема дентального импланта" loading="lazy" referrerpolicy="no-referrer"></div>', '<div class="cimg ci-big"><img src="impl-big.webp" alt="Челюсти с зубными имплантами" width="900" height="572" loading="lazy"></div>', 1)

# Сценки с врачами из витрины /demo/smd-anim/vrachi.html (20.12): в каждом разделе своя, по смыслу; грузятся, только когда раздел на виду
def scn(f, cls=''):
    return '<div class="scn%s sbg" data-l="../smd-anim/l/%s.json" aria-hidden="true"></div>' % (cls, f)
def after_in(s, anchor, start, html):
    i = s.index(start); j = s.index(anchor, i) + len(anchor)
    return s[:j] + html + s[j:]
def into_center(s, sid, f):
    i = s.index('id="%s"' % sid); c = s.index('<div class="center">', i); j = s.index('</div>', c)
    return s[:j] + scn(f) + s[j:]
s = s.replace('<div class="circle"><b>6</b><span>врачей<br>в команде клиники</span></div>', scn('119294', ' scn-a'), 1)
s = after_in(s, 'Записаться на консультацию</a>', '<section class="blk" id="implant">', scn('146041', ' scn-l'))
def side(s, sid, f, lr):
    i = s.index('id="%s"' % sid); c = s.index('<div class="center">', i); j = s.index('</div>', c)
    inner = s[c + len('<div class="center">'):j]
    return s[:c] + '<div class="center side side-%s"><div class="tx">%s</div>%s' % (lr, inner, scn(f)) + s[j:]
for sid, f in (('doctors', '128356'), ('contacts', '1047191')):
    s = into_center(s, sid, f)
s = side(s, 'prices', '88284', 'r'); s = side(s, 'booking', '40183', 'l'); s = side(s, 'reviews', '114372', 'r')
# WhatsApp и Telegram — аккуратные круглые значки (Simple Icons, CC0)
s = s.replace('<a class="btn wa" href="https://wa.me/79692041639" target="_blank" rel="noopener">WhatsApp</a>', '<a class="ic wa" href="https://wa.me/79692041639" target="_blank" rel="noopener" aria-label="Написать в WhatsApp" title="WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg></a>', 1)
s = s.replace('<a class="btn tg" href="https://t.me/+79692041639" target="_blank" rel="noopener">Telegram</a>', '<a class="ic tg" href="https://t.me/+79692041639" target="_blank" rel="noopener" aria-label="Написать в Telegram" title="Telegram"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg></a>', 1)
s = s.replace('<h2 class="ph3">Акции</h2>', '<h2 class="ph3">Акции</h2>' + scn('1046973'), 1)
# Вместо четырёх картинок (20.12): «Стоматология», «Массаж» и «Имплантация» — картинки FLUX.1-schnell (лицензия Apache 2.0) с медленным наездом камеры, «Урология и УЗИ» — лотти с LottieFiles; движутся, только когда на виду
def kb(name, alt, w, h, cls=''):
    return '<div class="kbw sbg%s"><img src="v/%s.webp" alt="%s" width="%d" height="%d" loading="lazy"></div>' % (cls, name, alt, w, h)
for img, html in (('../smd-site/assets/img/karies.webp', kb('stom', 'Светлый стоматологический кабинет', 900, 478)),
                  ('../smd-site/assets/photos/urolog.webp', '<div class="cl sbg" data-l="v/uzi.json" aria-label="Урология и УЗИ"></div>'),
                  ('../smd-site/assets/img/massage.webp', kb('massazh', 'Кабинет массажа и физиотерапии', 900, 478, ' kb2'))):
    i = s.index('<img src="%s"' % img); j = s.index('>', i) + 1
    s = s[:i] + html + s[j:]
s = s.replace('<img src="impl-big.webp" alt="Челюсти с зубными имплантами" width="900" height="572" loading="lazy">', kb('implant', 'Зубной имплант с коронкой между зубами', 900, 577), 1)
CSS = '''
/* варианты 1 + 3 (20.12): первый экран без параллакса, запись за минуту и цены на виду */
section.mx{position:relative;overflow:hidden;padding:calc(var(--hh) + 92px) 0 34px;background:linear-gradient(180deg,#f4f9fc 0%,#fff 70%)}
/* кардиограмма — бегущая линия через весь экран до фото, в белой полосе над заголовком: удар из лотти №1, повторён 6 раз (на телефоне 3) и сжат по высоте (kardio-wide*.json); размер и место задаёт fitK() */
.mx-bg{position:absolute;left:0;top:calc(var(--hh) + 10px);width:100%;height:calc(100vw / 5.5);opacity:.8;pointer-events:none}
@media(min-width:900px){section.mx{padding-top:calc(var(--hh) + 18px)}}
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
.s-net{position:absolute;inset:0;pointer-events:none;opacity:1}
@media (prefers-reduced-motion:reduce){.mx-bg{opacity:.5}}
.scn{width:min(320px,84%);height:180px;margin:14px auto 0;pointer-events:none}.scn svg{width:100%!important;height:100%!important}
.scn-l{margin:18px 0 0;width:min(300px,92%)}#promoBox .scn{margin:4px auto 12px}#doctors .scn{margin-top:-18px}
.bigprice .scn{align-self:center;margin-top:22px}.about .scn{align-self:center}
.scn-a{width:min(320px,90%);height:190px;margin:0 auto}
.ci-big{height:auto;aspect-ratio:900/577;max-height:340px;background:#d9efe6}
.kbw{width:100%;height:100%;overflow:hidden}.kbw img{width:100%;height:100%;object-fit:cover;display:block;transform:scale(1.04);animation:kb 16s ease-in-out infinite alternate;animation-play-state:paused}
.kbw.on img{animation-play-state:running}.kb2 img{animation-name:kb2}
@keyframes kb{from{transform:scale(1.04) translate(0,0)}to{transform:scale(1.18) translate(-3%,-2%)}}
@keyframes kb2{from{transform:scale(1.18) translate(3%,1%)}to{transform:scale(1.04) translate(0,0)}}
.cl{width:100%;height:100%;background:#f3f9fc}.cl svg{width:100%!important;height:100%!important}
@media (prefers-reduced-motion:reduce){.kbw img{animation:none}}
.side{display:grid;grid-template-columns:1fr 128px;gap:12px;align-items:center;text-align:left;margin-bottom:24px}
.side-l{grid-template-columns:128px 1fr}.side-l .scn{order:-1}
.side .sub{margin:0!important;max-width:none}.side h2{margin-bottom:.35em}.side .scn{width:100%;height:128px;margin:0}
.ic{display:inline-flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:50%;color:#fff;flex:none;transition:transform .15s}
.ic svg{width:26px;height:26px;fill:currentColor}.ic.wa{background:#25D366}.ic.tg{background:#26A5E4}.ic:hover{transform:translateY(-2px)}
.msg{align-items:center}
@media(min-width:900px){.side{grid-template-columns:1fr 280px;gap:40px;max-width:940px;margin:0 auto 34px}.side-l{grid-template-columns:280px 1fr}.side .scn{height:190px}.scn-a{height:240px}.bigprice .scn{width:min(380px,100%);height:250px}}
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
  var lite=!!(navigator.connection&&navigator.connection.saveData);
  function start(el){
    if(el.classList.contains('kbw')){if(!still&&!lite)el.classList.add('on');return;}
    if(el.dataset.l){var a=live.get(el);
      if(!a&&window.lottie){a=lottie.loadAnimation({container:el,renderer:'svg',loop:true,autoplay:false,path:(innerWidth<900&&el.dataset.lm)||el.dataset.l,rendererSettings:{preserveAspectRatio:'xMidYMid meet',progressiveLoad:true}});
        a.addEventListener('DOMLoaded',function(){if(still||!vis.has(el))a.goToAndStop(Math.floor(a.totalFrames*.35),true);else a.play();});live.set(el,a);}
      else if(a&&a.isLoaded&&!still)a.play();
    }else if(!still&&!live.get(el)){
      var go=function(){if(!vis.has(el)||live.get(el))return;live.set(el,VANTA.NET({el:el,mouseControls:true,touchControls:false,gyroControls:false,scale:1,scaleMobile:1,color:0x3f97cf,backgroundColor:parseInt(el.dataset.bg||'eaf7e6',16),points:7,maxDistance:18,spacing:20}));};
      if(window.VANTA&&VANTA.NET)go();else if(!three){three=1;lib('../smd-anim/three.r134.min.js',function(){lib('../smd-anim/vanta.net.min.js',go);});}
    }
  }
  function fitK(){var bg=document.querySelector('#hero .mx-bg'),hero=document.getElementById('hero');if(!bg||!hero)return;
    var eb=hero.querySelector('.eb'),ph=hero.querySelector('.mx-ph'),hr=hero.getBoundingClientRect(),wide=ph.getBoundingClientRect().left-hr.left>hr.width/2,
      w=wide?Math.max(240,ph.getBoundingClientRect().left-hr.left-14):hr.width,h=w/(wide?11:5.5),hd=document.querySelector('.hdr').getBoundingClientRect().height,
      top=(hd+eb.getBoundingClientRect().top-hr.top)/2-h/2;
    bg.style.width=w+'px';bg.style.height=h+'px';bg.style.top=top+'px';}
  fitK();addEventListener('resize',fitK);
  function stop(el){if(el.classList.contains('kbw')){el.classList.remove('on');return;}var a=live.get(el);if(!a)return;if(el.dataset.l)a.pause();else{a.destroy();live.delete(el);}}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){vis.add(e.target);start(e.target);}else{vis.delete(e.target);stop(e.target);}});},{rootMargin:'100px 0px'});
  document.querySelectorAll('.sbg').forEach(function(el){io.observe(el);});
  var pb=document.getElementById('promoBox');if(pb)new MutationObserver(function(){pb.querySelectorAll('.sbg').forEach(function(el){io.observe(el);});}).observe(pb,{childList:true});
});
</script>
'''
s = s.replace('</body>', LOT + '</body>', 1)
DEMO = '<p class="mx-demo">Фоны из витрины анимаций: первый экран — №1 «Кардиограмма», «Имплантация» — №8 «Сеть нейронов». Картинки «Стоматология», «Массаж и физиотерапия» и «Имплантация» созданы нейросетью FLUX.1-schnell (лицензия Apache 2.0), анимация «Урология и УЗИ» — LottieFiles, Lottie Simple License. Сценки из витрины врачей: «О клинике» — №4 «Семья под защитой», «Имплантация» — №8 «Беседа с врачом», «Наши врачи» — №1 «Врачи клиники», «Цены» — №3 «Врач с картой пациента», «Акции» — №7 «Доктор», «Запись» — №5 «Медсестра», «Отзывы» — №2 «Приём ребёнка», «Контакты» — №6 «Врач на связи».</p>'
k = s.rindex('</footer>')
s = s[:k] + DEMO + s[k:]
s = s.replace('<title>', '<title>Варианты 1 + 3 — ', 1)
open('index.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
