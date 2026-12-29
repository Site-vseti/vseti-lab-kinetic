# «СМД+»: мини-приложение записи для показа клинике (20.12) — то же приложение /demo/smd/ (данные, запись, Telegram и MAX),
# переодетое в вид нового сайта /demo/smd-mix/: кардиограмма, быстрая запись с картинками, сценки с врачами. Собирает index.html.
s = open('../smd/index.html', encoding='utf-8').read()
def rep(old, new, cnt=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, cnt)
rep("fetch('data.json?v='", "fetch('../smd/data.json?v='")
# быстрые направления: имплантация отдельно, массаж — в цены
rep("function isUro(d){", "function isImpl(d){return /имплант/i.test(role(d));}\nfunction dirF(k){return k==='impl'?isImpl:(k==='uro'?isUro:isStom);}\nfunction isUro(d){")
rep("var list=D.doctors.filter(S.dir==='stom'?isStom:isUro);", "var list=D.doctors.filter(dirF(S.dir));")
# сценки и картинки нового сайта
rep("function render(){", r"""var SC='../smd-anim/l/',MX='../smd-mix/';
function scn(id,c){return '<div class="scn sbg'+(c?' '+c:'')+'" data-l="'+SC+id+'.json" aria-hidden="true"></div>';}
function qimg(k){return '<img src="'+MX+'v/'+({stom:'stom',impl:'implant',mass:'massazh',uro:'pochki'})[k]+'.webp" alt="" loading="lazy">';}
function qtile(k,t,n,att){return '<button type="button" class="qt kb" '+att+'><span class="qi">'+qimg(k)+'</span><span class="qn">'+t+'</span><span class="m">'+n+'</span></button>';}
var ANIMS=[],LIO=null,LQ=[],still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function killAnims(){ANIMS.forEach(function(a){try{a.destroy();}catch(e){}});ANIMS=[];if(LIO)LIO.disconnect();}
function lplay(el){
  if(!window.lottie){LQ.push(el);if(LQ.length===1){var sc=document.createElement('script');sc.src='../smd-anim/lottie_svg.min.js';sc.onload=function(){var q=LQ;LQ=[];q.forEach(lplay);};document.head.appendChild(sc);}return;}
  var a=el._a;
  if(!a){a=el._a=lottie.loadAnimation({container:el,renderer:'svg',loop:true,autoplay:false,path:el.getAttribute('data-l'),rendererSettings:{preserveAspectRatio:'xMidYMid meet',progressiveLoad:true}});ANIMS.push(a);
    a.addEventListener('DOMLoaded',function(){if(still||!el._v)a.goToAndStop(Math.floor(a.totalFrames*.35),true);else a.play();});}
  else if(a.isLoaded&&!still)a.play();
}
function setupAnims(){
  LIO=new IntersectionObserver(function(es){es.forEach(function(e){var el=e.target;el._v=e.isIntersecting;if(e.isIntersecting)lplay(el);else if(el._a)el._a.pause();});},{rootMargin:'80px 0px'});
  APP.querySelectorAll('.sbg').forEach(function(el){LIO.observe(el);});
  APP.querySelectorAll('.kb').forEach(function(el){el.classList.toggle('on',!still);});
}
function render(){""")
rep("if(D)APP.innerHTML=h;", "if(D){killAnims();APP.innerHTML=h;setupAnims();}")
rep("APP.innerHTML=vDone();", "killAnims();APP.innerHTML=vDone();setupAnims();")
# главная: вид нового сайта
a = s.index("function vHome(){"); b = s.index("/* ---- запись ---- */")
s = s[:a] + r"""function vHome(){
  var pr=(D.promos||[]).map(function(p){return '<div class="promo"><div class="pt">'+esc(p).replace(/(\d) (?=\d|₽|руб)/g,'$1 ').replace(/(\d) (?=\d|₽|руб)/g,'$1 ')+'</div></div>';}).join('');
  var ns=D.doctors.filter(isStom).length,ni=D.doctors.filter(isImpl).length,nu=D.doctors.filter(isUro).length;
  return '<div class="hero hx"><div class="kd sbg" data-l="'+MX+'kardio-wide-m.json" aria-hidden="true"></div>'+
   '<div class="tx"><span class="eb">м.&nbsp;«Пионерская» · ежедневно 9:00–21:00</span><h1>Запишитесь к&nbsp;нужному врачу <em>за&nbsp;1&nbsp;минуту</em></h1>'+
   '<p class="ad">Стоматология, имплантация, урология и&nbsp;УЗИ на&nbsp;Коломяжском,&nbsp;20</p></div>'+
   '<div class="woman"><img src="../smd-site/assets/woman-420.webp" srcset="../smd-site/assets/woman-420.webp 420w,../smd-site/assets/woman-600.webp 600w" sizes="260px" alt=""></div>'+
   '<div class="hb"><button type="button" class="btn go" data-act="rec">Записаться за 1 минуту</button><button type="button" class="btn sec" data-tab="price">Посмотреть цены</button></div></div>'+
   '<div class="sec-h"><h2>Быстрая запись</h2></div><div class="qd">'+
   qtile('stom','Стоматология','Врачей: '+ns,'data-qdir="stom"')+qtile('impl','Имплантация','Врачей: '+ni,'data-qdir="impl"')+
   qtile('uro','Урология и УЗИ','Врачей: '+nu,'data-qdir="uro"')+qtile('mass','Массаж и физиотерапия','Цены','data-qprice="массаж"')+'</div>'+
   '<div class="tiles">'+
   '<button type="button" class="tile" data-tab="docs"><span class="ib">'+ic('doc')+'</span>Наши врачи</button>'+
   '<a class="tile" href="tel:+78122505425"><span class="ib">'+ic('call')+'</span>Позвонить</a></div>'+
   '<div class="sec-h hs"><h2 id="promos">Акции</h2>'+scn('1046973','sm')+'</div>'+(pr||'<p class="m">Сейчас акций нет.</p>')+
   '<div class="fam">'+scn('119294')+'<p>Стоматология и&nbsp;диагностика в&nbsp;одном месте — для всей семьи</p></div>'+
   '<p class="m" style="margin-top:14px">Показ от веб-агентства «Всети». Данные с сайта cmd.spb.ru, обновлено '+esc(D.updated)+'. Запись в показе в клинику не уходит.</p>';
}
""" + s[b:]
# запись: направления с новыми картинками и сценкой медсестры
rep("""return steps(1)+'<div class="sh"><span class="m">Шаг 1 из 5</span></div><h2>Выберите направление</h2><div class="dirs">'+""",
    """var ni=D.doctors.filter(isImpl).length;
    return steps(1)+'<div class="sh"><span class="m">Шаг 1 из 5</span></div><div class="hs"><h2>Выберите направление</h2>'+scn('40183','sm')+'</div><div class="dirs">'+""")
