# Собирает 20 вариантов первого экрана «СМД+» (v01..v20.html) и витрину index.html. Тексты и фото — с сайта клиники.
A = '../smd-site/assets/'
PH, PH2, TEL = '+7&nbsp;(812)&nbsp;250-54-25', '+7&nbsp;(969)&nbsp;204-16-39', 'tel:+78122505425'
HRS = 'ежедневно <span class="nw">9:00–21:00</span>'
ADDR = 'Коломяжский&nbsp;пр., д.&nbsp;20'
METRO = 'м.&nbsp;«Пионерская»'
N = '«СМД+»'
DOCS = [('rajc', 'Райц Галина Юрьевна', 'Главный врач, стоматолог-ортопед-терапевт', '21&nbsp;год'),
        ('lenskaya', 'Ленская Полина Александровна', 'Стоматолог-хирург-имплантолог', 'более 30&nbsp;лет'),
        ('bubenec', 'Бубенец Татьяна Владимировна', 'Стоматолог-терапевт', '30&nbsp;лет'),
        ('lipatov', 'Липатов Андрей Сергеевич', 'Стоматолог-хирург, имплантолог', '28&nbsp;лет'),
        ('orlova', 'Орлова Надежда Валерьевна', 'Врач-уролог, врач УЗИ, к.&nbsp;м.&nbsp;н.', '19&nbsp;лет'),
        ('vyazovskij', 'Вязовский Андрей Владимирович', 'Стоматолог-хирург', '')]
IMPL = [('«Ленмириот»', 'Россия', 'от 25&nbsp;000&nbsp;₽', 25000), ('«Осстем»', 'Южная Корея', '35&nbsp;500&nbsp;₽', 35500),
        ('«Дентиум»', 'Южная Корея', '35&nbsp;700&nbsp;₽', 35700), ('«Импро»', 'Германия', '43&nbsp;900&nbsp;₽', 43900)]
DIRS = [('Стоматология', 'Лечение, хирургия, имплантация, протезирование, ортодонтия', 'karies'),
        ('Урология и УЗИ', 'Приём уролога, к.&nbsp;м.&nbsp;н., ультразвуковая диагностика', 'urolog'),
        ('Массаж и физиотерапия', 'Реабилитация, процедурный кабинет, капельницы', 'massage')]
ALSO = ['лабораторные анализы', 'check-up', 'функциональная диагностика', 'капельницы']
def img(k): return A + ('photos/urolog.webp' if k == 'urolog' else 'img/%s.webp' % k)
def ph(k): return A + 'photos/%s.webp' % k
def short(n): p = n.split(); return p[1] + ' ' + p[0] if len(p) > 1 else n
PLUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
V = []

# 1 Классика: фото и запись
V.append(('Классика, приведённая в порядок', 'Привычная схема: текст слева, врач справа, запись и цена импланта сразу на виду.', '''
body{background:#f4f9fc;color:#1d2b36}
.hd{display:flex;align-items:center;justify-content:space-between;padding:14px 20px}.hd img{height:34px;width:auto}
.hd a{font-weight:800;text-decoration:none;color:#2a7fb8}
.hero{display:grid;gap:24px;padding:10px 20px 40px;max-width:1120px;margin:0 auto}
.k{display:inline-block;background:#D7EFCF;color:#2e6b3a;border-radius:20px;padding:5px 12px;font-size:13px;font-weight:700}
h1{font:700 34px/1.1 Comfortaa;margin:14px 0 12px}h1 b{color:#41A0DA}
.l{color:#51636f;font-size:16px;margin-bottom:20px}
.cta{display:flex;gap:10px;flex-wrap:wrap}.cta a{flex:1 1 auto;text-align:center;text-decoration:none;font-weight:800;border-radius:14px;padding:15px 18px}
.p{background:#41A0DA;color:#fff;box-shadow:0 8px 20px rgba(65,160,218,.35)}.s{border:2px solid #41A0DA;color:#2a7fb8}
.ph{position:relative;border-radius:200px 200px 28px 28px;background:linear-gradient(160deg,#cfe9f7,#D7EFCF);overflow:hidden;aspect-ratio:1/1;max-width:420px;justify-self:center;width:100%}
.ph img{position:absolute;bottom:0;left:50%;transform:translateX(-50%);height:96%;width:auto;max-width:none}
.chip{position:absolute;background:#fff;border-radius:16px;padding:10px 14px;box-shadow:0 10px 26px rgba(20,60,90,.16);font-size:13px;line-height:1.25}
.chip b{display:block;font-size:17px;color:#1d2b36}.c1{left:10px;bottom:22px}.c2{right:10px;top:46%}
@media(min-width:860px){.hero{grid-template-columns:1.1fr 1fr;align-items:center;padding-top:40px}h1{font-size:52px}}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<section class="hero"><div><span class="k">{METRO} · {HRS}</span>
<h1>{N}: <b>стоматология</b> и&nbsp;медицинская диагностика</h1>
<p class="l">Лечение зубов, имплантация, протезирование и ортодонтия, а также УЗИ, анализы и урология.</p>
<div class="cta"><a class="p" href="#">Записаться онлайн</a><a class="s" href="{TEL}">Позвонить</a></div></div>
<div class="ph"><img src="{A}woman-600.webp" alt=""><div class="chip c1"><b>от 25&nbsp;000&nbsp;₽</b>имплант + операция</div><div class="chip c2"><b>до 30 лет</b>стаж врачей</div></div></section>'''))

# 2 Тёмный премиум
V.append(('Тёмный премиум', 'Глубокий графит и золото, шрифт с засечками: клиника уровня частной практики.', '''
body{background:#0e161d;color:#e9e4da}
.hd{display:flex;justify-content:space-between;align-items:center;padding:18px 22px;border-bottom:1px solid rgba(200,169,106,.25)}
.lg{font:600 22px Playfair;letter-spacing:.04em}.lg i{color:#c8a96a;font-style:normal}
.hd a{color:#c8a96a;text-decoration:none;font-size:14px}
.hero{max-width:1120px;margin:0 auto;padding:44px 22px 40px;display:grid;gap:30px}
.e{font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:#c8a96a}
h1{font:400 40px/1.08 Playfair;margin:14px 0 18px}h1 em{color:#c8a96a}
.l{color:#a9b0b5;max-width:520px}
.btn{display:inline-flex;gap:10px;align-items:center;margin-top:26px;padding:16px 26px;border:1px solid #c8a96a;color:#c8a96a;text-decoration:none;letter-spacing:.08em;text-transform:uppercase;font-size:13px}
.btn svg{width:18px;stroke:#c8a96a;fill:none;stroke-width:1.5}
.tb{border-top:1px solid rgba(200,169,106,.25)}.tr{display:flex;justify-content:space-between;align-items:baseline;padding:14px 0;border-bottom:1px solid rgba(200,169,106,.15)}
.tr b{font:400 20px Playfair}.tr span{color:#8d969c;font-size:13px;margin-left:8px}.tr i{font-style:normal;color:#c8a96a;white-space:nowrap}
.cap{font-size:12px;color:#6f787e;margin-top:10px}
@media(min-width:860px){.hero{grid-template-columns:1.2fr 1fr;align-items:end;padding-top:90px}h1{font-size:64px}}
''', f'''<div class="hd"><span class="lg">СМД<i>+</i></span><a href="{TEL}">{PH}</a></div>
<section class="hero"><div><span class="e">Санкт-Петербург · {METRO}</span>
<h1>Имплантация и&nbsp;лечение зубов <em>без компромиссов</em></h1>
<p class="l">Стоматология и медицинская диагностика в одной клинике. Врачи со стажем до&nbsp;30&nbsp;лет, {HRS}.</p>
<a class="btn" href="#">Записаться на консультацию {ARR}</a></div>
<div><div class="tb">''' + ''.join(f'<div class="tr"><div><b>{a}</b><span>{b}</span></div><i>{c}</i></div>' for a, b, c, _ in IMPL) + '''</div><p class="cap">Имплант + операция, по прайсу клиники.</p></div></section>'''))

