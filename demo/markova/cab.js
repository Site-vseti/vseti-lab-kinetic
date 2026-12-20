/* Вкладки хозяйки школы: «Клиент | Кабинет | Сообщения бота» — образец для показа Анне Марковой (по кабинету «Выписок ЕГРН»).
   Видны только аккаунтам из OWNERS (id из данных входа Telegram). Заявки, ученицы и переписка условные, хранятся в этом телефоне,
   сообщения никуда не уходят. */
(function(){
'use strict';
var OWNERS=[942905889,630357989]; /* Сергей; Анна Маркова @AnnaMarkovaEmbroidery (с 20.12) */
function tgUser(){
  try{
    var d=new URLSearchParams(location.hash.slice(1)).get('tgWebAppData');
    var u=d&&new URLSearchParams(d).get('user');
    return u?JSON.parse(u):null;
  }catch(e){return null;}
}
var U=tgUser(),MK=window.MK;
if(!MK||!U||OWNERS.indexOf(U.id)<0)return;
var esc=MK.esc,KEY='mk-cab-2'; /* новый ключ = показ с начала на всех телефонах */

var CRS={nv:'«Нить времени»',st:'«Строчевая вышивка»'};
var ST={new:['yel','Новая'],wait:['amb','Ждёт оплату'],late:['red','Просрочена 2-я часть'],free:['grn','Видео отправлено'],paid:['grn','Оплачено'],off:['gry','В архиве']};
var ORDER=['new','late','wait','free','paid','off'];
var COL=['#B0894A','#8A6A30','#a0705a','#7b8a6a','#6f7f95','#9a7aa0','#b07a5a','#6a8a88'];

function seed(){return {
 req:[
  {id:'r1',p:'olga',s:'new',k:'nv',tar:'«Хочу только вышивать»',sum:'29 990 ₽',at:'сегодня, 09:14',src:'Подбор курса в приложении: «Никогда не держала иголку» → «Освоить основу»',pay:'Спрашивает про рассрочку от школы: 50 % сейчас, 50 % через 2 недели'},
  {id:'r2',p:'kate',s:'new',what:'Мастер-класс «Снежинка», дистанционный',sum:'лист ожидания',at:'вчера, 12:10',src:'Кнопка «Хочу участвовать» в «Событиях»',pay:'Дата ещё не назначена — бот напишет ей, как только появится'},
  {id:'r3',p:'tanya',s:'late',k:'nv',tar:'«Хочу зарабатывать на вышивке»',sum:'39 990 ₽',part:'19 995 ₽',at:'5 дек',src:'Страница курса в приложении',pay:'50 % + 50 %: 19 995 ₽ оплачено 5 дек, вторая часть 19 995 ₽ — срок был 19 дек'},
  {id:'r4',p:'marina',s:'wait',k:'st',tar:'«Продвинутый»',sum:'38 900 ₽',at:'вчера, 18:05',src:'Страница курса в приложении',pay:'Рассрочка банка на 6 месяцев — ссылка на оплату ушла вчера в 18:20'},
  {id:'r5',p:'natasha',s:'free',what:'Бесплатное видео «Крестецкая строчка»',sum:'бесплатно',at:'вчера, 22:05',src:'Кнопка «Получить видео» в «Курсах»',pay:'Курс пока не выбрала'},
  {id:'r6',p:'yulia',s:'free',what:'Бесплатное видео «Мстёрская гладь»',sum:'бесплатно',at:'18 дек',src:'Кнопка «Получить видео» в «Курсах»',pay:'Курс пока не выбрала'},
  {id:'r7',p:'irina',s:'paid',k:'nv',tar:'«Хочу только вышивать»',sum:'29 990 ₽',at:'16 дек',src:'Подбор курса в приложении',pay:'Оплачено целиком 16 дек, доступ открыт'},
  {id:'r8',p:'sveta',s:'paid',k:'st',tar:'«Стандартный»',sum:'34 900 ₽',at:'14 дек',src:'Страница курса в приложении',pay:'Рассрочка банка на 12 месяцев одобрена 14 дек; рабочая тетрадь ушла СДЭКом 15 дек'},
  {id:'r9',p:'nastya',s:'off',k:'nv',tar:'«Хочу только вышивать»',sum:'29 990 ₽',at:'10 дек',src:'Страница курса в приложении',pay:'Передумала до весны, попросила напомнить в марте'}
 ],
 ppl:{
  olga:{n:'Ольга Сафонова',dt:'Ольге',c:'Тула'},kate:{n:'Екатерина Белова',dt:'Екатерине',c:'Москва'},tanya:{n:'Татьяна Воронина',dt:'Татьяне',c:'Самара'},
  marina:{n:'Марина Кудрявцева',dt:'Марине',c:'Екатеринбург'},natasha:{n:'Наталья Громова',dt:'Наталье',c:'Казань'},yulia:{n:'Юлия Захарова',dt:'Юлии',c:'Краснодар'},
  irina:{n:'Ирина Лебедева',dt:'Ирине',c:'Санкт-Петербург'},sveta:{n:'Светлана Морозова',dt:'Светлане',c:'Нижний Новгород'},nastya:{n:'Анастасия Соколова',dt:'Анастасии',c:'Воронеж'},
  lena:{n:'Елена Павлова',dt:'Елене',c:'Ярославль'},luda:{n:'Людмила Орлова',dt:'Людмиле',c:'Пермь'},vera:{n:'Вера Никитина',dt:'Вере',c:'Минск'}
 },
 stu:[
  {p:'irina',k:'nv',m:1,hw:'check',img:'i/g/nv-109682-s.webp',at:'сегодня, 08:31'},
  {p:'lena',k:'nv',m:4,hw:'check',img:'i/g/nv-a7d1a2-s.webp',at:'вчера, 20:44'},
  {p:'tanya',k:'nv',m:2,hw:'ok',at:'17 дек'},
  {p:'sveta',k:'st',m:1,hw:'none',at:'вчера'},
  {p:'luda',k:'st',m:5,hw:'ok',at:'18 дек'},
  {p:'vera',k:'nv',m:7,hw:'ok',at:'15 дек'}
 ],
 chat:{
  olga:{u:1,m:[
   {w:'bot',d:'Сегодня',at:'09:14',t:'Ольга, спасибо за заявку на курс «Нить времени»!\n\nАнна ответит вам лично сегодня. Пока можно посмотреть работы учениц этого курса.'},
   {w:'in',at:'09:16',t:'Здравствуйте! Я никогда не вышивала, мне 54 года. Не поздно начинать? И что нужно купить до первого урока?'}]},
  irina:{u:1,m:[
   {w:'bot',d:'16 декабря',at:'14:02',t:'Ирина, оплата получена — добро пожаловать в школу!\n\nПервый урок уже открыт.'},
   {w:'out',at:'14:30',t:'Ирина, рада вам! Начните с урока, как закреплять нитку без узелка, — это основа для всех швов.'},
   {w:'in',d:'Сегодня',at:'08:31',img:'i/g/nv-109682-s.webp',t:'Анна, отправляю задание первого модуля. Стебельчатый шов местами неровный — так можно оставить или лучше переделать?'}]},
  marina:{u:1,m:[
   {w:'bot',d:'Вчера',at:'18:20',t:'Марина, ваша ссылка на оплату курса «Строчевая вышивка» — 38 900 ₽.\n\nМожно оплатить сразу, в рассрочку банка 0 % на 3, 6 или 12 месяцев или 50 % сейчас и 50 % через 2 недели.'},
   {w:'in',at:'18:47',t:'Анна, добрый день! Банк одобрит рассрочку, если я работаю не официально? И успеет ли тетрадь до Екатеринбурга к Новому году?'}]},
  lena:{u:1,m:[
   {w:'in',d:'Вчера',at:'20:44',img:'i/g/nv-a7d1a2-s.webp',t:'Сдаю задание по глади. Воротничок вышила белой гладью, как вы показывали в уроке.'}]},
  kate:{u:0,m:[
   {w:'in',d:'Вчера',at:'12:10',t:'Здравствуйте! Мастер-класс «Снежинка» будет в записи? Я работаю до вечера.'},
   {w:'out',at:'13:02',t:'Екатерина, да, уроки будут в записи, смотреть можно в любое время. Записала вас — пришлю, как только всё будет готово.'},
   {w:'in',at:'13:05',t:'Спасибо большое! Жду.'}]},
  tanya:{u:0,m:[
   {w:'bot',d:'17 декабря',at:'10:00',t:'Татьяна, напоминаю: 19 декабря срок второй части оплаты курса «Нить времени» — 19 995 ₽.\n\nОплатить можно по кнопке ниже, это займёт минуту.'},
   {w:'bot',d:'19 декабря',at:'10:00',t:'Татьяна, сегодня срок второй части оплаты курса «Нить времени» — 19 995 ₽.\n\nОплатить можно по кнопке ниже, это займёт минуту.'}]},
  sveta:{u:0,m:[
   {w:'in',d:'15 декабря',at:'11:20',t:'Анна, а когда придёт рабочая тетрадь?'},
   {w:'out',at:'11:41',t:'Светлана, отправили сегодня СДЭКом, до Нижнего Новгорода обычно 3–4 дня. Номер для отслеживания пришлёт бот.'},
   {w:'in',at:'11:43',t:'Отлично, спасибо!'}]}
 },
 tpl:[
  {id:'start',n:'Приветствие',wh:'Человек впервые открыл бота',c:64,on:1,t:'Здравствуйте! Я помощник школы русской вышивки Анны Марковой.\n\nЗдесь можно посмотреть курсы и работы учениц, подобрать программу за 2 вопроса и получить бесплатный урок.',b:['Открыть приложение','Подобрать курс']},
  {id:'req',n:'Заявка принята',wh:'Сразу после записи на курс в приложении',c:23,on:1,t:'{имя}, спасибо за заявку на курс {курс}!\n\nАнна ответит вам лично сегодня. Пока можно посмотреть работы учениц этого курса.',b:['Работы учениц']},
  {id:'pay',n:'Ссылка на оплату',wh:'Когда вы нажимаете «Ссылка на оплату» в заявке',c:17,on:1,t:'{имя}, ваша ссылка на оплату курса {курс} — {сумма}.\n\nМожно оплатить сразу, в рассрочку банка 0 % на 3, 6 или 12 месяцев или 50 % сейчас и 50 % через 2 недели.',b:['Оплатить','Рассрочка 0 %']},
  {id:'paid',n:'Доступ открыт',wh:'Сразу после оплаты',c:12,on:1,t:'{имя}, оплата получена — добро пожаловать в школу!\n\nПервый урок уже открыт. Если в тарифе есть рабочая тетрадь, отправим её СДЭКом в течение дня, номер для отслеживания пришлю сюда.',b:['Первый урок','Чат участниц']},
  {id:'part2',n:'Вторая часть оплаты',wh:'За 2 дня до срока и в день срока',c:6,on:1,t:'{имя}, напоминаю: {дата} срок второй части оплаты курса {курс} — {сумма}.\n\nОплатить можно по кнопке ниже, это займёт минуту.',b:['Оплатить']},
  {id:'free',n:'Бесплатное видео',wh:'Когда просят видео о методе',c:38,on:1,t:'{имя}, вот обещанное видео о технике {техника}.\n\nПосмотрите, попробуйте первые стежки и напишите, как получилось — Анна отвечает лично.',b:['Смотреть видео']},
  {id:'back',n:'Подобрать курс после видео',wh:'Через 3 дня после бесплатного видео, если курс не выбран',c:14,on:1,t:'{имя}, как вам видео о методе? Если хочется продолжить, подберу курс под ваш опыт — всего 2 вопроса.',b:['Подобрать курс']},
  {id:'hw',n:'Задание принято',wh:'Когда вы принимаете задание ученицы',c:29,on:1,t:'{имя}, Анна проверила ваше задание по модулю «{модуль}» — принято!\n\nСледующий модуль уже открыт.',b:['Следующий урок']},
  {id:'mk',n:'Напоминание о мастер-классе',wh:'За день до мастер-класса — включится, когда будет дата',c:0,on:0,t:'{имя}, завтра мастер-класс «Снежинка». Подготовьте ткань, нитки и пяльцы — ссылку пришлю за час до начала.',b:['Добавить в календарь']}
 ]
};}

var D;
try{D=JSON.parse(localStorage.getItem(KEY));}catch(e){}
if(!D||!D.req)D=seed();
function save(){try{localStorage.setItem(KEY,JSON.stringify(D));}catch(e){}}

/* ---- разметка ---- */
var col=document.querySelector('.col'),hdr=document.querySelector('.top'),app=document.getElementById('app');
var adm=document.createElement('div');adm.className='adm';
adm.innerHTML='<div class="adm-sw"><button data-cm="client">Клиент</button><button data-cm="cab">Кабинет<b class="cnt" id="k-cnt"></b></button><button data-cm="msgs">Сообщения бота</button></div>';
col.insertBefore(adm,hdr);
var cab=document.createElement('section');cab.id='cab';
app.parentNode.insertBefore(cab,app.nextSibling);
var toastEl=document.createElement('div');toastEl.className='ktoast';document.body.appendChild(toastEl);
document.body.classList.add('own');

var mode='client',view='cab',sub='req',openId=null,editId=null,toastT;
function say(ok,t){toast(ok?t:'Бот промолчал: это сообщение выключено в «Сообщениях бота»');}
function toast(t){toastEl.textContent=t;toastEl.classList.add('on');clearTimeout(toastT);toastT=setTimeout(function(){toastEl.classList.remove('on');},2600);}
function first(p){return D.ppl[p].n.split(' ')[0];}
function dat(p){return D.ppl[p].dt||first(p);}
function ini(p){return D.ppl[p].n.split(' ').map(function(x){return x[0];}).join('').slice(0,2);}
function colr(p){var h=0;for(var i=0;i<p.length;i++)h=(h*31+p.charCodeAt(i))%997;return COL[h%COL.length];}
function av(p){return '<span class="av" style="background:'+colr(p)+'">'+esc(ini(p))+'</span>';}
function now(){var d=new Date();return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2);}
function what(r){return r.what||('Курс '+CRS[r.k]+', тариф '+r.tar);}
function modsOf(k){return MK.mods[k];}
function modName(k,m){var l=modsOf(k);return l[Math.min(m,l.length)-1][1];}
function tplById(id){for(var i=0;i<D.tpl.length;i++)if(D.tpl[i].id===id)return D.tpl[i];}
function fill(t,v){return t.replace(/\{(имя|курс|сумма|дата|техника|модуль)\}/g,function(a,k){return v[k]!=null?v[k]:a;});}
function chatOf(p){return D.chat[p]||(D.chat[p]={u:0,m:[]});}
function push(p,msg){var c=chatOf(p),day=null;for(var i=c.m.length-1;i>=0;i--)if(c.m[i].d){day=c.m[i].d;break;}if(day!=='Сегодня')msg.d='Сегодня';c.m.push(msg);c.ts=Date.now();}
function botSay(p,id,v){
  var t=tplById(id);if(!t||!t.on)return false;
  v=v||{};v['имя']=first(p);
  push(p,{w:'bot',at:now(),t:fill(t.t,v)});t.c++;return true;
}
function counts(){
  var n={new:0,pay:0,un:0,hw:0};
  D.req.forEach(function(r){if(r.s==='new')n.new++;if(r.s==='wait'||r.s==='late')n.pay++;});
  Object.keys(D.chat).forEach(function(p){if(D.chat[p].u)n.un++;});
  D.stu.forEach(function(s){if(s.hw==='check')n.hw++;});
  return n;
}
function cnt(n){return n?'<b class="cnt">'+n+'</b>':'';}

/* ---- экраны ---- */
function vCab(){
  var n=counts();
  function tile(v,t,go){return '<button class="ktile'+(v?'':' z')+'" data-ksub="'+go+'"><b>'+v+'</b><span>'+t+'</span></button>';}
  var h='<h1 class="cab-h">Кабинет</h1><span class="cab-note">Показ: заявки, ученицы и переписка условные, сообщения никуда не уходят</span>'+
   '<div class="ktiles">'+tile(n.new,'новые заявки','req')+tile(n.un,'вопросы без ответа','chat')+tile(n.pay,'ждут оплату','req')+tile(n.hw,'задания на проверке','stu')+'</div>'+
   '<div class="ktabs">'+
    '<button data-ksub="req"'+(sub==='req'?' class="on"':'')+'>Заявки'+cnt(n.new)+'</button>'+
    '<button data-ksub="chat"'+(sub==='chat'?' class="on"':'')+'>Вопросы'+cnt(n.un)+'</button>'+
    '<button data-ksub="stu"'+(sub==='stu'?' class="on"':'')+'>Ученицы'+cnt(n.hw)+'</button>'+
   '</div>';
  if(sub==='req')h+=vReq();else if(sub==='chat')h+=vChats();else h+=vStu();
  return h+'<div class="kfoot"><button data-kreset="1">Вернуть показ к началу</button></div>';
}
function vReq(){
  var list=D.req.slice().sort(function(a,b){return ORDER.indexOf(a.s)-ORDER.indexOf(b.s);});
  return list.map(function(r){
    var s=ST[r.s],p=D.ppl[r.p],a=[];
    if(r.s==='new'){a.push(['chat','Написать']);if(r.k)a.push(['pay','Ссылка на оплату','go']);a.push(['off','В архив']);}
    else if(r.s==='wait'){a.push(['chat','Написать']);a.push(['paid','Оплата пришла','go']);}
    else if(r.s==='late'){a.push(['remind','Напомнить','gold']);a.push(['paid','Оплата пришла','go']);a.push(['chat','Написать']);}
    else if(r.s==='free'){a.push(['chat','Написать']);a.push(['offer','Предложить курс','gold']);}
    else if(r.s==='paid'){a.push(['chat','Написать']);}
    else a.push(['back','Вернуть в работу']);
    return '<div class="rq t-'+s[0]+(openId===r.id?' open':'')+'" data-kopen="'+r.id+'">'+
     '<div class="rt"><b>'+esc(p.n)+'</b><span class="bdg '+s[0]+'">'+s[1]+'</span><i class="chev">›</i></div>'+
     '<p class="rl">'+esc(r.what||CRS[r.k])+' · '+esc(r.sum)+' · '+esc(r.at)+'</p>'+
     '<div class="more">'+
      '<p class="kv"><i>Что</i>'+esc(what(r))+'</p>'+
      '<p class="kv"><i>Оплата</i>'+esc(r.pay)+'</p>'+
      '<p class="kv"><i>Откуда</i>'+esc(r.src)+'</p>'+
      '<p class="kv"><i>Город</i>'+esc(p.c)+'</p>'+
      '<div class="acts">'+a.map(function(x){return '<button class="act'+(x[2]?' '+x[2]:'')+'" data-kact="'+x[0]+'" data-kid="'+r.id+'">'+x[1]+'</button>';}).join('')+'</div>'+
     '</div></div>';
  }).join('');
}
function lastOf(c){return c.m[c.m.length-1];}
function vChats(){
  var ps=Object.keys(D.chat).filter(function(p){return D.chat[p].m.length;});
  ps.sort(function(a,b){return (D.chat[b].u?1:0)-(D.chat[a].u?1:0)||(D.chat[b].ts||0)-(D.chat[a].ts||0);});
  if(!ps.length)return '<p class="empty">Пока никто не писал</p>';
  return ps.map(function(p){
    var c=D.chat[p],l=lastOf(c),pre=(l.w==='out'?'Вы: ':l.w==='bot'?'Бот: ':'')+(l.img&&l.w==='in'?'Фото · ':'')+l.t.replace(/\s+/g,' ');
    var day=null;for(var i=c.m.length-1;i>=0;i--)if(c.m[i].d){day=c.m[i].d;break;}
    var when=(day==='Сегодня'?'':(day==='Вчера'?'вчера ':(day?day.replace(/ декабря/,' дек')+' ':'')))+l.at;
    return '<button class="th'+(c.u?' un':'')+'" data-kconv="'+p+'">'+av(p)+'<span class="tn"><b>'+esc(D.ppl[p].n)+'</b><span>'+esc(pre)+'</span></span><span class="tm">'+esc(when)+cnt(c.u)+'</span></button>';
  }).join('');
}
function vStu(){
  var list=D.stu.slice().sort(function(a,b){return (b.hw==='check')-(a.hw==='check');});
  return list.map(function(s){
    var L=modsOf(s.k).length,pc=Math.round((s.hw==='ok'&&s.m===L?L:s.m-1)/L*100),p=D.ppl[s.p];
    var hw=s.hw==='check'?'<div class="hw"><img src="'+s.img+'" alt=""><span><b>Задание на проверке</b><br>Модуль '+s.m+' · прислала '+esc(s.at)+'</span></div>':'';
    var badge=s.hw==='check'?'<span class="bdg yel">Проверить</span>':(s.hw==='ok'&&s.m===L?'<span class="bdg grn">Курс пройден</span>':'<span class="bdg">Модуль '+s.m+' из '+L+'</span>');
    var acts=s.hw==='check'?'<button class="act go" data-kacc="'+s.p+'">Принять задание</button><button class="act" data-kfix="'+s.p+'">На доработку</button>':'<button class="act" data-kconv="'+s.p+'">Написать</button>';
    return '<div class="stu"><div class="rt">'+av(s.p)+'<b>'+esc(p.n)+'</b>'+badge+'</div>'+
     '<p class="rl">'+esc(CRS[s.k])+' · '+esc(p.c)+'</p>'+
     '<div class="prg"><i style="width:'+pc+'%"></i></div>'+
     '<p class="rl">Сейчас: модуль '+s.m+' — '+esc(modName(s.k,s.m))+'</p>'+hw+
     '<div class="acts">'+acts+'</div></div>';
  }).join('');
}
var QR=[
 ['Не поздно','Начать никогда не поздно: многие ученицы впервые взяли иголку на курсе. Все швы я показываю крупным планом, по шагам.'],
 ['Материалы','Для старта нужны льняная ткань, нитки мулине, игла с широким ушком и пяльцы. Полный список есть в первом уроке.'],
 ['Рассрочка','Есть рассрочка банка 0 % на 3, 6 или 12 месяцев и рассрочка от школы: 50 % сейчас и 50 % через 2 недели.'],
 ['Тетрадь','Рабочую тетрадь отправляем СДЭКом в день оплаты, по России она идёт 3–7 дней.'],
 ['Задание','Задание принято, очень аккуратно! Можно переходить к следующему модулю.']
];
function vConv(p){
  var c=chatOf(p),pp=D.ppl[p],info='';
  D.stu.forEach(function(s){if(s.p===p)info=CRS[s.k]+' · модуль '+s.m;});
  if(!info)D.req.forEach(function(r){if(r.p===p)info='Заявка: '+(r.what||CRS[r.k]);});
  var h='<button class="back2" data-kback="1">‹ Вопросы</button>'+
   '<div class="cvh">'+av(p)+'<div><b>'+esc(pp.n)+'</b><span>'+esc(info)+' · '+esc(pp.c)+'</span></div></div><div class="cv">';
  c.m.forEach(function(m){
    if(m.d)h+='<span class="day">'+esc(m.d)+'</span>';
    h+='<div class="mg '+m.w+'">'+(m.w==='bot'?'<span class="who">Бот школы</span>':'')+(m.img?'<img src="'+m.img+'" alt="">':'')+esc(m.t)+'<span class="mt">'+esc(m.at)+(m.w==='out'?' ✓✓':'')+'</span></div>';
  });
  return h+'</div><div class="cvb"><div class="qr">'+QR.map(function(q,i){return '<button data-kqr="'+i+'">'+q[0]+'</button>';}).join('')+'</div>'+
   '<div class="row"><textarea id="k-txt" rows="2" placeholder="Ответ '+esc(dat(p))+' — придёт от бота школы"></textarea>'+
   '<button class="snd" data-ksend="'+p+'" aria-label="Отправить"><svg viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6"/></svg></button></div></div>';
}
function hl(t){return esc(t).replace(/\{(имя|курс|сумма|дата|техника|модуль)\}/g,'<u>$1</u>');}
function vMsgs(){
  return '<h1 class="cab-h">Сообщения бота</h1><span class="cab-note">Что бот пишет ученицам сам. Выделенное бот подставляет: имя, курс, сумму</span>'+
  D.tpl.map(function(t){
    var body=editId===t.id?
      '<textarea id="k-tpl">'+esc(t.t)+'</textarea><div class="acts"><button class="act" data-kedit="">Отмена</button><button class="act go" data-ksave="'+t.id+'">Сохранить</button></div>':
      '<div class="bub">'+hl(t.t)+'</div>'+(t.b.length?'<div class="kb">'+t.b.map(function(b){return '<span>'+esc(b)+'</span>';}).join('')+'</div>':'')+
      '<div class="ft"><span>'+(t.c?'За 30 дней: '+t.c:'Ещё не отправлялось')+'</span><button class="act" data-kedit="'+t.id+'">Изменить текст</button></div>';
    return '<div class="tpl'+(t.on?'':' offc')+'"><div class="rt"><b>'+esc(t.n)+'</b><button class="swt'+(t.on?' on':'')+'" data-ktog="'+t.id+'" aria-label="Включить или выключить"></button></div><p class="wh">'+esc(t.wh)+'</p>'+body+'</div>';
  }).join('');
}

function updAdm(){
  var n=counts(),k=n.new+n.un,e=document.getElementById('k-cnt');
  e.textContent=k;e.style.display=k?'':'none';
  Array.prototype.forEach.call(adm.querySelectorAll('[data-cm]'),function(b){b.classList.toggle('on',b.getAttribute('data-cm')===mode);});
}
function backBtn(on){if(MK.inTG)MK.tgPost('web_app_setup_back_button',{is_visible:on});}
function draw(keep){
  var y=window.scrollY;
  if(mode==='msgs')cab.innerHTML=vMsgs();
  else if(view.indexOf('conv:')===0)cab.innerHTML=vConv(view.slice(5));
  else cab.innerHTML=vCab();
  updAdm();
  if(keep)window.scrollTo(0,y);
  backBtn(mode!=='client'&&view.indexOf('conv:')===0);
}
function setMode(m){
  mode=m;document.body.classList.toggle('adm-on',m!=='client');
  if(m==='client'){MK.syncBack();updAdm();}
  else{if(m==='cab')view='cab';editId=null;draw();}
  window.scrollTo(0,0);
}
function openConv(p){
  view='conv:'+p;chatOf(p).u=0;save();draw();
  setTimeout(function(){window.scrollTo(0,document.body.scrollHeight);},30);
}
function setReq(r,s){r.s=s;save();}

cab.addEventListener('click',function(e){
  var t=e.target.closest('[data-ksub],[data-kopen],[data-kact],[data-kconv],[data-kback],[data-kqr],[data-ksend],[data-kacc],[data-kfix],[data-kedit],[data-ksave],[data-ktog],[data-kreset]');
  if(!t)return;
  MK.haptic();
  var a;
  if(t.hasAttribute('data-ksub')){sub=t.getAttribute('data-ksub');openId=null;draw(true);return;}
  if(t.hasAttribute('data-kact')){
    var r=null,id=t.getAttribute('data-kid');D.req.forEach(function(x){if(x.id===id)r=x;});a=t.getAttribute('data-kact');
    var v={'курс':r.k?CRS[r.k]:'','сумма':r.sum};
    if(a==='chat'){openConv(r.p);return;}
    if(a==='pay'){say(botSay(r.p,'pay',v),'Бот отправил '+dat(r.p)+' ссылку на оплату');r.pay='Ссылка на оплату ушла сегодня в '+now();setReq(r,'wait');}
    else if(a==='paid'){var ok=botSay(r.p,'paid',v);r.pay='Оплачено, доступ открыт сегодня в '+now();setReq(r,'paid');
      var has=false;D.stu.forEach(function(s){if(s.p===r.p)has=true;});
      if(!has&&r.k)D.stu.unshift({p:r.p,k:r.k,m:1,hw:'none',at:'сегодня'});save();
      say(ok,'Доступ открыт, бот написал '+dat(r.p));}
    else if(a==='remind'){v['сумма']=r.part||r.sum;v['дата']='сегодня';say(botSay(r.p,'part2',v),'Бот напомнил '+dat(r.p)+' об оплате');save();}
    else if(a==='offer'){say(botSay(r.p,'back',v),'Бот предложил '+dat(r.p)+' подобрать курс');save();}
    else if(a==='off'){setReq(r,'off');toast('Заявка в архиве');}
    else if(a==='back'){setReq(r,'new');toast('Заявка снова в работе');}
    draw(true);return;
  }
  if(t.hasAttribute('data-kopen')){var o=t.getAttribute('data-kopen');openId=openId===o?null:o;draw(true);return;}
  if(t.hasAttribute('data-kconv')){openConv(t.getAttribute('data-kconv'));return;}
  if(t.hasAttribute('data-kback')){view='cab';sub='chat';draw();window.scrollTo(0,0);return;}
  if(t.hasAttribute('data-kqr')){var ta=document.getElementById('k-txt');ta.value=QR[+t.getAttribute('data-kqr')][1];ta.focus();return;}
  if(t.hasAttribute('data-ksend')){
    var p=t.getAttribute('data-ksend'),tx=document.getElementById('k-txt').value.trim();
    if(!tx){document.getElementById('k-txt').focus();return;}
    push(p,{w:'out',at:now(),t:tx});var c=chatOf(p);c.u=0;c.ts=Date.now();save();draw();
    window.scrollTo(0,document.body.scrollHeight);toast('Отправлено '+dat(p));return;
  }
  if(t.hasAttribute('data-kacc')||t.hasAttribute('data-kfix')){
    var q=t.getAttribute('data-kacc')||t.getAttribute('data-kfix'),st=null;D.stu.forEach(function(s){if(s.p===q)st=s;});
    if(t.hasAttribute('data-kfix')){openConv(q);var ta2=document.getElementById('k-txt');ta2.value='По заданию модуля '+st.m+': ';ta2.focus();return;}
    var ok2=botSay(q,'hw',{'модуль':modName(st.k,st.m)});chatOf(q).u=0;
    var L=modsOf(st.k).length,fin=st.m>=L;st.hw='ok';if(!fin)st.m++;save();say(ok2,fin?'Задание принято, бот написал '+dat(q):'Задание принято, бот открыл '+dat(q)+' следующий модуль');draw(true);return;
  }
  if(t.hasAttribute('data-kedit')){editId=t.getAttribute('data-kedit')||null;draw(true);if(editId){var te=document.getElementById('k-tpl');te.focus();}return;}
  if(t.hasAttribute('data-ksave')){var tp=tplById(t.getAttribute('data-ksave'));tp.t=document.getElementById('k-tpl').value.trim()||tp.t;editId=null;save();draw(true);toast('Сохранено, бот будет писать так');return;}
  if(t.hasAttribute('data-ktog')){var tg=tplById(t.getAttribute('data-ktog'));tg.on=tg.on?0:1;save();draw(true);toast(tg.on?'Включено':'Выключено: бот это не шлёт');return;}
  if(t.hasAttribute('data-kreset')){
    if(!t.classList.contains('sure')){t.classList.add('sure');t.textContent='Точно? Нажмите ещё раз — всё вернётся как было';setTimeout(function(){if(t.isConnected){t.classList.remove('sure');t.textContent='Вернуть показ к началу';}},4000);return;}
    D=seed();save();openId=null;sub='req';view='cab';draw();window.scrollTo(0,0);toast('Показ вернулся к началу');return;}
});
adm.addEventListener('click',function(e){var b=e.target.closest('[data-cm]');if(!b)return;MK.haptic();setMode(b.getAttribute('data-cm'));});

window.CAB={back:function(){
  if(mode==='client')return false;
  if(view.indexOf('conv:')===0){view='cab';sub='chat';draw();window.scrollTo(0,0);}
  return true;
}};
setMode('client');
})();
