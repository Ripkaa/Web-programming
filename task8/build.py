from pathlib import Path
root = Path(__file__).resolve().parent
missions = {
    'box': ('Приёмка товара', 'Найдите вторую коробку с наушниками. Первая уже принята.', ['Мышь · 001','Наушники · 002 ✓','Наушники · 003'],2,'Проверьте название товара и отметку о приёмке.', 'Коробка 003 принята! Обе пары наушников на складе.'),
    'coffee': ('Заказ за столиком № 4', 'Гость попросил капучино. Эспрессо готов. Что добавить?', ['Взбитое молоко','Горячая вода','Лёд'],0,'Для капучино нужна нежная пена.', 'Капучино готов! Можно подавать.'),
    'wash': ('Финальный осмотр', 'На кузове остались разводы. Чем их убрать?', ['Пенная пушка','Щётка для дисков','Микрофибра'],2,'Подберите мягкую ткань для полировки.', 'Кузов сияет! Автомобиль готов к выдаче.')
}
import json
games = [
 ('box','Box to Box','Симулятор склада','В разработке','Погрузчик с коробками между стеллажами',
 'Примите поставку, отсканируйте коробки и наведите порядок на полках в симуляторе склада от первого лица.',
 'На складе шесть коробок разного размера. У двух одинаковый артикул — внутри одни и те же наушники. Как понять, какую из них вы уже приняли?',
 'Достаньте терминал клавишей T и наведите его на этикетку. У каждой коробки свой номер. Терминал запомнит его и не даст принять товар дважды. Сканировать можно прямо на полке или с коробкой в руках.',
 'Разверните крупную посылку узкой стороной и поставьте её на стеллаж. Мелкие коробки оставьте на столе для проверки. В прототипе 0.0.4 вы сами решаете, куда положить каждый товар.',
 'i3-8100','i5-10400','GTX 1050','GTX 1660',8,16,5),
 ('coffee','Daily Grind','Симулятор кофейни','Концепт','Кофемашина и чашка кофе у окна',
 'Откройте кофейню на углу, настройте помол и запомните, кто из соседей заказывает двойной эспрессо.',
 'В восемь утра у стойки уже трое гостей. Один торопится на автобус, второй ждёт капучино, а третий впервые пробует кофе и просит что-нибудь мягкое.',
 'Начните с помола. Если вода слишком быстро проходит через кофе, сделайте помол мельче и сварите новую порцию. Пока готовится эспрессо, взбейте молоко для капучино.',
 'После смены решите, на что потратить чаевые. Вторая кофемолка позволит держать два сорта зерна, а большая витрина вместит ещё один противень свежей выпечки.',
 'i3-6100','i5-8400','GTX 750 Ti','GTX 1050 Ti',4,8,3),
 ('wash','Foam Rush','Симулятор автомойки','Концепт','Красное купе в пене на автомойке',
 'Откройте собственную автомойку. Смойте дорожную грязь, очистите диски и верните блеск каждому кузову.',
 'В бокс заезжает красное купе после поездки за город. Под слоем глины почти не видно краски, а в колёсных арках застрял песок. С чего начать?',
 'Сбейте грязь широкой струёй и нанесите пену на кузов. Пока пена работает, смените насадку и пройдитесь по спицам дисков. Смывайте сверху вниз, чтобы не испачкать чистые двери.',
 'Включите боковые лампы и проверьте лак под углом. На свету проще заметить разводы. За выручку можно купить сушилку и брать заказы на большие машины.',
 'i3-9100','i5-11400','GTX 1050 Ti','RTX 2060',8,16,7)]
arrow='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h17m-7-7 7 7-7 7"/></svg>'
logo='<a class="brand" href="index.html"><img src="logo.svg" width="42" height="42" alt="">Ripka Studio</a>'
check='<button class="check"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M12 17v4m-5 0h10"/></svg>Проверить ПК</button>'
def card(g):
    key,name,genre,status,alt=g[:5]
    return f'''<a class="card" href="{key}.html">
    <img src="{key}.png" alt="{alt}" loading="lazy">
    <h3>{name} {arrow}</h3><span>{genre}</span></a>'''
def slide(g,i,home):
    key,name,genre,status,alt,lead=g[:6]
    href=key+'.html' if home else '#about'
    label='Об игре' if home else 'Игровой процесс'
    return f'''<article class="slide" {'hidden' if i else ''}>
    <img class="scene" src="{key}.png" alt="Концепт — {alt}" {'loading="lazy"' if i else 'fetchpriority="high"'}>
    <div class="wrap"><div class="status">{status}</div>
    <div class="title">{name}</div>
    <p>{lead}</p>
    <a class="cta" href="{href}">{label} {arrow}</a></div></article>'''