# 3 Запись первым экраном
V.append(('Запись — главное на первом экране', 'Вместо картинки сразу запись: направление, врач, день. Человек записывается, не листая.', '''
body{background:#eaf4fb;color:#1d2b36;font-family:Manrope}
.hd{display:flex;justify-content:space-between;align-items:center;padding:14px 18px}.hd img{height:30px;width:auto}.hd a{font-weight:700;color:#2a7fb8;text-decoration:none;font-size:14px}
.w2{max-width:560px;margin:0 auto;padding:4px 16px 30px}
h1{font:800 27px/1.15 Manrope;margin:8px 0 6px}.l{color:#51636f;font-size:14.5px;margin-bottom:16px}
.card{background:#fff;border-radius:22px;padding:16px;box-shadow:0 14px 40px rgba(30,90,140,.12)}
.st{display:flex;gap:6px;margin-bottom:14px}.st i{flex:1;height:4px;border-radius:4px;background:#d9e8f3}.st i.on{background:#41A0DA}
.q{font-weight:800;font-size:15px;margin:0 0 10px}
.dir{display:grid;gap:8px;margin-bottom:16px}.dir div{display:flex;align-items:center;gap:10px;border:2px solid #e3eef6;border-radius:14px;padding:11px 12px;font-weight:700;font-size:14.5px}
.dir div.on{border-color:#41A0DA;background:#f0f8fd}.dir small{display:block;font-weight:500;color:#6b7c88;font-size:12.5px}
.dir span.r{margin-left:auto;width:20px;height:20px;border-radius:50%;border:2px solid #c5d8e6;flex:none}.dir .on span.r{border:6px solid #41A0DA}
.docs{display:flex;gap:10px;overflow-x:auto;padding-bottom:6px;margin-bottom:14px}.docs div{flex:none;width:84px;text-align:center;font-size:11.5px;line-height:1.2;color:#51636f}
.docs img{width:64px;height:64px;border-radius:50%;object-fit:cover;object-position:top;margin:0 auto 5px;border:3px solid #fff;box-shadow:0 0 0 2px #e3eef6}.docs .on img{box-shadow:0 0 0 2px #41A0DA}
.go{display:block;text-align:center;background:#41A0DA;color:#fff;text-decoration:none;font-weight:800;border-radius:14px;padding:15px}
.nt{text-align:center;font-size:12.5px;color:#6b7c88;margin-top:10px}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<div class="w2"><h1>Запишитесь к&nbsp;врачу за&nbsp;минуту</h1><p class="l">{N} — стоматология и диагностика, {METRO}, {HRS}.</p>
<div class="card"><div class="st"><i class="on"></i><i class="on"></i><i></i><i></i></div>
<p class="q">1. Направление</p><div class="dir">''' + ''.join(f'<div{" class=on" if i == 0 else ""}><div>{t}<small>{d}</small></div><span class="r"></span></div>' for i, (t, d, _) in enumerate(DIRS)) + '''</div>
<p class="q">2. Врач</p><div class="docs">''' + ''.join(f'<div{" class=on" if i == 1 else ""}><img src="{ph(k)}" alt="">{short(n).split()[0]}<br>{short(n).split()[1]}</div>' for i, (k, n, r, s) in enumerate(DOCS[:4])) + '''</div>
<a class="go" href="#">Дальше: день и время</a><p class="nt">Администратор подтвердит запись по телефону</p></div></div>'''))

# 4 Лица врачей
V.append(('Врачи — лицом клиники', 'Первый экран — портреты врачей со стажем: доверяют людям, а не логотипу.', '''
body{background:#fff;color:#14232e}
.hd{display:flex;justify-content:space-between;align-items:center;padding:14px 18px}.hd img{height:30px;width:auto}.hd a{font-weight:800;color:#2a7fb8;text-decoration:none;font-size:14px}
.top{padding:6px 18px 16px;max-width:1120px;margin:0 auto}h1{font:700 30px/1.12 Comfortaa}h1 b{color:#41A0DA}.l{color:#51636f;margin-top:8px;font-size:15px}
.g{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:0 18px;max-width:1120px;margin:0 auto}
.d{position:relative;border-radius:18px;overflow:hidden;aspect-ratio:3/4;background:#e8f2f8}.d img{width:100%;height:100%;object-fit:cover;object-position:top}
.d div{position:absolute;left:0;right:0;bottom:0;padding:30px 10px 10px;background:linear-gradient(transparent,rgba(10,30,45,.85));color:#fff;font-size:12px;line-height:1.25}
.d b{display:block;font-size:14px}.d i{display:inline-block;margin-top:5px;background:#D7EFCF;color:#245a2f;font-style:normal;font-weight:800;border-radius:8px;padding:2px 7px}
.cta{padding:16px 18px 26px;max-width:1120px;margin:0 auto}.cta a{display:block;text-align:center;background:#41A0DA;color:#fff;text-decoration:none;font-weight:800;border-radius:14px;padding:15px}
@media(min-width:860px){.g{grid-template-columns:repeat(4,1fr)}h1{font-size:46px}}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<div class="top"><h1>Врачи {N}: <b>до&nbsp;30&nbsp;лет</b> практики</h1><p class="l">Стоматологи, хирурги-имплантологи, уролог и врач УЗИ. {METRO}.</p></div>
<div class="g">''' + ''.join(f'<div class="d"><img src="{ph(k)}" alt="" loading="lazy"><div><b>{short(n)}</b>{r}{f"<br><i>стаж {s}</i>" if s else ""}</div></div>' for k, n, r, s in DOCS[:4]) + f'''</div>
<div class="cta"><a href="#">Выбрать врача и время</a></div>'''))

# 5 Поиск по ценам
V.append(('Цены и поиск — сразу', 'Главное — прозрачные цены: строка поиска по 133 услугам и цены имплантов на первом экране.', '''
body{background:#f6faf7;color:#16262f;font-family:Onest}
.hd{display:flex;justify-content:space-between;align-items:center;padding:14px 18px}.hd img{height:30px;width:auto}.hd a{font-weight:700;color:#2a7fb8;text-decoration:none;font-size:14px}
.w2{max-width:640px;margin:0 auto;padding:8px 18px 30px}
h1{font:700 30px/1.12 Onest}h1 span{background:linear-gradient(transparent 62%,#D7EFCF 62%)}
.sr{display:flex;align-items:center;gap:10px;background:#fff;border:2px solid #41A0DA;border-radius:16px;padding:13px 14px;margin:18px 0 10px;box-shadow:0 10px 30px rgba(65,160,218,.18);color:#8a99a3}
.sr svg{width:20px;height:20px;stroke:#41A0DA;fill:none;stroke-width:2.2;flex:none}
.hint{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:20px}.hint span{background:#e6f2fa;color:#2a7fb8;border-radius:20px;padding:6px 12px;font-size:13px;font-weight:600}
.t{font-weight:700;margin-bottom:10px;font-size:15px}
.pr{display:grid;grid-template-columns:1fr 1fr;gap:8px}.pr div{background:#fff;border-radius:16px;padding:12px;border:1px solid #e1ece6}
.pr b{display:block;font-size:15px}.pr small{color:#6b7c88;font-size:12px}.pr i{display:block;font-style:normal;font-weight:800;font-size:19px;color:#2a7fb8;margin-top:6px}
.n{font-size:12px;color:#6b7c88;margin-top:10px}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<div class="w2"><h1>Цены {N} — <span>честно и&nbsp;на&nbsp;виду</span></h1>
<div class="sr"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>Найдите услугу по слову</div>
<div class="hint"><span>кариес</span><span>имплант</span><span>капельница</span><span>УЗИ</span></div>
<p class="t">Имплант + операция</p><div class="pr">''' + ''.join(f'<div><b>{a}</b><small>{b}</small><i>{c}</i></div>' for a, b, c, _ in IMPL) + '''</div><p class="n">Цены по прайсу клиники, не являются публичной офертой.</p></div>'''))

