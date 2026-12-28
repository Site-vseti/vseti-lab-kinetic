/* Forma Verde: мост к мессенджеру — один для магазина и «Моих цветов» (28.12.2026).
   Telegram: без скрипта telegram.org, события напрямую. MAX: адрес приходит с #WebAppData=…, берём мост st.max.ru.
   В обычном браузере всё молчит. MSG — слово для текстов: «в Telegram» / «в MAX». */
var H=location.hash||'';
var inTG=/tgWebApp(Data|Platform|Version)=/.test(H)||!!window.TelegramWebviewProxy;
var inMX=!inTG&&/(^|[#&])WebAppData=/.test(H),MX=null,mxBack=false;
var MSG=inMX?'в MAX':'в Telegram',BOTNAME='formaverde_shop_bot';
function tgPost(t,d){if(!inTG)return false;d=d||{};try{
 if(window.TelegramWebviewProxy&&window.TelegramWebviewProxy.postEvent){window.TelegramWebviewProxy.postEvent(t,JSON.stringify(d));return true;}
 if(window.external&&'notify' in window.external){window.external.notify(JSON.stringify({eventType:t,eventData:d}));return true;}
 if(window.parent&&window.parent!==window){window.parent.postMessage(JSON.stringify({eventType:t,eventData:d}),'*');return true;}
}catch(e){}return false;}
var tgHandlers={};
function tgEvent(t,d){(tgHandlers[t]||[]).forEach(function(f){try{f(d)}catch(e){}});}
window.Telegram=window.Telegram||{};window.Telegram.WebView={receiveEvent:tgEvent};
window.addEventListener('message',function(e){try{var m=typeof e.data==='string'?JSON.parse(e.data):e.data;if(m&&m.eventType)tgEvent(m.eventType,m.eventData);}catch(x){}});
/* кнопка «назад» мессенджера */
function backBtn(on){tgPost('web_app_setup_back_button',{is_visible:!!on});mxBack=!!on;if(MX&&MX.BackButton)try{on?MX.BackButton.show():MX.BackButton.hide();}catch(e){}}
function onBack(f){(tgHandlers.back_button_pressed=tgHandlers.back_button_pressed||[]).push(f);}
function hap(kind){if(inTG){if(kind==='ok')tgPost('web_app_trigger_haptic_feedback',{type:'notification',notification_type:'success'});else tgPost('web_app_trigger_haptic_feedback',{type:'impact',impact_style:'light'});}
 else if(MX&&MX.HapticFeedback)try{kind==='ok'?MX.HapticFeedback.notificationOccurred('success'):MX.HapticFeedback.impactOccurred('light');}catch(e){}}
function openExt(u){if(tgPost('web_app_open_link',{url:u}))return;if(MX&&MX.openLink)try{MX.openLink(u);return;}catch(e){}window.open(u,'_blank');}
/* бот магазина: пока только в Telegram; в MAX — после подключения своего бота, поэтому честно говорим об этом */
function openBot(start){var path='/'+BOTNAME+'?start='+start;if(inMX)return false;if(!tgPost('web_app_open_tg_link',{path_full:path}))window.open('https://t.me'+path,'_blank');return true;}
var tgUser=null,launch={};
(function(){try{var h=new URLSearchParams(H.replace(/^#/,'')),q=new URLSearchParams(location.search);
 var data=new URLSearchParams(h.get('tgWebAppData')||h.get('WebAppData')||'');
 launch={start:q.get('home')?'':q.get('tgWebAppStartParam')||q.get('startapp')||h.get('tgWebAppStartParam')||(inTG?data.get('start_param'):'')||(q.get('care')?'care_'+q.get('care'):q.get('p')?'p_'+q.get('p'):'')||''};
 var u=data.get('user');if(u)tgUser=JSON.parse(u);}catch(e){}})();
/* вид хозяйки: в Telegram — по аккаунту Сергея и Марии, в MAX и в браузере — по ссылке с adm */
var isAdm=/[?&]adm=1/.test(location.search)||launch.start==='adm'||(inTG&&tgUser&&[942905889,1754992654].indexOf(tgUser.id)>=0);
if(inTG){tgPost('web_app_ready');tgPost('web_app_expand');tgPost('web_app_set_header_color',{color:'#1f3f2e'});tgPost('web_app_set_background_color',{color:'#f4f1ea'});tgPost('web_app_set_bottom_bar_color',{color:'#ffffff'});tgPost('web_app_setup_swipe_behavior',{allow_vertical_swipe:false});}
if(inMX){(function(){var s=document.createElement('script');s.src='https://st.max.ru/js/max-web-app.js';s.onload=function(){try{MX=window.WebApp;MX.ready();
 if(MX.BackButton)MX.BackButton.onClick(function(){tgEvent('back_button_pressed');});backBtn(mxBack);}catch(e){}};document.head.appendChild(s);})();}
/* переход между страницами приложения: данные мессенджера живут в хвосте адреса — несём его с собой */
function goPage(u){location.href=u+(inTG||inMX?H:'');}
