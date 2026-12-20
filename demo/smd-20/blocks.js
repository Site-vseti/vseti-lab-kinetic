/* Magic UI (21st.dev, MIT): Word Rotate и Number Ticker — перенесены на чистый JS */
(function(){
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('[data-words]').forEach(function(el){
  var w=el.getAttribute('data-words').split('|'),i=0;if(still)return;
  setInterval(function(){el.classList.add('out');setTimeout(function(){i=(i+1)%w.length;el.textContent=w[i];el.classList.remove('out');el.classList.add('in');
    requestAnimationFrame(function(){requestAnimationFrame(function(){el.classList.remove('in');});});},350);},2200);
});
function tick(el){var to=+el.getAttribute('data-to'),d=1600,t0=null,sp=el.getAttribute('data-sp')||'';
  function f(t){if(!t0)t0=t;var p=Math.min(1,(t-t0)/d),e=1-Math.pow(1-p,4),v=Math.round(to*e);el.textContent=v.toLocaleString('ru-RU').replace(/\s/g,sp||' ');if(p<1)requestAnimationFrame(f);}
  requestAnimationFrame(f);}
var els=document.querySelectorAll('[data-to]');
if(still||!('IntersectionObserver' in window)){els.forEach(function(el){el.textContent=(+el.getAttribute('data-to')).toLocaleString('ru-RU');});return;}
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){tick(e.target);io.unobserve(e.target);}});});
els.forEach(function(el){el.textContent='0';io.observe(el);});
})();