# 6 Бенто
V.append(('Бенто-сетка', 'Плитки разного размера: направления, имплант, часы и метро — всё видно одним взглядом.', '''
body{background:#eef3f6;color:#132430;font-family:Manrope}
.w2{max-width:1120px;margin:0 auto;padding:14px}
.g{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.c{border-radius:22px;padding:16px;background:#fff;position:relative;overflow:hidden}
.c1{grid-column:span 2;background:#41A0DA;color:#fff;padding:20px}.c1 img{height:26px;width:auto;filter:brightness(0) invert(1);margin-bottom:22px}
.c1 h1{font:800 28px/1.12 Manrope}.c1 p{opacity:.9;margin-top:8px;font-size:14.5px}
.ph{background-size:cover;background-position:center;min-height:150px;color:#fff;display:flex;align-items:flex-end}.ph:before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 30%,rgba(8,30,45,.75))}
.ph b{position:relative;font-size:15px;line-height:1.2}
.big{grid-column:span 2;display:flex;justify-content:space-between;align-items:center;background:#D7EFCF}.big b{font-size:24px}.big small{display:block;color:#3d6b46;font-size:13px}
.big a{background:#132430;color:#fff;border-radius:14px;padding:12px 16px;text-decoration:none;font-weight:800;font-size:14px}
.sm b{display:block;font-size:19px}.sm small{color:#5d6d78;font-size:12.5px}
.cta{grid-column:span 2;background:#132430;color:#fff;text-align:center;font-weight:800;text-decoration:none;padding:17px}
@media(min-width:860px){.g{grid-template-columns:repeat(4,1fr)}.c1{grid-row:span 2}.c1 h1{font-size:40px}}
''', f'''<div class="w2"><div class="g">
<div class="c c1"><img src="{A}img/header_logo.webp" alt="{N}"><h1>Стоматология и&nbsp;диагностика в&nbsp;одном месте</h1><p>{N}, Санкт-Петербург, {ADDR}</p></div>
<div class="c ph" style="background-image:url({img('karies')})"><b>Стоматология</b></div>
<div class="c ph" style="background-image:url({img('urolog')})"><b>Урология и&nbsp;УЗИ</b></div>
<div class="c big"><div><b>от 25&nbsp;000&nbsp;₽</b><small>имплант вместе с операцией</small></div><a href="#">Подробнее</a></div>
<div class="c sm"><b>9:00–21:00</b><small>ежедневно, без выходных</small></div>
<div class="c sm"><b>«Пионерская»</b><small>метро рядом с клиникой</small></div>
<a class="c cta" href="#">Записаться онлайн</a></div></div>'''))

# 7 Журнал
V.append(('Журнальная вёрстка', 'Огромное «СМД+», колонки и номера разделов — как обложка медицинского журнала.', '''
body{background:#f3efe8;color:#1a1a1a;font-family:Manrope}
.w2{max-width:1120px;margin:0 auto;padding:18px 20px 30px}
.tp{display:flex;justify-content:space-between;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;border-bottom:1.5px solid #1a1a1a;padding-bottom:10px}
.big{font:800 clamp(60px,20vw,220px)/0.86 Unbounded;letter-spacing:-.04em;margin:22px 0 6px;white-space:nowrap}.big span{color:#41A0DA}
.sub{font:400 24px/1.15 Playfair;font-style:italic;margin-bottom:22px}
.cols{display:grid;gap:0;border-top:1.5px solid #1a1a1a}
.cols div{display:grid;grid-template-columns:44px 1fr;gap:10px;padding:13px 0;border-bottom:1px solid #cfc7ba}
.cols i{font:600 22px Unbounded;font-style:normal;color:#41A0DA}.cols b{display:block;font-size:16px}.cols small{color:#5a5650;font-size:13px}
.ft{display:flex;justify-content:space-between;align-items:center;margin-top:18px}.ft a{background:#1a1a1a;color:#f3efe8;text-decoration:none;padding:13px 20px;font-weight:700;font-size:14px}
.ft span{font-size:13px}
@media(min-width:860px){.cols{grid-template-columns:repeat(3,1fr);gap:24px}}
''', f'''<div class="w2"><div class="tp"><span>Санкт-Петербург</span><span>{METRO}</span></div>
<div class="big">СМД<span>+</span></div><p class="sub">стоматология и медицинская диагностика</p>
<div class="cols">''' + ''.join(f'<div><i>0{i + 1}</i><span><b>{t}</b><small>{d}</small></span></div>' for i, (t, d, _) in enumerate(DIRS)) + f'''</div>
<div class="ft"><span>{HRS}<br><a href="{TEL}" style="background:none;color:#1a1a1a;padding:0">{PH}</a></span><a href="#">Записаться</a></div></div>'''))

# 8 Пастель
V.append(('Мягкий и спокойный', 'Мятные и персиковые тона, круглые формы: для тех, кто боится стоматолога.', '''
body{background:#fdf7f2;color:#2d3a40;font-family:Comfortaa}
.hd{display:flex;justify-content:space-between;align-items:center;padding:16px 20px}.hd img{height:30px;width:auto}
.hd a{background:#fff;border-radius:30px;padding:9px 14px;text-decoration:none;font:700 13px Nunito;color:#2a7fb8;box-shadow:0 4px 14px rgba(0,0,0,.06)}
.hero{position:relative;max-width:1120px;margin:0 auto;padding:16px 20px 36px;overflow:hidden}
.b1,.b2{position:absolute;border-radius:50%;filter:blur(2px)}.b1{width:300px;height:300px;background:#cdeee3;right:-90px;top:-40px}.b2{width:200px;height:200px;background:#ffe0cc;left:-70px;bottom:-60px}
.in{position:relative}h1{font:700 32px/1.18 Comfortaa}h1 b{color:#3aa889}
.l{font-family:Nunito;color:#5b6a70;margin:12px 0 20px;font-size:16px}
.f{display:grid;gap:10px;margin-bottom:22px}.f div{display:flex;gap:12px;align-items:center;background:rgba(255,255,255,.8);border-radius:20px;padding:12px 14px;font:600 14.5px Nunito}
.f svg{width:34px;height:34px;flex:none;background:#e3f6ef;border-radius:12px;padding:7px;stroke:#3aa889;fill:none;stroke-width:2}
.go{display:block;text-align:center;background:#3aa889;color:#fff;text-decoration:none;border-radius:30px;padding:16px;font:800 16px Nunito;box-shadow:0 10px 24px rgba(58,168,137,.3)}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<section class="hero"><i class="b1"></i><i class="b2"></i><div class="in">
<h1>Лечим зубы <b>бережно</b> и&nbsp;без&nbsp;спешки</h1>
<p class="l">{N} — стоматология и диагностика у метро «Пионерская», Коломяжский проспект.</p>
<div class="f"><div>{CHK}Консультация и подбор лечения у&nbsp;врача</div><div>{CHK}Врачи со стажем до 30&nbsp;лет</div><div>{CHK}Открыты {HRS}</div></div>
<a class="go" href="#">Записаться на приём</a></div></section>'''))

