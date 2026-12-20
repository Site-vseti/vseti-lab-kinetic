# Витрина готовых анимаций для заднего фона «СМД+»: каждая — фоном первого экрана клиники. Источник и лицензия — у номера.
import json, sys
SEL = json.load(open(sys.argv[1], encoding='utf-8'))  # [{k:'lottie'|'vanta', ...}]
OUT = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
TITLE = sys.argv[3] if len(sys.argv) > 3 else '«СМД+»: анимации для заднего фона'
INTRO = sys.argv[4] if len(sys.argv) > 4 else 'Готовые анимации, не нарисованные нами: каждая показана фоном первого экрана клиники. Под номером — откуда она и можно ли её на коммерческом сайте. Двигается только тот экран, что на виду; если в телефоне включено «уменьшить движение» или нажата кнопка ниже — неподвижный кадр. На сайт ставится одна выбранная анимация: её файл (размер указан у номера) и проигрыватель грузятся после страницы.'
LIC_L = 'LottieFiles{a} — Lottie Simple License: бесплатно, можно на коммерческом сайте'
LIC_V = 'Vanta.js (эффект {e}) — лицензия MIT: бесплатно, можно на коммерческом сайте'
items = ''
for i, a in enumerate(SEL, 1):
    if a['k'] == 'lottie':
        lic = LIC_L.format(a=(', автор ' + a['author']) if a['author'].isalpha() else '') + '. Файл %d КБ, проигрыватель 237 КБ' % a['kb']; src = a['url']
        bg = f'<div class="bg lt" data-l="l/{a["file"]}" data-fit="{a.get("fit", "cover")}" style="opacity:{a.get("op", 1)};{a.get("pos", "")}"></div>'
    else:
        lic = LIC_V.format(e=a['effect'].upper()) + '. Нужна библиотека three.js — около 600 КБ (сжатой около 150 КБ), тяжелее лотти'; src = 'https://www.vantajs.com/?effect=' + a['effect']
        bg = f'<div class="bg vt" data-v="{a["effect"]}" data-o=\'{json.dumps(a["opts"])}\'></div>'
    items += f'''<article class="it" id="a{i}"><div class="nm"><b>{i}</b><div><h2>{a["t"]}</h2><p>{a["line"]}</p></div></div>
<section class="hero {a.get("theme", "lt")}" style="background:{a["bgc"]}">{bg}<div class="in"><span class="lg">СМД+</span>
<h3>Стоматология и&nbsp;медицинская диагностика</h3><p>Лечение зубов, имплантация, УЗИ, анализы и урология. Ежедневно <span class="nw">9:00–21:00</span>, м.&nbsp;«Пионерская».</p>
<a href="#" class="go">Записаться онлайн</a></div></section>
<p class="lic">{lic}. <a href="{src}" target="_blank" rel="noopener">Источник ↗</a></p></article>'''
html = '''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex,nofollow">
<title>''' + TITLE + '''</title><link rel="stylesheet" href="../smd-20/b.css?v=1"><style>
body{background:#e9eef2;color:#16242d;font-family:Manrope}
.tp{max-width:760px;margin:0 auto;padding:22px 16px 6px}.tools{margin-top:12px}.tools button{border:0;border-radius:30px;background:#16242d;color:#fff;font:700 14px Manrope;padding:11px 18px;cursor:pointer}.tools button[aria-pressed=true]{background:#41A0DA}.tp h1{font:800 26px/1.15 Manrope}.tp p{color:#51636f;font-size:14.5px;margin-top:8px}
.it{max-width:760px;margin:0 auto;padding:18px 16px 6px}
.nm{display:flex;gap:12px;align-items:flex-start;margin-bottom:10px}.nm b{flex:none;width:44px;height:44px;border-radius:14px;background:#16242d;color:#fff;display:flex;align-items:center;justify-content:center;font:800 18px Unbounded}
.nm h2{font:800 17px/1.2 Manrope}.nm p{font-size:13.5px;color:#51636f;margin-top:3px;line-height:1.35}
.hero{position:relative;overflow:hidden;border-radius:22px;min-height:560px;display:flex;align-items:flex-end;box-shadow:0 10px 30px rgba(20,40,60,.14)}
.bg{position:absolute;inset:0;pointer-events:none}.bg svg{width:100%!important;height:100%!important}
.in{position:relative;padding:24px 20px 26px;width:100%}
.lg{font:800 20px Unbounded;letter-spacing:-.01em}
.hero h3{font:800 30px/1.1 Manrope;margin:12px 0 10px;max-width:520px}.hero p{font-size:15px;max-width:460px;margin-bottom:18px}
.go{display:inline-block;text-decoration:none;font-weight:800;border-radius:14px;padding:15px 22px}
.lt{color:#122634}.lt .lg{color:#41A0DA}.lt p{color:#3e5260}.lt .go{background:#41A0DA;color:#fff;box-shadow:0 8px 20px rgba(65,160,218,.35)}
.dk{color:#fff}.dk .lg{color:#8fd6ff}.dk p{color:#cfe0ea}.dk .go{background:#fff;color:#123}
.in:before{content:"";position:absolute;inset:-40px 0 0;z-index:-1}.lt .in:before{background:linear-gradient(rgba(255,255,255,0),rgba(255,255,255,.94) 34%)}.dk .in:before{background:linear-gradient(rgba(6,20,32,0),rgba(6,20,32,.9) 34%)}
.lic{font-size:12.5px;color:#55707a;padding:9px 4px 0;line-height:1.4}.lic a{color:#2a7fb8;font-weight:700}
.ft{text-align:center;font-size:12.5px;color:#6b7c88;padding:22px 16px 34px}
</style></head><body><header class="tp"><h1>''' + TITLE + '''</h1>
<p>''' + INTRO + '''</p><div class="tools"><button id="still" aria-pressed="false">Без движения</button></div></header>''' + items + '''<p class="ft">Показ от веб-агентства «Всети» · <a href="https://vseti-site.ru/">vseti-site.ru</a></p>
<script src="lottie_svg.min.js"></script><script>
(function(){
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,still=RM,live=new Map(),vis=new Set(),three=null;
function loadThree(cb){if(window.THREE)return cb();if(three){three.push(cb);return;}three=[cb];var s=document.createElement('script');s.src='three.r134.min.js';s.onload=function(){three.forEach(function(f){f();});};document.head.appendChild(s);}
function vantaLib(n,cb){if(window.VANTA&&window.VANTA[n.toUpperCase()])return cb();var s=document.createElement('script');s.src='vanta.'+n+'.min.js';s.onload=cb;document.head.appendChild(s);}
function freeze(a){a.goToAndStop(Math.floor(a.totalFrames*.35),true);}
function start(el){
  if(el.classList.contains('lt')){
    var a=live.get(el);
    if(!a){a=lottie.loadAnimation({container:el,renderer:'svg',loop:true,autoplay:false,path:el.getAttribute('data-l'),
      rendererSettings:{preserveAspectRatio:el.getAttribute('data-fit')==='contain'?'xMidYMid meet':'xMidYMid slice',progressiveLoad:true}});
      a.addEventListener('DOMLoaded',function(){if(still||!vis.has(el))freeze(a);else a.play();});live.set(el,a);}
    else if(a.isLoaded){still?freeze(a):a.play();}
  }else if(!still&&!live.get(el)){
    var n=el.getAttribute('data-v');
    loadThree(function(){vantaLib(n,function(){if(still||!vis.has(el)||live.get(el))return;var o=JSON.parse(el.getAttribute('data-o'));o.el=el;o.mouseControls=true;o.touchControls=false;o.gyroControls=false;o.scale=1;o.scaleMobile=1;
      live.set(el,window.VANTA[n.toUpperCase()](o));});});
  }
}
function stop(el){var a=live.get(el);if(!a)return;if(el.classList.contains('lt'))a.pause();else{a.destroy();live.delete(el);}}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){vis.add(e.target);start(e.target);}else{vis.delete(e.target);stop(e.target);}});},{rootMargin:'120px 0px'});
document.querySelectorAll('.bg').forEach(function(el){io.observe(el);});
var b=document.getElementById('still');b.setAttribute('aria-pressed',still);
b.addEventListener('click',function(){still=!still;b.setAttribute('aria-pressed',still);
  live.forEach(function(a,el){if(el.classList.contains('lt')){if(still)freeze(a);else if(vis.has(el))a.play();}else if(still){a.destroy();live.delete(el);}});
  if(!still)vis.forEach(function(el){start(el);});});
})();
</script></body></html>'''
open(OUT, 'w', encoding='utf-8').write(html)
print('ok', len(SEL))