rep("""<span class="di"><img src="'+banner('кариес')+'" alt="" referrerpolicy="no-referrer"></span>""", """<span class="di">'+qimg('stom')+'</span>""")
rep("""<span class="di"><img src="'+banner('уролог')+'" alt="" referrerpolicy="no-referrer"></span><span><h3>Урология и УЗИ</h3><span class="m">Врачей: '+nu+'</span></span><span class="go2">›</span></button></div>';""",
    """<span class="di">'+qimg('uro')+'</span><span><h3>Урология и УЗИ</h3><span class="m">Врачей: '+nu+'</span></span><span class="go2">›</span></button>'+
     '<button type="button" class="card pick dirc" style="margin:0" data-dir="impl"><span class="di">'+qimg('impl')+'</span><span><h3>Имплантация</h3><span class="m">Врачей: '+ni+'</span></span><span class="go2">›</span></button></div>';""")
rep("S.doc=d;S.dir=isStom(d)?'stom':'uro';", "S.doc=d;S.dir=isStom(d)?'stom':'uro';")
# врачи, цены, контакты — сценки
rep("""return '<h2>Наши врачи</h2>'+D.doctors.map(""", """return '<h2>Наши врачи</h2>'+scn('128356','wide')+D.doctors.map(""")
rep("""function vPrice(){
  return '<div class="search">""", """function vPrice(){
  return '<div class="hs"><h2>Цены на услуги</h2>'+scn('88284','sm')+'</div><div class="search">""")
rep("""return '<h2>Контакты</h2>'+""", """return '<h2>Контакты</h2>'+scn('1047191','wide')+""")
rep("""'<div class="gap"></div><a class="btn" href="'+MAP+'" data-ext>Открыть на Яндекс Картах</a>'+""",
    """'<div class="kv"><b>Написать</b><div class="msg"><a class="ic wa" href="https://wa.me/79692041639" data-ext aria-label="WhatsApp"><svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg></a><a class="ic tg" href="https://t.me/+79692041639" data-ext aria-label="Telegram"><svg viewBox="0 0 24 24"><path d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/></svg></a></div></div>'+
   '<div class="gap"></div><a class="btn" href="'+MAP+'" data-ext>Открыть на Яндекс Картах</a>'+""")
# быстрые плитки
rep("if((e=t.closest('[data-book]'))){", """if((e=t.closest('[data-qdir]'))){startRec();S.dir=e.getAttribute('data-qdir');S.step=1;render();window.scrollTo(0,0);return;}
  if((e=t.closest('[data-qprice]'))){q=e.getAttribute('data-qprice');setTab('price');return;}
  if((e=t.closest('[data-book]'))){""")