# 9 Рядом с метро
V.append(('Клиника рядом с вами', 'Акцент на месте: схема у метро «Пионерская», часы и маршрут — для жителей района.', '''
body{background:#fff;color:#18262f;font-family:Onest}
.mp{position:relative;height:300px;background:#e9f1ec;overflow:hidden}
.mp i{position:absolute;background:#fff}.r1{left:-10%;right:-10%;top:52%;height:22px;transform:rotate(-14deg)}.r2{top:-10%;bottom:-10%;left:32%;width:16px;transform:rotate(18deg)}.r3{left:-10%;right:-10%;top:20%;height:10px;transform:rotate(8deg)}.r4{top:-10%;bottom:-10%;left:72%;width:10px;transform:rotate(-6deg)}
.pk{position:absolute;left:8%;top:8%;width:70px;height:56px;background:#d1e8d6;border-radius:12px}.pk2{position:absolute;right:6%;bottom:8%;width:90px;height:60px;background:#d1e8d6;border-radius:12px}
.lb{position:absolute;font-size:11px;color:#55707a;font-weight:600}.lb1{left:6%;top:61%;transform:rotate(-14deg)}
.m{position:absolute;left:5%;top:31%;display:flex;align-items:center;gap:6px;background:#fff;border-radius:20px;padding:5px 10px 5px 5px;font-size:12px;font-weight:700;box-shadow:0 4px 12px rgba(0,0,0,.12)}.m b{background:#7b3fa0;color:#fff;border-radius:50%;width:22px;height:22px;display:flex;align-items:center;justify-content:center;font-size:12px}
.pin{position:absolute;left:52%;top:38%;transform:translate(-50%,-100%)}.pin div{background:#41A0DA;color:#fff;border-radius:14px;padding:8px 12px;font-weight:800;font-size:14px;box-shadow:0 8px 20px rgba(65,160,218,.45);white-space:nowrap}
.pin div:after{content:"";position:absolute;left:50%;bottom:-8px;margin-left:-8px;border:8px solid transparent;border-top-color:#41A0DA;border-bottom:0}
.pin:before{content:"";position:absolute;left:50%;top:calc(100% + 10px);width:16px;height:16px;margin-left:-8px;border-radius:50%;background:#41A0DA;box-shadow:0 0 0 8px rgba(65,160,218,.25)}
.card{position:relative;margin:-40px 16px 0;background:#fff;border-radius:22px;padding:18px;box-shadow:0 14px 40px rgba(20,50,70,.14);max-width:600px}
h1{font:700 25px/1.15 Onest}.ad{color:#51636f;margin:8px 0 14px;font-size:14.5px}
.rw{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:14px}.rw div{background:#f2f7fa;border-radius:14px;padding:10px 12px;font-size:12.5px;color:#51636f}.rw b{display:block;font-size:15px;color:#18262f}
.bt{display:flex;gap:8px}.bt a{flex:1;text-align:center;text-decoration:none;font-weight:700;border-radius:14px;padding:13px 6px;font-size:14px}.a1{background:#41A0DA;color:#fff}.a2{background:#fff3c4;color:#5b4700}
@media(min-width:860px){.mp{height:420px}.card{margin:-120px auto 0}}
''', f'''<div class="mp"><i class="r3"></i><i class="r1"></i><i class="r2"></i><i class="r4"></i><span class="pk"></span><span class="pk2"></span>
<span class="lb lb1">Коломяжский проспект</span><span class="m"><b>М</b>Пионерская</span><div class="pin"><div>{N}</div></div></div>
<div class="card"><h1>Стоматология и&nbsp;диагностика у&nbsp;метро «Пионерская»</h1>
<p class="ad">Санкт-Петербург, {ADDR}, пом.&nbsp;24Н</p>
<div class="rw"><div><b>9:00–21:00</b>ежедневно</div><div><b>{PH}</b>звонок</div></div>
<div class="bt"><a class="a1" href="#">Записаться</a><a class="a2" href="#">Маршрут в Яндекс&nbsp;Картах</a></div></div>'''))

# 10 Две половины
V.append(('Две клиники в одной', 'Экран делится пополам: стоматология и диагностика — каждый сразу видит своё.', '''
body{background:#fff;color:#fff;font-family:Manrope}
.hd{position:absolute;z-index:3;left:0;right:0;top:0;display:flex;justify-content:space-between;align-items:center;padding:14px 18px}
.lg{font:800 20px Unbounded}.hd a{color:#fff;text-decoration:none;font-weight:700;font-size:13.5px;background:rgba(0,0,0,.25);border-radius:20px;padding:7px 12px}
.sp{display:grid;grid-template-rows:1fr 1fr;min-height:100svh}
.h{position:relative;display:flex;flex-direction:column;justify-content:flex-end;padding:22px 20px;background-size:cover;background-position:center;min-height:330px}
.h:before{content:"";position:absolute;inset:0}.h1:before{background:linear-gradient(transparent 10%,rgba(18,96,140,.92))}.h2:before{background:linear-gradient(transparent 10%,rgba(40,110,70,.92))}
.h>*{position:relative}.h small{text-transform:uppercase;letter-spacing:.18em;font-size:11px;opacity:.85}
.h h2{font:800 30px/1.05 Manrope;margin:6px 0}.h p{opacity:.92;font-size:14px;margin-bottom:12px}
.h a{align-self:flex-start;background:#fff;color:#123;text-decoration:none;font-weight:800;border-radius:30px;padding:11px 18px;font-size:14px}
@media(min-width:860px){.sp{grid-template-rows:none;grid-template-columns:1fr 1fr}.h{min-height:100vh;padding:40px}}
''', f'''<div class="hd"><span class="lg">СМД+</span><a href="{TEL}">{PH}</a></div>
<div class="sp"><section class="h h1" style="background-image:url({img('karies')})"><small>Стоматология</small><h2>Зубы</h2><p>Лечение, имплантация от 25&nbsp;000&nbsp;₽, протезирование, ортодонтия</p><a href="#">К стоматологу</a></section>
<section class="h h2" style="background-image:url({img('urolog')})"><small>Диагностика</small><h2>Здоровье</h2><p>Урология, УЗИ, анализы, check-up, массаж и физиотерапия</p><a href="#">На диагностику</a></section></div>'''))

# 11 Имплантация в фокусе
V.append(('Имплантация в фокусе', 'Посадочная под главную услугу: схема импланта и сравнение четырёх систем по цене.', '''
body{background:#f2f8fc;color:#102331;font-family:Manrope}
.hd{display:flex;justify-content:space-between;align-items:center;padding:14px 18px}.hd img{height:30px;width:auto}.hd a{font-weight:700;color:#2a7fb8;text-decoration:none;font-size:14px}
.w2{max-width:1000px;margin:0 auto;padding:6px 18px 30px;display:grid;gap:18px}
.k{color:#2a7fb8;font-weight:800;font-size:13px;text-transform:uppercase;letter-spacing:.12em}
h1{font:800 32px/1.08 Manrope;margin:6px 0 10px}.l{color:#4d606d;font-size:15px}
.tooth{display:flex;justify-content:center}.tooth svg{width:170px;height:auto}
.br{display:grid;gap:10px}.br div{font-size:13.5px}.br b{display:flex;justify-content:space-between;font-size:15px}.br b i{font-style:normal;color:#2a7fb8}
.br s{display:block;height:10px;border-radius:10px;background:#dceaf4;margin-top:5px;overflow:hidden}.br s u{display:block;height:100%;border-radius:10px;background:linear-gradient(90deg,#41A0DA,#7fd0a6)}
.go{display:block;text-align:center;background:#102331;color:#fff;text-decoration:none;font-weight:800;border-radius:14px;padding:15px}
@media(min-width:860px){.w2{grid-template-columns:1fr 1fr;align-items:center}h1{font-size:48px}}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<div class="w2"><div><span class="k">Имплантация зубов</span><h1>Новый зуб от&nbsp;25&nbsp;000&nbsp;₽ вместе с&nbsp;операцией</h1>
<p class="l">Консультация и подбор системы — у врача-хирурга-имплантолога. Коронки и абатменты оплачиваются отдельно.</p></div>
<div class="tooth"><svg viewBox="0 0 120 200" fill="none" stroke="#41A0DA" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M30 12c10-6 20 0 30 0s20-6 30 0 14 26 6 44H24C16 38 20 18 30 12Z" fill="#fff"/><path d="M42 62h36v14H42z" fill="#e3f1fa"/>''' + ''.join(f'<path d="M44 {84 + i * 14}h32l-3 10H47z"/>' for i in range(6)) + '''<path d="M50 176l10 16 10-16"/></svg></div>
<div class="br">''' + ''.join(f'<div><b>{a} <small style="font-weight:500;color:#6b7c88">{b}</small><i>{c}</i></b><s><u style="width:{round(v / 439)}%"></u></s></div>' for a, b, c, v in IMPL) + '''</div>
<a class="go" href="#">Записаться на консультацию</a></div>'''))