thumbs=''.join(f'<button class="thumb" aria-label="{g[1]}" aria-pressed="{str(i==0).lower()}"><img alt="" src="{g[0]}.png"></button>' for i,g in enumerate(games))
controls=f'''<div class="controls wrap">
<button aria-label="Предыдущая игра" id="prev">{arrow}</button>
<button aria-label="Следующая игра" id="next">{arrow}</button>
<b id="count">01</b><div class="track"></div>03
<div class="thumbs">{thumbs}</div></div>'''
for game in [None,*games]:
    home=game is None
    prefix='' if home else 'index.html'
    opts=''.join(f'<option value="{g[0]}" {"selected" if g==game else ""}>{g[1]}</option>' for g in games)
    if home:
        key='index'
        title='Инди-симуляторы на ПК'
        desc='Игры Ripka Studio для ПК. Попробуйте себя в роли кладовщика, бариста и владельца автомойки. Описания игр и системные требования.'
        hero=''.join(slide(g,i,True) for i,g in enumerate(games))
        hero=hero.replace('div class="title"','h1 class="title"',1).replace('Box to Box</div>','Box to Box</h1>',1)
        body=''
        heading='Наши игры'
    else:
        key,name,genre,status,alt,desc,intro,p1,p2,cpu,cpu2,gpu,gpu2,ram,ram2,disk=game
        title=f'{name} — {genre.lower()} на ПК'
        hero=slide(game,0,False).replace('div class="title"','h1 class="title"').replace(name+'</div>',name+'</h1>')
        rows=[('ОС','Windows 10 x64','Windows 11 x64'),('Процессор','Intel Core '+cpu,'Intel Core '+cpu2),('Видеокарта','GeForce '+gpu,'GeForce '+gpu2),('Память',f'{ram} ГБ',f'{ram2} ГБ'),('Диск',f'{disk} ГБ',f'{disk} ГБ SSD')]
        table=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a,b,c in rows)
        mission,question,choices,correct,hint,success=missions[key]
        actions=''.join(f'<button>{choice}</button>' for choice in choices)
        body=f'''<section id="about" class="wrap split"><div><h2>{genre}</h2><p>{intro}</p></div><div><p>{p1}</p><p>{p2}</p></div></section>
        <section class="wrap"><h2>Пробная смена</h2>
        <div class="demo" hidden data-answer="{correct}" data-hint="{hint}" data-success="{success}" style="background-image:url({key}.png)">
        <div class="mission"><div class="status">{name} / 01</div><h3>{mission}</h3>
        <p>{question}</p><div class="choices">{actions}</div><output></output><button class="again" hidden>Ещё раз</button></div></div>
        <button class="play"><img src="{key}-demo.jpg" alt="Скриншот демосцены — {mission}"><span class="cta">Начать смену</span></button>
        <small>Интерактивная миниатюра для сайта. Скриншот сделан в браузере, отдельно от основной игры.</small></section>
        <section class="wrap"><h2>Системные требования</h2><p>Предварительная оценка для ПК. Характеристики могут измениться к релизу.</p>
        <table><thead><tr><th>Компонент</th><th>Минимальные</th><th>Рекомендуемые</th></tr></thead><tbody>{table}</tbody></table>{check}</section>'''
        heading='Другие игры'
    (root / (key+'.html')).write_text(f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Ripka Studio</title>
<meta name="description" content="{desc}">
<link rel="icon" href="logo.svg">
<link rel="stylesheet" href="style.css">
<script defer src="limits.js"></script><script defer src="app.js"></script>
</head>
<body>
<header><div class="wrap">{logo}
<nav><a href="index.html" {'aria-current="page"' if home else ''}>Главная</a>
<a href="{prefix}#games">Игры</a><a href="{prefix}#studio">О студии</a></nav>{check}</div></header>
<main>
<div class="hero" aria-label="Игры Ripka Studio" role="region">
<div aria-live="polite">{hero}</div>
{controls if home else ''}</div>
{body}
<section class="wrap" id="games">
<h2>{heading}</h2>
<div class="cards">{''.join(card(g) for g in games if g!=game)}</div>
<small>Иллюстрации игр — концепт-арты. Внешний вид игр может измениться.</small>
</section>
{"""<section class="wrap split" id="studio"><h2>О студии</h2><div><p>Ripka Studio — независимая студия. Мы делаем симуляторы для ПК про работу, которую обычно видишь со стороны.</p><p>Всё началось с Box to Box и простого вопроса — как превратить приёмку коробок в игру? Теперь мы придумываем, как передать удовольствие от первой удачной чашки кофе и от идеально чистой машины.</p></div></section>""" if home else ''}
</main>
<footer class="wrap">{logo}<a href="#">Наверх ↑</a></footer>
<dialog aria-labelledby="modal"><form>
<button type="button" aria-label="Закрыть" id="close">×</button>
<h2 id="modal">Проверить ПК</h2>
<p>Сравните объём оперативной памяти и свободное место с требованиями игры.</p>
<label>Игра<select name="game">{opts}</select></label>
<label>Оперативная память, ГБ<input name="ram" type="number" min="0" required></label>
<label>Свободное место, ГБ<input name="disk" type="number" min="0" step="any" required></label>
<button class="cta">Сравнить</button>
<output></output>
</form></dialog>
</body></html>''',encoding='utf8')
(root / 'limits.js').write_text('const limits = '+json.dumps({g[0]:g[-3:] for g in games})+';',encoding='utf8')