rep("<title>СМД+ — запись к врачу (показ)", "<title>«СМД+» — запись к врачу за 1 минуту (показ)")
CSS = r"""
/* вид нового сайта (20.12) */
.hx{min-height:0;padding-bottom:150px;background:linear-gradient(180deg,#f4f9fc 0%,#fff 62%,#eaf7e6 100%)}
.hx:before{display:none}
.hx .kd{width:100%;aspect-ratio:5.5;margin:6px 0 -4px;opacity:.65;pointer-events:none}.hx .kd svg{width:100%!important;height:100%!important}
.hx .tx{padding:4px 18px 0}.hx h1{font-size:26px;max-width:9.5em}.hx .ad{font-weight:700;max-width:11em;margin-top:6px}
.hx .eb{display:inline-block;font-size:12.5px;font-weight:800;color:var(--bd);margin-bottom:6px}
.hx .woman{width:48%;right:-4%;bottom:96px}
.hx .hb{position:absolute;left:16px;right:16px;bottom:14px;z-index:3;display:grid;grid-template-columns:1fr;gap:8px}
.hx .hb .btn{position:static;min-width:0;width:100%;font-size:16px;padding:0 14px;min-height:50px;white-space:nowrap}
.hx .hb .sec{background:rgba(255,255,255,.92);color:var(--bdd);border:1.5px solid var(--ln);min-height:46px}
.hx .hb .go{box-shadow:0 10px 22px rgba(42,127,184,.35)}
.qd{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 18px}
.qt{display:flex;flex-direction:column;align-items:flex-start;gap:2px;border:1px solid var(--ln);background:#fff;border-radius:20px;padding:0 0 12px;overflow:hidden;cursor:pointer;text-align:left;font:inherit;color:var(--t);box-shadow:var(--sh)}
.qt .qi{display:block;width:100%;aspect-ratio:16/10;overflow:hidden;background:#f3f9fc;margin-bottom:8px}
.qt .qi img{width:100%;height:100%;object-fit:cover;display:block;transform:scale(1.04);animation:kb 16s ease-in-out infinite alternate;animation-play-state:paused}
.qt.on .qi img{animation-play-state:running}.qt:nth-child(even) .qi img{animation-name:kb2}
.qt .qi .sbg{width:100%;height:100%}.qt .qi svg,.dirc .di svg{width:100%!important;height:100%!important}
.qt .qn{font-family:var(--fh);font-weight:700;font-size:15px;line-height:1.2;padding:0 12px}.qt .m{padding:0 12px;font-size:13px}
.qt:active{background:var(--g2)}
@keyframes kb{from{transform:scale(1.04) translate(0,0)}to{transform:scale(1.18) translate(-3%,-2%)}}
@keyframes kb2{from{transform:scale(1.18) translate(3%,1%)}to{transform:scale(1.04) translate(0,0)}}
.dirc .di .sbg{width:100%;height:100%;background:#f3f9fc}
.scn{width:100%;height:170px;margin:0 0 12px;pointer-events:none}.scn svg{width:100%!important;height:100%!important}
.scn.wide{height:180px}.scn.sm{width:112px;height:92px;margin:0;flex:none}
.hs{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 0 10px}.hs h2{margin:0}
.fam{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--ln);border-radius:20px;padding:10px 14px;margin-top:14px;box-shadow:var(--sh)}
.fam .scn{width:120px;height:110px;margin:0;flex:none}.fam p{margin:0;font-weight:700}
.msg{display:flex;gap:10px}
.ic{display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:50%;color:#fff}
.ic svg{width:25px;height:25px;fill:currentColor}.ic.wa{background:#25D366}.ic.tg{background:#26A5E4}
@media (prefers-reduced-motion:reduce){.qt .qi img{animation:none}}
"""
rep("</style>", CSS + "</style>")
EV = "<script>/* счётчик заходов на показ: без cookies и личных данных, случайная метка браузера (29.12.2026) */(function(){try{var h='';try{h=decodeURIComponent(decodeURIComponent(location.hash+location.search));}catch(e){h=location.hash+location.search;}var k='smd_vid',v=localStorage.getItem(k);if(!v){v=Math.random().toString(36).slice(2,12);localStorage.setItem(k,v);}var me=/942905889|862263148|89651430|66262770/.test(h)?1:0,t=/[?&#]s=ss|StartParam=ss/.test(h)?'ss':'-';new Image().src='https://cal.vseti-site.ru/smd-ev/a.gif?p=app&s='+(/tgWebApp/.test(h)?'tg':/WebAppData|WebAppPlatform/.test(h)?'max':'web')+'&t='+t+'&a='+me+'&v='+v+'&r='+Date.now();}catch(e){}})();</script>"
k = s.rindex('</body>')
s = s[:k] + EV + '\n' + s[k:]
open('index.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