# 12 Главный врач
V.append(('Лицо главного врача', 'Тёплый тон и засечки: клинику представляет главный врач, как семейную практику.', '''
body{background:#f6efe6;color:#2b2420}
.hd{display:flex;justify-content:space-between;align-items:center;padding:16px 20px}.lg{font:600 24px Cormorant;letter-spacing:.06em}.hd a{color:#8a5a2b;text-decoration:none;font-weight:700;font-size:14px}
.w2{max-width:1000px;margin:0 auto;padding:4px 20px 30px;display:grid;gap:20px}
.pt{position:relative;border-radius:200px 200px 20px 20px;overflow:hidden;aspect-ratio:4/5;max-width:340px;justify-self:center;width:100%;background:#e6d6c4}.pt img{width:100%;height:100%;object-fit:cover;object-position:top}
.nm{position:absolute;left:12px;right:12px;bottom:12px;background:rgba(246,239,230,.94);border-radius:14px;padding:10px 12px;font-size:12.5px;color:#6b5a4c}.nm b{display:block;font:600 19px Cormorant;color:#2b2420}
h1{font:500 38px/1.05 Cormorant}h1 em{color:#8a5a2b}.l{color:#5e5148;margin:12px 0 18px;font-size:16px}
.go{display:inline-block;background:#2b2420;color:#f6efe6;text-decoration:none;font-weight:700;border-radius:40px;padding:15px 26px}
.sm{margin-top:16px;font-size:13.5px;color:#7a6a5d}
@media(min-width:860px){.w2{grid-template-columns:1fr 1fr;align-items:center}h1{font-size:58px}}
''', f'''<div class="hd"><span class="lg">СМД+</span><a href="{TEL}">{PH}</a></div>
<div class="w2"><div class="pt"><img src="{ph('rajc')}" alt=""><div class="nm"><b>Галина Юрьевна Райц</b>главный врач, стоматолог-ортопед-терапевт, стаж 21&nbsp;год</div></div>
<div><h1>Клиника, где вас <em>помнят по&nbsp;имени</em></h1><p class="l">{N} — стоматология и медицинская диагностика на Коломяжском проспекте. Ранее — медицинский центр «ЦМД».</p>
<a class="go" href="#">Записаться к врачу</a><p class="sm">{METRO} · {HRS}</p></div></div>'''))

# 13 Как в мессенджере
V.append(('Как разговор в мессенджере', 'Первый экран похож на чат: клиника здоровается и предлагает кнопки — записаться, цены, адрес.', '''
body{background:#dfe9ef;color:#17262f;font-family:Manrope}
.hd{display:flex;align-items:center;gap:10px;padding:12px 16px;background:#fff;box-shadow:0 1px 0 #d4dee5}
.av{width:42px;height:42px;border-radius:50%;background:#41A0DA;color:#fff;display:flex;align-items:center;justify-content:center;font:800 14px Unbounded}
.hd b{display:block}.hd small{color:#3aa889;font-size:12.5px}
.ch{max-width:560px;margin:0 auto;padding:16px 14px 24px;display:flex;flex-direction:column;gap:8px}
.m{max-width:86%;background:#fff;border-radius:18px 18px 18px 6px;padding:10px 13px;font-size:15px;line-height:1.4;box-shadow:0 1px 1px rgba(0,0,0,.05)}
.m.me{align-self:flex-end;background:#d6f0ff;border-radius:18px 18px 6px 18px}.m small{display:block;text-align:right;color:#8a99a3;font-size:11px;margin-top:2px}
.dt{align-self:center;background:rgba(255,255,255,.6);border-radius:10px;padding:2px 10px;font-size:12px;color:#55707a}
.qk{display:grid;grid-template-columns:1fr 1fr;gap:6px;max-width:86%}.qk a{background:#fff;border:1.5px solid #41A0DA;color:#2a7fb8;text-align:center;text-decoration:none;font-weight:700;font-size:14px;border-radius:14px;padding:10px 6px}.qk a:first-child{grid-column:span 2;background:#41A0DA;color:#fff}
.ms{display:flex;gap:6px;margin-top:10px}.ms a{flex:1;text-align:center;text-decoration:none;border-radius:12px;padding:11px 4px;font-weight:700;font-size:13px;color:#fff}
''', f'''<div class="hd"><span class="av">С+</span><div><b>{N} — клиника</b><small>администратор на связи {HRS}</small></div></div>
<div class="ch"><span class="dt">сегодня</span>
<div class="m">Здравствуйте! Это {N} — стоматология и диагностика у метро «Пионерская».<small>9:00</small></div>
<div class="m">Подскажем врача, цену и свободное время. С чего начнём?<small>9:00</small></div>
<div class="qk"><a href="#">Записаться к врачу</a><a href="#">Цены</a><a href="#">Как добраться</a></div>
<div class="m me">Сколько стоит имплант?<small>9:01</small></div>
<div class="m">Имплант вместе с операцией — от 25&nbsp;000&nbsp;₽ («Ленмириот», Россия). Корейские «Осстем» и «Дентиум» — 35&nbsp;500 и 35&nbsp;700&nbsp;₽.<small>9:01</small></div>
<div class="ms"><a href="#" style="background:#25D366">WhatsApp</a><a href="#" style="background:#2AABEE">Telegram</a><a href="#" style="background:#6f3df5">MAX</a></div></div>'''))

# 14 Стекло
V.append(('Стекло и свет', 'Матовые стеклянные карточки на светлом голубом градиенте: чисто, современно, «стерильно».', '''
body{min-height:100svh;background:radial-gradient(circle at 15% 10%,#bfe6ff 0,transparent 45%),radial-gradient(circle at 90% 40%,#c9f2df 0,transparent 45%),radial-gradient(circle at 40% 100%,#d9d4ff 0,transparent 50%),#eef6fb;color:#0f2433;font-family:Manrope}
.w2{max-width:1000px;margin:0 auto;padding:16px}
.gl{background:rgba(255,255,255,.55);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);border:1px solid rgba(255,255,255,.8);border-radius:24px;box-shadow:0 10px 30px rgba(30,80,120,.1)}
.hd{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;margin-bottom:14px}.hd img{height:28px;width:auto}.hd a{font-weight:800;color:#2a7fb8;text-decoration:none;font-size:14px}
.mn{padding:22px 18px;margin-bottom:12px}h1{font:800 31px/1.1 Manrope}h1 span{background:linear-gradient(90deg,#41A0DA,#3aa889);-webkit-background-clip:text;background-clip:text;color:transparent}
.l{color:#3f5563;margin:10px 0 18px;font-size:15px}.go{display:block;text-align:center;background:#0f2433;color:#fff;text-decoration:none;font-weight:800;border-radius:16px;padding:15px}
.row{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px}.row div{padding:14px 10px;text-align:center;font-size:12px;color:#3f5563}.row b{display:block;font-size:18px;color:#0f2433}
@media(min-width:860px){h1{font-size:50px}.mn{padding:40px}}
''', f'''<div class="w2"><div class="gl hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<div class="gl mn"><h1>Стоматология и <span>медицинская диагностика</span></h1><p class="l">Лечение зубов, имплантация, протезирование и ортодонтия, а также УЗИ, анализы и урология.</p><a class="go" href="#">Записаться онлайн</a></div>
<div class="row"><div class="gl"><b>6</b>врачей</div><div class="gl"><b>9–21</b>ежедневно</div><div class="gl"><b>25&nbsp;000&nbsp;₽</b>имплант от</div></div></div>'''))

# 15 Крупные цифры
V.append(('Крупные цифры', 'Факты вместо слов: стаж, часы, цена и число врачей огромными цифрами.', '''
body{background:#0d1b24;color:#fff;font-family:Onest}
.hd{display:flex;justify-content:space-between;align-items:center;padding:14px 18px}.hd img{height:30px;width:auto;filter:brightness(0) invert(1)}.hd a{font-weight:700;color:#c6f36b;text-decoration:none;font-size:14px}
.w2{max-width:1120px;margin:0 auto;padding:6px 18px 28px}
h1{font:700 22px/1.25 Onest;max-width:560px;margin-bottom:16px}h1 span{color:#c6f36b}
.g{display:grid;grid-template-columns:1fr 1fr;border-top:2px solid #c6f36b}
.g div{padding:16px 6px 16px 0;border-bottom:1px solid #2a3c48}.g div:nth-child(odd){border-right:1px solid #2a3c48}.g div:nth-child(even){padding-left:14px}
.g b{display:block;font:800 46px/1 Onest;letter-spacing:-.03em}.g b small{font-size:22px}.g span{color:#9fb1bd;font-size:13px}
.go{display:flex;justify-content:space-between;align-items:center;margin-top:18px;background:#c6f36b;color:#0d1b24;text-decoration:none;font-weight:800;border-radius:16px;padding:16px 18px}.go svg{width:22px;stroke:#0d1b24;fill:none;stroke-width:2.4}
@media(min-width:860px){.g{grid-template-columns:repeat(4,1fr)}.g b{font-size:80px}h1{font-size:30px}}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<div class="w2"><h1>{N} — <span>стоматология и диагностика</span> у метро «Пионерская» в цифрах</h1>
<div class="g"><div><b>30<small>+</small></b><span>лет стажа у&nbsp;самых опытных врачей</span></div><div><b>6</b><span>врачей: стоматологи, уролог, врач&nbsp;УЗИ</span></div>
<div><b>9–21</b><span>ежедневно, без выходных</span></div><div><b>25<small>&nbsp;тыс.&nbsp;₽</small></b><span>имплант вместе с операцией</span></div></div>
<a class="go" href="#">Записаться к врачу {ARR}</a></div>'''))

# 16 Лента направлений
V.append(('Лента направлений', 'Карточки услуг листаются пальцем, как сторис: каждая — с фото и ценой.', '''
body{background:#0f2a3b;color:#fff;font-family:Manrope}
.hd{display:flex;justify-content:space-between;align-items:center;padding:16px 18px}.lg{font:800 20px Unbounded}.lg i{color:#7fd0a6;font-style:normal}.hd a{color:#bfe3f7;text-decoration:none;font-weight:700;font-size:14px}
.tt{padding:8px 18px 16px;max-width:1120px;margin:0 auto}h1{font:800 30px/1.1 Manrope}h1 span{color:#7fd0a6}.l{color:#b7c8d3;margin-top:8px;font-size:15px}
.rl{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 18px 16px;scrollbar-width:none}.rl::-webkit-scrollbar{display:none}
.c{flex:none;width:78%;max-width:300px;height:330px;scroll-snap-align:start;border-radius:24px;position:relative;overflow:hidden;background-size:cover;background-position:center;display:flex;flex-direction:column;justify-content:flex-end;padding:16px}
.c:before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 35%,rgba(5,20,30,.9))}.c>*{position:relative}
.c b{font-size:20px}.c p{font-size:13px;color:#d3e0e8;margin:4px 0 10px}.c i{align-self:flex-start;font-style:normal;background:#7fd0a6;color:#0f2a3b;font-weight:800;border-radius:10px;padding:5px 10px;font-size:13px}
.hint{text-align:center;font-size:12px;color:#8fa6b4;padding-bottom:22px}
''', f'''<div class="hd"><span class="lg">СМД<i>+</i></span><a href="{TEL}">{PH}</a></div>
<div class="tt"><h1>Всё для здоровья — <span>в&nbsp;одной клинике</span></h1><p class="l">{METRO} · {HRS}</p></div>
<div class="rl"><div class="c" style="background-image:url({img('impl')})"><b>Имплантация</b><p>Имплант вместе с операцией</p><i>от 25&nbsp;000&nbsp;₽</i></div>
<div class="c" style="background-image:url({img('karies')})"><b>Лечение зубов</b><p>Кариес, хирургия, протезирование, ортодонтия</p><i>запись онлайн</i></div>
<div class="c" style="background-image:url({img('urolog')})"><b>Урология и УЗИ</b><p>Врач-уролог, к.&nbsp;м.&nbsp;н., ультразвуковая диагностика</p><i>запись онлайн</i></div>
<div class="c" style="background-image:url({img('massage')})"><b>Массаж и физиотерапия</b><p>Реабилитация, процедурный кабинет, капельницы</p><i>запись онлайн</i></div></div>
<p class="hint">листайте карточки →</p>'''))

# 17 Моно и плюс
V.append(('Минимализм: чёрное, белое и плюс', 'Только типографика и крупный красный плюс из названия — строго и запоминается.', '''
body{background:#fff;color:#000;font-family:Onest}
.w2{max-width:1120px;margin:0 auto;padding:18px 20px 28px;min-height:100svh;display:flex;flex-direction:column}
.hd{display:flex;justify-content:space-between;font-size:14px;font-weight:600}.hd a{text-decoration:none}
.pl{width:150px;height:150px;margin:44px 0 26px;position:relative}.pl:before,.pl:after{content:"";position:absolute;background:#e5332a}.pl:before{left:50px;top:0;width:50px;height:150px}.pl:after{top:50px;left:0;width:150px;height:50px}
h1{font:800 46px/.98 Onest;letter-spacing:-.035em}.l{font-size:16px;color:#444;margin:16px 0 0;max-width:460px}
.bt{margin-top:auto;padding-top:26px;display:flex;gap:10px}.bt a{flex:1;text-align:center;text-decoration:none;font-weight:700;padding:15px;border:2px solid #000}.bt a:first-child{background:#000;color:#fff}
@media(min-width:860px){h1{font-size:96px}}
''', f'''<div class="w2"><div class="hd"><span>СМД+</span><a href="{TEL}">{PH}</a></div><div class="pl"></div>
<h1>Зубы.<br>Диагностика.<br>Без лишнего.</h1><p class="l">{N} — стоматология, урология и УЗИ на Коломяжском проспекте, {HRS}.</p>
<div class="bt"><a href="#">Записаться</a><a href="#">Цены</a></div></div>'''))

# 18 Яркий градиент
V.append(('Яркий и смелый', 'Насыщенный градиент, крупные скруглённые кнопки — клиника для молодой аудитории.', '''
body{background:linear-gradient(150deg,#5b3df5 0%,#2f8fe0 45%,#22c3a6 100%);min-height:100svh;color:#fff;font-family:Manrope}
.w2{max-width:1000px;margin:0 auto;padding:16px 18px 30px}
.hd{display:flex;justify-content:space-between;align-items:center}.lg{font:800 22px Unbounded}.hd a{background:rgba(255,255,255,.2);border-radius:30px;padding:8px 14px;color:#fff;text-decoration:none;font-weight:700;font-size:13px}
h1{font:800 40px/1.02 Unbounded;margin:40px 0 14px;letter-spacing:-.02em}.l{font-size:16px;opacity:.92;max-width:480px}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0}.pills span{background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.35);border-radius:40px;padding:8px 14px;font-weight:700;font-size:13.5px}
.go{display:flex;justify-content:center;align-items:center;gap:10px;background:#fff;color:#3b2bd1;text-decoration:none;font-weight:800;border-radius:40px;padding:18px;font-size:17px;box-shadow:0 14px 30px rgba(20,10,80,.3)}
.go svg{width:22px;stroke:#3b2bd1;fill:none;stroke-width:2.4}.sm{text-align:center;font-size:13px;opacity:.85;margin-top:12px}
@media(min-width:860px){h1{font-size:72px}}
''', f'''<div class="w2"><div class="hd"><span class="lg">СМД+</span><a href="{TEL}">{PH}</a></div>
<h1>Улыбка и&nbsp;здоровье — в&nbsp;одном месте</h1><p class="l">Стоматология, урология, УЗИ, анализы и массаж у метро «Пионерская».</p>
<div class="pills"><span>Имплант от 25&nbsp;000&nbsp;₽</span><span>9:00–21:00</span><span>Без выходных</span><span>Стаж до 30 лет</span></div>
<a class="go" href="#">Записаться онлайн {ARR}</a><p class="sm">или по телефону {PH}</p></div>'''))

# 19 Доверие
V.append(('Доверие и награды', 'Знаки «Хорошее место» Яндекс Карт 2025 и 2026 на первом экране, рядом стаж врачей и отзывы.', '''
body{background:#fbfaf5;color:#1c2830;font-family:Manrope}
.hd{display:flex;justify-content:space-between;align-items:center;padding:14px 18px}.hd img{height:30px;width:auto}.hd a{font-weight:700;color:#2a7fb8;text-decoration:none;font-size:14px}
.w2{max-width:1000px;margin:0 auto;padding:6px 18px 30px}
.bd{display:flex;gap:12px;justify-content:center;margin:8px 0 18px}.bd img{width:118px;height:auto;filter:drop-shadow(0 8px 16px rgba(0,0,0,.12))}
h1{font:800 28px/1.12 Manrope;text-align:center}.l{text-align:center;color:#55636c;margin:10px 0 18px;font-size:15px}
.pt{display:grid;gap:8px;margin-bottom:18px}.pt div{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid #ece8da;border-radius:16px;padding:11px 13px;font-size:14px}
.pt svg{width:26px;height:26px;flex:none;background:#fff3c4;border-radius:50%;padding:5px;stroke:#9a7400;fill:none;stroke-width:2.4}
.bt{display:grid;grid-template-columns:1fr 1fr;gap:8px}.bt a{text-align:center;text-decoration:none;font-weight:800;border-radius:14px;padding:14px 6px;font-size:14.5px}.a1{background:#41A0DA;color:#fff}.a2{background:#fff;border:2px solid #1c2830}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<div class="w2"><div class="bd"><img src="{A}img/yandex2025-1.webp" alt="Хорошее место 2025"><img src="{A}img/yandex2026-1.webp" alt="Хорошее место 2026"></div>
<h1>«Хорошее место» на&nbsp;Яндекс Картах два года подряд</h1><p class="l">{N} — стоматология и диагностика у метро «Пионерская» (знаки — по данным сайта клиники).</p>
<div class="pt"><div>{CHK}Врачи со стажем до 30&nbsp;лет, главный врач — 21&nbsp;год</div><div>{CHK}Живые отзывы с Яндекс Карт прямо на сайте</div><div>{CHK}Свободное время врачей — онлайн, обновляется раз в сутки</div></div>
<div class="bt"><a class="a1" href="#">Записаться</a><a class="a2" href="#">Читать отзывы</a></div></div>'''))

# 20 Чек-ап и диагностика
V.append(('Диагностика в фокусе', 'Вторая половина клиники выходит вперёд: УЗИ, анализы, check-up — понятным списком шагов.', '''
body{background:#eef7f0;color:#13291c;font-family:Onest}
.hd{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;background:#1f6b45}.hd img{height:30px;width:auto;filter:brightness(0) invert(1)}.hd a{font-weight:700;color:#fff;text-decoration:none;font-size:14px}
.w2{max-width:1000px;margin:0 auto;padding:16px 18px 30px;display:grid;gap:18px}
.ph{border-radius:22px;overflow:hidden;height:170px;background:url(../smd-site/assets/photos/urolog.webp) center/cover}
h1{font:700 30px/1.1 Onest}h1 span{color:#1f8a55}.l{color:#4f6656;margin-top:8px;font-size:15px}
.tl{position:relative;padding-left:26px}.tl:before{content:"";position:absolute;left:9px;top:8px;bottom:8px;width:2px;background:#c4e2cf}
.tl div{position:relative;padding:4px 0 12px}.tl div:before{content:"";position:absolute;left:-23px;top:8px;width:14px;height:14px;border-radius:50%;background:#fff;border:3px solid #1f8a55}
.tl b{display:block;font-size:15.5px}.tl small{color:#5c6e7a;font-size:13px}
.go{display:block;text-align:center;background:#1f6b45;color:#fff;text-decoration:none;font-weight:700;border-radius:14px;padding:15px}
@media(min-width:860px){.w2{grid-template-columns:1fr 1fr}.ph{height:100%;min-height:360px;grid-row:span 3}}
''', f'''<div class="hd"><img src="{A}img/header_logo.webp" alt="{N}"><a href="{TEL}">{PH}</a></div>
<div class="w2"><div class="ph"></div><div><h1>Проверить здоровье — <span>за&nbsp;один визит</span></h1><p class="l">Урология, УЗИ, анализы и функциональная диагностика рядом со стоматологией. {HRS}.</p></div>
<div class="tl"><div><b>Приём врача-уролога</b><small>Орлова Надежда Валерьевна, к.&nbsp;м.&nbsp;н., стаж 19&nbsp;лет</small></div><div><b>УЗИ</b><small>ультразвуковая диагностика в клинике</small></div><div><b>Лабораторные анализы и check-up</b><small>в клинике</small></div><div><b>Функциональная диагностика</b><small>и процедурный кабинет, капельницы</small></div></div>
<a class="go" href="#">Записаться на диагностику</a></div>'''))

EXTRA = {
 5: 'body{min-height:100svh;display:flex;flex-direction:column}.w2{flex:1;display:flex;flex-direction:column;justify-content:center;width:100%}',
 4: 'body{min-height:100svh;display:flex;flex-direction:column}.cta{margin-top:auto;width:100%}',
 6: '.ph{min-height:200px}',
 7: '.w2{min-height:100svh;display:flex;flex-direction:column}.big{margin-top:auto}.ft{margin-top:auto;padding-top:18px}',
 8: 'body{min-height:100svh;display:flex;flex-direction:column}.hero{flex:1;display:flex;flex-direction:column;justify-content:center;width:100%}',
 9: '.mp{height:max(300px,62svh)}',
 13: 'body{min-height:100svh;display:flex;flex-direction:column}.ch{flex:1;justify-content:flex-end;width:100%}',
 14: '.w2{min-height:94svh;display:flex;flex-direction:column}.mn{flex:1;display:flex;flex-direction:column;justify-content:center}',
 15: 'body{min-height:100svh;display:flex;flex-direction:column}.w2{flex:1;display:flex;flex-direction:column;justify-content:center;width:100%}.g b{font-size:56px}',
 16: '.c{height:max(330px,64svh)}',
 18: '.w2{min-height:100svh;display:flex;flex-direction:column}.go{margin-top:auto}h1{font-size:44px}',
}
A2 = '<svg viewBox="0 0 24 24" class="a2"><path d="M16.17 11 10.8 5.64l1.42-1.42L20 12l-7.78 7.78-1.42-1.42L16.17 13H4v-2z"/></svg>'
A1 = A2.replace('class="a2"', 'class="a1"')
CHIPS = ''.join(f'<span>{x}</span>' for x in ['Лечение зубов', 'Имплантация', 'Протезирование', 'Ортодонтия', 'Урология', 'УЗИ', 'Анализы', 'Check-up', 'Массаж', 'Капельницы'])
CK = lambda on: f'<label class="uv-check" style="float:right;margin-left:8px"><input type="checkbox"{" checked" if on else ""}><i><svg viewBox="0 0 52 52"><path class="k" d="M16 26l9.2 8.4 17.4-21.4"/></svg></i></label>'
MOD = {
 1: [('<a class="p" href="#">Записаться онлайн</a>', '<a class="mu-shimmer" href="#">Записаться онлайн</a>')],
 2: [('<a class="btn" href="#">Записаться на консультацию ', '<a class="uv-gold" href="#" style="margin-top:26px">Записаться на консультацию ')],
 3: [('<a class="go" href="#">Дальше: день и время</a>', f'<a class="uv-arrow" href="#">{A2}<span class="t">Дальше: день и время</span><span class="c"></span>{A1}</a>')],
 4: [('<div class="cta"><a href="#">Выбрать врача и время</a></div>', '<div class="cta"><a class="mu-beam" href="#">Выбрать врача и время</a></div>')],
 5: [('<div class="sr"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>Найдите услугу по слову</div>', '<div class="uv-search" style="margin:18px 0 10px"><input placeholder="Найдите услугу: кариес, имплант…" aria-label="Поиск по ценам"></div>')],
 6: [('<div class="c big">', '<div class="c big mu-shine">')],
 7: [('<p class="sub">стоматология и медицинская диагностика</p>', '<p class="sub"><span class="mu-word" data-words="стоматология|имплантация|урология и УЗИ|анализы и check-up|медицинская диагностика">стоматология</span></p>')],
 8: [('<a class="go" href="#">Записаться на приём</a>', '<a class="uv-neu" href="#">Записаться на приём</a>')],
 9: [('<div class="pin"><div>«СМД+»</div></div>', '<div class="pin"><div>«СМД+»</div><i class="uv-ping" style="position:absolute;left:50%;top:calc(100% + 12px);margin-left:-9px"></i></div>')],
 10: [('<a href="#">К стоматологу</a>', '<a class="uv-glass" href="#"><span></span><span></span><span></span><span></span>К стоматологу</a>'), ('<a href="#">На диагностику</a>', '<a class="uv-glass" href="#"><span></span><span></span><span></span><span></span>На диагностику</a>')],
 11: [('<h1>Новый зуб от&nbsp;25&nbsp;000&nbsp;₽ вместе', '<h1>Новый зуб <span class="mu-gtext">от&nbsp;25&nbsp;000&nbsp;₽</span> вместе')],
 12: [('<h1>Клиника, где вас', '<h1 class="mu-blur">Клиника, где вас'), ('<p class="l">«СМД+» — стоматология', '<p class="l mu-blur d2">«СМД+» — стоматология'), ('<a class="go" href="#">Записаться к врачу</a>', '<a class="go mu-blur d3" href="#">Записаться к врачу</a>')],
 13: [('<div class="ms">', '<div class="m" style="padding:8px 12px" aria-label="администратор печатает"><div class="uv-dots"><i></i><i></i><i></i></div></div><div class="ms">')],
 14: [('<div class="gl mn">', '<div class="gl mn mu-beam">')],
 15: [('<b>30<small>+</small></b>', '<b><span data-to="30">30</span><small>+</small></b>'), ('<b>6</b>', '<b><span data-to="6">6</span></b>'), ('<b>25<small>&nbsp;тыс.&nbsp;₽</small></b>', '<b><span data-to="25">25</span><small>&nbsp;тыс.&nbsp;₽</small></b>')],
 16: [('<div class="rl">', f'<div class="mu-marq" style="margin:0 0 14px"><div>{CHIPS}</div><div aria-hidden="true">{CHIPS}</div></div><div class="rl">')],
 17: [('<div class="bt"><a href="#">Записаться</a>', '<div class="bt"><a class="uv-brut" href="#">Записаться</a>')],
 18: [('<a class="go" href="#">Записаться онлайн ', '<a class="uv-glow" href="#" style="margin-top:auto">Записаться онлайн ')],
 19: [('<div class="bd">', '<div class="bd mu-shine" style="border-radius:22px;padding:12px">')],
 20: [('<div class="tl"><div><b>Приём', f'<p style="font-size:13px;color:#4f6656;margin:-6px 0 8px">Отметьте, что нужно, — администратор подберёт время:</p><div class="tl"><div>{CK(1)}<b>Приём'), ('<div><b>УЗИ', f'<div>{CK(1)}<b>УЗИ'), ('<div><b>Лабораторные', f'<div>{CK(0)}<b>Лабораторные'), ('<div><b>Функциональная', f'<div>{CK(0)}<b>Функциональная')],
}
MCSS = {
 2: '.uv-gold svg{width:18px;height:18px;stroke:#5b4a03;fill:none;stroke-width:2}',
 9: '.pin:before{display:none}',
 10: '.h a.uv-glass{background:rgba(255,255,255,.14);color:#fff;border-radius:0;padding:13px 20px}',
 15: '.g b span{font-size:inherit;color:inherit}',
 16: '.mu-marq{padding:0 18px}.mu-marq span{flex:none;border:1px solid rgba(255,255,255,.28);border-radius:30px;padding:7px 14px;font-size:13px;color:#cfe6f2;white-space:nowrap}',
 17: '.bt a.uv-brut{border:3px solid #fff;outline:3px solid #000;padding:14px 15px}',
 18: '.uv-glow svg{width:20px;height:20px;stroke:#fff;fill:none;stroke-width:2.4;vertical-align:-4px}',
}
U = 'Uiverse.io, автор {a} (MIT)'
M = '21st.dev, Magic UI (MIT)'
CRED = {
 1: 'Кнопка записи — Shimmer Button, ' + M, 2: 'Золотая кнопка — ' + U.format(a='vinodjangid07'), 3: 'Кнопка со стрелкой — ' + U.format(a='gharsh11032000'),
 4: 'Бегущий луч по рамке кнопки — Border Beam, ' + M, 5: 'Поле поиска — ' + U.format(a='vinodjangid07'), 6: 'Сияющая рамка плитки с ценой — Shine Border, ' + M,
 7: 'Сменяющиеся слова под названием — Word Rotate, ' + M, 8: 'Мягкая кнопка — ' + U.format(a='adamgiebl'), 9: 'Пульсирующая точка на карте — ' + U.format(a='Yaya12085'),
 10: 'Стеклянные кнопки с бегущей рамкой — ' + U.format(a='elijahgummer'), 11: 'Переливающаяся цена — Animated Gradient Text, ' + M, 12: 'Плавное появление заголовка — Blur Fade, ' + M,
 13: 'Точки «администратор печатает» — ' + U.format(a='adamgiebl'), 14: 'Бегущий луч по стеклянной карточке — Border Beam, ' + M, 15: 'Цифры набегают при появлении — Number Ticker, ' + M,
 16: 'Бегущая строка услуг — Marquee, ' + M, 17: 'Чёрно-белая кнопка с бликом — ' + U.format(a='0xnihilism'), 18: 'Кнопка со свечением — ' + U.format(a='zanina-yassine'),
 19: 'Сияющая рамка вокруг знаков Яндекса — Shine Border, ' + M, 20: 'Анимированные галочки — ' + U.format(a='mrpumps31232'),
}

HEAD = '<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><title>{t} — вариант {n} «СМД+»</title><link rel="stylesheet" href="b.css?v=1"><link rel="stylesheet" href="blocks.css?v=2"><style>{css}svg{{display:inline-block}}.cta a svg,.go svg,.btn svg{{width:20px;height:20px;vertical-align:-4px}}</style></head><body>'
FOOT = '<script src="blocks.js?v=1"></script></body></html>'
assert len(V) == 20
for i, (t, line, css, body) in enumerate(V, 1):
    for a, b in MOD.get(i, []):
        assert a in body, (i, a[:50]); body = body.replace(a, b, 1)
    open('v%02d.html' % i, 'w', encoding='utf-8').write(HEAD.format(t=t, n=i, css=css + EXTRA.get(i, '') + MCSS.get(i, '')) + body + FOOT)
items = ''.join(f'''<article class="it" id="v{i}"><div class="nm"><b>{i}</b><div><h2>{t}</h2><p>{line}</p><p class="src">Готовый блок: {CRED[i]}</p></div></div>
<div class="fr"><iframe src="v{i:02d}.html" loading="lazy" title="Вариант {i}"></iframe></div><a class="op" href="v{i:02d}.html" target="_blank" rel="noopener">Открыть вариант {i} целиком ↗</a></article>''' for i, (t, line, _, _) in enumerate(V, 1))
open('index.html', 'w', encoding='utf-8').write('''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><title>«СМД+»: 20 вариантов нового сайта</title><link rel="stylesheet" href="b.css?v=1"><style>
body{background:#e9eef2;color:#16242d;font-family:Manrope}
.tp{max-width:760px;margin:0 auto;padding:22px 16px 10px}.tp h1{font:800 26px/1.15 Manrope}.tp p{color:#51636f;font-size:14.5px;margin-top:8px}
.nav{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}.nav a{width:38px;height:38px;border-radius:12px;background:#fff;display:flex;align-items:center;justify-content:center;text-decoration:none;font-weight:800;font-size:14px;color:#2a7fb8}
.it{max-width:760px;margin:0 auto;padding:18px 16px 8px}
.nm{display:flex;gap:12px;align-items:flex-start;margin-bottom:10px}.nm b{flex:none;width:44px;height:44px;border-radius:14px;background:#16242d;color:#fff;display:flex;align-items:center;justify-content:center;font:800 18px Unbounded}
.nm h2{font:800 17px/1.2 Manrope}.nm p{font-size:13.5px;color:#51636f;margin-top:3px;line-height:1.35}.nm p.src{color:#2a7fb8;font-size:12.5px}
.fr{border-radius:22px;overflow:hidden;background:#fff;box-shadow:0 10px 30px rgba(20,40,60,.12);height:680px}
.fr iframe{display:block;width:100%;height:100%;border:0}
.op{display:block;text-align:center;font-weight:700;font-size:14px;color:#2a7fb8;text-decoration:none;padding:10px}
.ft{text-align:center;font-size:12.5px;color:#6b7c88;padding:20px 16px 34px}
</style></head><body><header class="tp"><h1>«СМД+»: 20 вариантов нового сайта</h1><p>Первые экраны на настоящих текстах, ценах и фото клиники с cmd.spb.ru. В каждом — готовый блок с 21st.dev (Magic UI) или Uiverse, бесплатный для коммерческих сайтов (MIT); у номера подписано, что откуда. Выберите номер, который нравится, или скажите, что взять из нескольких.</p>
<nav class="nav">''' + ''.join(f'<a href="#v{i}">{i}</a>' for i in range(1, 21)) + '</nav></header>' + items + '<p class="ft">Показ от веб-агентства «Всети» · <a href="https://vseti-site.ru/">vseti-site.ru</a></p></body></html>')
print('ok')
