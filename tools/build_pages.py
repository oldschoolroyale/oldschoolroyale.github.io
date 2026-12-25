#!/usr/bin/env python3
"""Собирает страницы Mevacham, Jajji и MamaQuest для сайта oldschoolroyale.github.io."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def L(uz, ru):
    return f'<span data-l="uz">{uz}</span><span data-l="ru">{ru}</span>'

PLAY = '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 2.6v18.8c0 .5.5.8.9.6l9.6-10-9.6-10c-.4-.2-.9.1-.9.6zm11.9 7.9 2.8-2.9-11.6-6.6 8.8 9.5zm0 3-8.8 9.5 11.6-6.6-2.8-2.9zm3.7-5.4-3 3.1 3 3.1 3.1-1.8c.9-.5.9-1.8 0-2.4l-3.1-2z"/></svg>'
APPLE = '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9 0 0-2.7-1-2.7-4.1zM13.9 5c.7-.9 1.2-2 1.1-3.2-1 0-2.3.7-3 1.6-.7.8-1.2 2-1.1 3.1 1.2.1 2.3-.6 3-1.5z"/></svg>'

def soon():
    return ('<div class="soon-row">'
            f'<span class="btn wait"><i></i>{PLAY}{L("Tez kunda Google Play’da","Скоро в Google Play")}</span>'
            f'<span class="btn wait"><i></i>{APPLE}{L("Tez kunda App Store’da","Скоро в App Store")}</span>'
            '</div>')

def feat(art_cls, art, h_uz, h_ru, p_uz, p_ru):
    return (f'<article class="feat"><div class="art {art_cls}" aria-hidden="true">{art}</div>'
            f'<div class="txt"><h3>{L(h_uz,h_ru)}</h3><p>{L(p_uz,p_ru)}</p></div></article>')

def page(p):
    slug = p['slug']
    return f'''<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<meta name="theme-color" content="{p['theme']}">
<meta property="og:type" content="website">
<meta property="og:title" content="{p['og_title']}">
<meta property="og:description" content="{p['og_desc']}">
<meta property="og:image" content="https://oldschoolroyale.github.io/assets/og-{slug}.png">
<meta property="og:url" content="https://oldschoolroyale.github.io/{slug}/">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../assets/{slug}.png" type="image/png">
<link rel="apple-touch-icon" href="../assets/{slug}.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/app-page.css">
<style>
  :root{{{p['vars']}}}
{p['css']}
</style>
<!-- Статистика: GoatCounter (без cookies). Посещения и клики по кнопкам (data-goatcounter-click) видны на bolahavo.goatcounter.com -->
<script data-goatcounter="https://bolahavo.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body>

<div class="top">
  <div class="wrap">
    <nav>
      <a class="home" href="../" data-keep-lang>
        <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="M15 5l-7 7 7 7"/></svg>
        {L("Barcha ilovalar","Все приложения")}
      </a>
      <div class="lang" role="group" aria-label="Til / Язык">
        <button type="button" data-set="uz">UZ</button>
        <button type="button" data-set="ru">RU</button>
      </div>
    </nav>
    <div class="hero">
      <div>
        <div class="brand">
          <img src="../assets/{slug}.png" alt="">
          <div><b>{p['name']}</b>{p['tag']}</div>
        </div>
        <h1>{p['h1']}</h1>
        <p class="lead">{p['lead']}</p>
        {soon()}
        <p class="note">{p['note']}</p>
      </div>
      <div class="stage" aria-hidden="true">
{p['stage']}
      </div>
    </div>
  </div>
</div>

<main class="wrap">
  <section>
    <p class="kicker">{L("Ilovada nima bor","Что умеет приложение")}</p>
    <h2>{p['h2']}</h2>
    <p class="intro">{p['intro']}</p>
    <div class="feats">
{p['feats']}
    </div>
  </section>

  <section>
    <div class="dl">
      {p['deco']}
      <div class="head">
        <h2>{p['dl_h']}</h2>
        <p>{p['dl_p']}</p>
      </div>
      {soon()}
      <p class="note" style="color:rgba(255,255,255,.85)">{L("Hozircha boshqa ilovalarimiz:","А пока наши другие приложения:")}
        <a href="../" data-keep-lang data-goatcounter-click="{slug}-page-to-hub" data-goatcounter-title="Страница {p['name']} → главная" style="color:#fff;font-weight:800">{L("hammasini koʻrish","смотреть все")} →</a></p>
    </div>
  </section>

  <p class="disc">{p['disc']}</p>
</main>

<footer class="wrap">
  <div>{L("Savol yoki taklif:","Вопрос или идея:")} <a href="mailto:bolahavoadmin@gmail.com" data-goatcounter-click="email" data-goatcounter-title="Почта bolahavoadmin@gmail.com">bolahavoadmin@gmail.com</a></div>
  <div class="links">
    <a href="../" data-keep-lang>{L("Barcha ilovalar","Все приложения")}</a>
{p['privacy']}
  </div>
</footer>

<script src="../assets/site.js"></script>
</body>
</html>
'''

PAGES = []

# ---------------- Mevacham ----------------
PAGES.append(dict(
  slug='mevacham', name='Mevacham',
  title='Mevacham — homiladorlik haftama-hafta · Малыш по неделям',
  desc='Mevacham: homiladorlik haftama-hafta. Bola qaysi mevaga oʻxshaydi, taxminiy boʻyi va vazni, har hafta bitta yangilik va ona uchun qisqa ishlar roʻyxati. Tez kunda.',
  theme='#FFF6EE',
  og_title='Mevacham — homiladorlik haftama-hafta',
  og_desc='На какой фрукт похож малыш на этой неделе. Скоро в Google Play и App Store.',
  vars='--c:#A93E2B;--accent:#D9603F;--ink:#3A2622;--muted:#765C52;--bg:#FFF9F4;--soft:#FBE0D3;--line:#F0C7B5;'
       '--hero:radial-gradient(120% 80% at 80% 10%,#FBE0D3 0,#FFF6EE 45%,#FFF9F4 100%);--dl:linear-gradient(160deg,#A93E2B,#C9583C);--screen:#FFF6EE',
  css='''  .week{font-size:12px;font-weight:800;color:var(--muted);text-align:center}
  .wk{font-size:30px;font-weight:800;color:var(--c);text-align:center;line-height:1.1}
  .fruit{width:150px;height:150px;margin:6px auto;border-radius:50%;background:radial-gradient(circle at 50% 60%,#FBE0D3,#F7C6B2);display:grid;place-items:center}
  .fruit img{width:120px}
  .sz{display:flex;gap:6px;justify-content:center;margin:6px 0 10px}
  .sz span{background:#fff;border-radius:12px;padding:6px 10px;font-size:11px;font-weight:700;color:var(--muted);box-shadow:0 4px 10px rgba(169,62,43,.08)}
  .sz b{display:block;font-size:14px;color:var(--c)}
  .card{background:#fff;border-radius:16px;padding:10px 12px;box-shadow:0 6px 14px rgba(169,62,43,.08);font-size:12px;font-weight:600;margin-top:8px}
  .card b{display:block;color:var(--c);font-size:12px;margin-bottom:2px}
  .todo{display:flex;align-items:center;gap:8px;font-size:12px;font-weight:600;margin:5px 0}
  .todo i{width:16px;height:16px;border-radius:5px;border:2px solid var(--line);flex:none}
  .todo.ok i{background:#2F6B45;border-color:#2F6B45}
  .boxes{display:flex;gap:10px;align-items:flex-end}
  .boxes img{width:84px}
  .boxes .q{width:84px;height:84px;border-radius:22px;background:#fff;display:grid;place-items:center;font-size:36px;font-weight:800;color:var(--line);box-shadow:0 10px 20px rgba(169,62,43,.12)}
  .feel{display:flex;flex-wrap:wrap;gap:6px}
  .feel span{font-size:11.5px;font-weight:700;padding:5px 9px;border-radius:999px;background:#FDEDE5;color:var(--c)}
  .sos{background:#FCE4E2;color:#A3212E;border-radius:16px;padding:10px 12px;font-weight:800;display:flex;align-items:center;gap:10px}
  .sos b{width:44px;height:44px;border-radius:50%;background:#A3212E;color:#fff;display:grid;place-items:center;font-size:14px;flex:none}
  .story{width:120px;height:190px;border-radius:18px;background:linear-gradient(180deg,#FBE0D3,#FFF6EE);box-shadow:0 14px 28px rgba(169,62,43,.18);display:grid;place-items:center;transform:rotate(-6deg);position:relative;z-index:1}
  .story img{width:80px}
  .story small{position:absolute;bottom:14px;font-size:11px;font-weight:800;color:var(--c)}''',
  tag=L('Homiladorlik haftama-hafta','Беременность по неделям'),
  h1=L('Bolangiz bu hafta qaysi mevaga oʻxshaydi?','На какой фрукт похож малыш на этой неделе?'),
  lead=L('Mevacham har hafta oʻlchami oʻxshash meva yoki sabzavotni koʻrsatadi va nima yangiligini qisqa aytib beradi.',
         'Mevacham каждую неделю показывает фрукт или овощ похожего размера и коротко рассказывает, что нового.'),
  note=L('Bepul · roʻyxatdan oʻtmasdan · oʻzbek, rus va ingliz tillarida','Бесплатно · без регистрации · на узбекском, русском и английском'),
  stage='''        <img class="float" style="width:100px;left:3%;top:8%;border-radius:26px" src="../assets/mevacham.png" alt="">
        <div class="phone"><div class="screen">
          <div class="notch"></div>
          <div class="week">''' + L('Sizning haftangiz','Ваша неделя') + '''</div>
          <div class="wk">''' + L('20-hafta','20 недель') + '''</div>
          <div class="fruit" style="position:relative"><img src="../assets/mevacham/box-base.webp" alt="" style="width:120px;position:absolute;bottom:12px"><img src="../assets/mevacham/box-lid.webp" alt="" style="width:120px;position:absolute;top:4px"></div>
          <div class="sz"><span>''' + L('boʻyi','рост') + '''<b>~25 ''' + L('sm','см') + '''</b></span><span>''' + L('vazni','вес') + '''<b>~300 ''' + L('g','г') + '''</b></span></div>
          <div class="card"><b>''' + L('Bu hafta yangi','Новое на этой неделе') + '''</b>''' + L('Bola harakatlarini sezishingiz mumkin.','Вы можете почувствовать первые шевеления.') + '''</div>
          <div class="card"><b>''' + L('Onaga ishlar','Что сделать маме') + '''</b>
            <div class="todo ok"><i></i>''' + L('Shifokor qabuliga yozilish','Записаться к врачу') + '''</div>
            <div class="todo"><i></i>''' + L('Koʻproq suv ichish','Пить больше воды') + '''</div>
          </div>
        </div></div>''',
  h2=L('Har hafta kichik kashfiyot','Каждая неделя как маленькое открытие'),
  intro=L('Muddatni bir marta kiriting, qolganini Mevacham oʻzi hisoblaydi.','Укажите срок один раз, остальное Mevacham посчитает сам.'),
  feats='\n'.join([
    feat('', '<div class="ui" style="text-align:center"><div class="h">' + L('Hafta mevasi','Фрукт недели') + '</div><img src="../assets/mevacham.png" alt="" style="width:88px;margin:0 auto;border-radius:22px"><div class="sz" style="margin-bottom:0"><span>' + L('boʻyi','рост') + '<b>~25 ' + L('sm','см') + '</b></span><span>' + L('vazni','вес') + '<b>~300 ' + L('g','г') + '</b></span></div></div>',
         'Hafta mevasi va oʻlchami','Фрукт недели и размер',
         'Koʻknori urugʻidan katta tarvuzgacha. Taxminiy boʻyi, 14-haftadan boshlab vazni ham.',
         'От макового зерна до крупного арбуза. Примерный рост, а с 14-й недели и вес.'),
    feat('', '<div class="boxes"><img src="../assets/mevacham/box-base.webp" alt=""><div class="q">?</div><img src="../assets/mevacham/box-lid.webp" alt=""></div>',
         'Har hafta syurpriz','Каждая неделя с сюрпризом',
         'Keyingi hafta mevasi qutichada turadi va oʻz kunida ochiladi. Oʻtgan haftalarga qaytish mumkin.',
         'Фрукт следующей недели лежит в коробочке и откроется в свой день. К прошедшим неделям можно вернуться.'),
    feat('', '<div class="ui"><div class="h">' + L('Oʻzingizni qanday his qilasiz','Как вы себя чувствуете') + '</div><div class="feel"><span>' + L('Birinchi tepishlar','Первые пиночки') + '</span><span>' + L('Jigʻildon qaynashi','Изжога') + '</span><span>' + L('Bel charchashi','Усталая спина') + '</span></div></div>',
         'Ona nimalarni his qilishi mumkin','Что может чувствовать мама',
         'Har hafta bola haqida bitta yangilik va sizda nima oʻzgarishi mumkinligi.',
         'Одна новость о малыше на каждую неделю и что может измениться у вас.'),
    feat('', '<div class="ui"><div class="h">' + L('Onaga ishlar','Что сделать маме') + '</div><div class="todo ok"><i></i>' + L('Qon tahlili topshirish','Сдать анализ крови') + '</div><div class="todo ok"><i></i>' + L('Vitaminlar','Витамины') + '</div><div class="todo"><i></i>' + L('Kechki sayr','Вечерняя прогулка') + '</div></div>',
         'Qisqa ishlar roʻyxati va maqolalar','Список дел и статьи',
         'Bajarilganini belgilang. Ovqatlanish, harakat, uyqu va tugʻruqqa tayyorgarlik haqida qisqa maqolalar.',
         'Отмечайте сделанное. Короткие статьи о питании, движении, сне и подготовке к родам.'),
    feat('', '<div class="story"><img src="../assets/mevacham.png" alt="" style="border-radius:20px"><small>Mevacham</small></div>',
         'Yaqinlaringiz bilan ulashing','Поделитесь с близкими',
         'Hafta mevasi tushirilgan rasmni yuboring. Undagi muddatni yashirish mumkin.',
         'Отправьте картинку с фруктом недели. Срок на ней можно скрыть.'),
    feat('', '<div class="ui"><div class="sos"><b>103</b>' + L('Shoshilinch shifokorga borish kerak boʻlgan belgilar','Когда срочно к врачу') + '</div></div>',
         'Sokin va ortiqchasiz','Спокойно и без лишнего',
         'Roʻyxatdan oʻtishsiz, muddat telefoningizda saqlanadi. «103» tugmasi doim yoningizda.',
         'Без регистрации, срок хранится на телефоне. Кнопка «103» всегда рядом.'),
  ]),
  deco='<img class="deco" src="../assets/mevacham/box-lid.webp" alt="" aria-hidden="true">',
  dl_h=L('Mevacham tez orada chiqadi','Mevacham скоро выйдет'),
  dl_p=L('Google Play va App Store’da paydo boʻlishi bilan shu yerda yuklab olish tugmalari chiqadi.','Как только приложение появится в Google Play и App Store, здесь будут кнопки «Скачать».'),
  disc=L('Boʻy va vazn taxminiy: har bir bola oʻzicha oʻsadi. Mevacham tashxis qoʻymaydi va shifokor maslahati oʻrnini bosmaydi. Biror narsa bezovta qilsa, shifokorga murojaat qiling yoki 103 ga qoʻngʻiroq qiling.',
         'Рост и вес примерные: каждый малыш растёт по-своему. Mevacham не ставит диагноз и не заменяет врача. Если что-то беспокоит, обратитесь к врачу или звоните 103.'),
  privacy='    <a href="https://oldschoolroyale.github.io/Mevacham-legal/" target="_blank" rel="noopener" data-goatcounter-click="privacy-mevacham" data-goatcounter-title="Mevacham: конфиденциальность">' + L('Maxfiylik siyosati','Конфиденциальность') + '</a>',
))

# ---------------- Jajji ----------------
PAGES.append(dict(
  slug='jajji', name='Jajji',
  title='Jajji — chaqaloq kundaligi · Дневник малыша',
  desc='Jajji: chaqaloq kundaligi. Ovqatlantirish, uyqu, taglik va sut sogʻish bitta tasmada. Kechasi bir qoʻl bilan qulay, internetsiz ishlaydi. Tez kunda.',
  theme='#F4EEF8',
  og_title='Jajji — chaqaloq kundaligi',
  og_desc='Дневник малыша: кормления, сон и подгузники в одном месте. Скоро в Google Play и App Store.',
  vars='--c:#5A3CC4;--accent:#E8527A;--ink:#2B2333;--muted:#6B6276;--bg:#FBF9FD;--soft:#F4EEF8;--line:#D6CAF2;'
       '--hero:radial-gradient(120% 80% at 80% 10%,#E6DCFB 0,#F4EEF8 45%,#FBF9FD 100%);--dl:linear-gradient(160deg,#5A3CC4,#7B5BE0);--screen:#FFF8F1',
  css='''  .kid{display:flex;align-items:center;gap:10px;margin-bottom:10px}
  .kid img{width:40px;height:40px;border-radius:12px}
  .kid b{display:block;font-size:14px;color:var(--ink)}
  .kid small{font-size:11px;font-weight:700;color:var(--muted)}
  .ev{display:flex;align-items:center;gap:10px;background:#fff;border-radius:14px;padding:8px 10px;margin-bottom:6px;box-shadow:0 4px 10px rgba(90,60,196,.07)}
  .ev i{width:30px;height:30px;border-radius:10px;display:grid;place-items:center;font-style:normal;font-size:15px;flex:none}
  .ev b{font-size:12px;display:block}
  .ev small{font-size:10.5px;color:var(--muted);font-weight:700}
  .ev .t{margin-left:auto;font-size:11px;font-weight:800;color:var(--muted)}
  .f i{background:#FFE4EC}.s i{background:#E6DCFB}.d i{background:#E2F3EA}.p i{background:#FFF0D9}
  .tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:10px}
  .tiles span{background:var(--c);color:#fff;border-radius:14px;height:52px;display:grid;place-items:center;font-size:20px}
  .tiles span:nth-child(2){background:#7B5BE0}.tiles span:nth-child(3){background:#2E9E6A}.tiles span:nth-child(4){background:#E8527A}
  .big{display:grid;grid-template-columns:1fr 1fr;gap:8px;width:min(80%,240px)}
  .big span{height:70px;border-radius:20px;display:grid;place-items:center;font-size:28px;color:#fff;box-shadow:0 10px 20px rgba(90,60,196,.25)}
  .moon{position:absolute;left:10%;top:12%;width:56px;height:56px;border-radius:50%;box-shadow:14px -6px 0 0 #FFE08A;transform:rotate(-20deg)}
  .langs{display:flex;gap:6px;flex-wrap:wrap;justify-content:center}
  .langs span{background:#fff;border-radius:999px;padding:6px 12px;font-size:13px;font-weight:800;color:var(--c);box-shadow:0 6px 14px rgba(90,60,196,.12)}
  .lock{width:84px;height:84px;border-radius:26px;background:linear-gradient(160deg,#7B5BE0,#5A3CC4);display:grid;place-items:center;box-shadow:0 18px 30px rgba(90,60,196,.3)}''',
  tag=L('Chaqaloq kundaligi','Дневник малыша'),
  h1=L('Hammasini yodda tutish shart emas','Меньше держать в голове'),
  lead=L('Ovqatlantirish, uyqu, taglik va sut sogʻish bitta tasmada. Oxirgi marta qachon boʻlganini bir qarashda bilasiz.',
         'Кормления, сон, подгузники и сцеживание в одной ленте. С одного взгляда видно, когда было в последний раз.'),
  note=L('Bepul · oʻzbek (lotin va kirill), rus va ingliz tillarida','Бесплатно · на узбекском (латиница и кириллица), русском и английском'),
  stage='''        <img class="float" style="width:96px;left:4%;top:10%" src="../assets/jajji.png" alt="" >
        <div class="phone"><div class="screen">
          <div class="notch"></div>
          <div class="kid"><img src="../assets/jajji.png" alt=""><div><b>Malika</b><small>''' + L('3 oylik','3 месяца') + '''</small></div></div>
          <div class="h" style="font-size:12px;font-weight:800;color:var(--muted);margin-bottom:6px">''' + L('Bugun','Сегодня') + '''</div>
          <div class="ev f"><i>🍼</i><div><b>''' + L('Ovqatlantirish','Кормление') + '''</b><small>''' + L('15 daqiqa','15 минут') + '''</small></div><span class="t">14:20</span></div>
          <div class="ev s"><i>🌙</i><div><b>''' + L('Uyqu','Сон') + '''</b><small>''' + L('1 soat 40 daq','1 ч 40 мин') + '''</small></div><span class="t">12:30</span></div>
          <div class="ev d"><i>🧷</i><div><b>''' + L('Taglik','Подгузник') + '''</b><small>''' + L('hoʻl','мокрый') + '''</small></div><span class="t">12:10</span></div>
          <div class="ev p"><i>🥛</i><div><b>''' + L('Sogʻish','Сцеживание') + '''</b><small>90 ''' + L('ml','мл') + '''</small></div><span class="t">10:45</span></div>
          <div class="tiles"><span>🍼</span><span>🌙</span><span>🧷</span><span>🥛</span></div>
        </div></div>''',
  h2=L('Farzandingizning butun kuni bir joyda','Весь день малыша в одном месте'),
  intro=L('Yozish bir bosishda, kechasi ham. Ertalab tunda nima boʻlganini koʻrasiz.','Запись в одно касание, даже ночью. Утром видно, как прошла ночь.'),
  feats='\n'.join([
    feat('', '<div class="ui"><div class="ev f" style="box-shadow:none;background:#FFF6F8"><i>🍼</i><div><b>' + L('Ovqatlantirish','Кормление') + '</b><small>' + L('chap koʻkrak · 12 daq','левая грудь · 12 мин') + '</small></div></div><div class="ev s" style="box-shadow:none;background:#F7F3FE;margin:0"><i>🌙</i><div><b>' + L('Uyqu','Сон') + '</b><small>' + L('hozir uxlayapti','спит сейчас') + '</small></div></div></div>',
         'Ovqatlantirish va uyqu','Кормления и сон',
         'Qachon va qancha vaqt ovqatlangani, qancha uxlagani. Oxirgi marta qachon boʻlganini darhol koʻrasiz.',
         'Когда и сколько ел, сколько спал. Сразу видно, когда было в последний раз.'),
    feat('', '<div class="ui"><div class="ev d" style="box-shadow:none;background:#F2FAF5"><i>🧷</i><div><b>' + L('Taglik','Подгузник') + '</b><small>' + L('hoʻl va iflos','мокрый и грязный') + '</small></div></div><div class="ev p" style="box-shadow:none;background:#FFF9EF;margin:0"><i>🥛</i><div><b>' + L('Sogʻish','Сцеживание') + '</b><small>90 ' + L('ml','мл') + '</small></div></div></div>',
         'Taglik va sut sogʻish','Подгузники и сцеживание',
         'Hammasi bitta tasmada, kun boʻyicha. Shifokor soʻrasa, aniq javob berasiz.',
         'Всё в одной ленте по дням. Если врач спросит, ответ будет под рукой.'),
    feat('', '<div class="moon"></div><div class="big"><span style="background:#5A3CC4">🍼</span><span style="background:#7B5BE0">🌙</span><span style="background:#2E9E6A">🧷</span><span style="background:#E8527A">🥛</span></div>',
         'Kechasi ham qulay','Удобно и ночью',
         'Katta tugmalar, bir qoʻl bilan bosish oson. Chaqaloq qoʻlingizda boʻlsa ham yozib qoʻyasiz.',
         'Крупные кнопки, хватает одной руки. Можно записать, даже когда малыш на руках.'),
    feat('', '<div class="lock"><svg width="40" height="40" viewBox="0 0 24 24"><path fill="#fff" d="M12 2a5 5 0 0 0-5 5v3H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8a2 2 0 0 0-2-2h-1V7a5 5 0 0 0-5-5zm-3 8V7a3 3 0 1 1 6 0v3H9z"/></svg></div>',
         'Roʻyxatdan oʻtmasdan','Без регистрации',
         'Internetsiz ishlaydi, yozuvlar telefoningizda saqlanadi.',
         'Работает без интернета, записи хранятся на вашем телефоне.'),
    feat('', '<div class="langs"><span>Oʻzbekcha</span><span>Ўзбекча</span><span>Русский</span><span>English</span></div>',
         'Oʻz tilingizda','На вашем языке',
         'Oʻzbek tilida lotin va kirill yozuvida, shuningdek rus va ingliz tillarida.',
         'Узбекский на латинице и кириллице, а также русский и английский.'),
  ]),
  deco='<img class="deco" src="../assets/jajji.png" alt="" aria-hidden="true" style="border-radius:28px;width:120px;right:16px;top:16px">',
  dl_h=L('Jajji tez orada chiqadi','Jajji скоро выйдет'),
  dl_p=L('Google Play va App Store’da paydo boʻlishi bilan shu yerda yuklab olish tugmalari chiqadi.','Как только приложение появится в Google Play и App Store, здесь будут кнопки «Скачать».'),
  disc=L('Jajji kundalik yuritish uchun. U tashxis qoʻymaydi va shifokor oʻrnini bosmaydi.','Jajji нужен для записей. Он не ставит диагнозы и не заменяет врача.'),
  privacy='    <a href="https://oldschoolroyale.github.io/jajji-legal/uz/privacy.html" target="_blank" rel="noopener" data-l="uz" data-goatcounter-click="privacy-jajji" data-goatcounter-title="Jajji: конфиденциальность">Maxfiylik siyosati</a>\n'
          '    <a href="https://oldschoolroyale.github.io/jajji-legal/ru/privacy.html" target="_blank" rel="noopener" data-l="ru" data-goatcounter-click="privacy-jajji" data-goatcounter-title="Jajji: конфиденциальность">Конфиденциальность</a>',
))

# ---------------- MamaQuest ----------------
PAGES.append(dict(
  slug='mamaquest', name='MamaQuest',
  title='MamaQuest — onalar viktorinasi · Викторины для мам',
  desc='MamaQuest: sikl, homiladorlik va bolaning birinchi yili haqida qisqa viktorinalar. Har javobdan keyin izoh, manbali maqolalar, ochko va kunlar seriyasi. Tez kunda.',
  theme='#F4F8EE',
  og_title='MamaQuest — onalar viktorinasi',
  og_desc='Короткие викторины о цикле, беременности и первом годе малыша. Скоро в Google Play и App Store.',
  vars='--c:#1F6B45;--accent:#E0A100;--ink:#17261C;--muted:#55645A;--bg:#F8FBF4;--soft:#E3F2D3;--line:#B9DCA0;'
       '--hero:radial-gradient(120% 80% at 80% 10%,#D9F0BF 0,#F4F8EE 45%,#F8FBF4 100%);--dl:linear-gradient(160deg,#1F6B45,#2E8A5A);--screen:#F4F8EE',
  css='''  .stats{display:flex;justify-content:space-between;font-size:12px;font-weight:800;color:var(--muted);margin-bottom:8px}
  .task{background:#FFF3C4;border-radius:16px;padding:10px 12px;font-size:12px;font-weight:700;color:#6B5200;margin-bottom:10px}
  .task b{display:block;font-size:13px}
  .bar{height:6px;border-radius:4px;background:#F3E3A0;margin-top:6px;overflow:hidden}.bar i{display:block;height:100%;width:33%;background:#E0A100}
  .stagec{background:var(--c);color:#fff;border-radius:16px;padding:10px 12px;font-size:11px;font-weight:700;margin-bottom:12px}
  .stagec b{display:block;font-size:15px}
  .path{position:relative;height:200px}
  .node{position:absolute;width:52px;height:52px;border-radius:50%;display:grid;place-items:center;font-size:20px;font-weight:800}
  .node.done{background:#3FA36A;color:#fff;box-shadow:0 5px 0 #2A7A4C}
  .node.now{background:#B9E769;color:#1F4A0E;box-shadow:0 5px 0 #7FB23A;width:62px;height:62px}
  .node.lock{background:#E1E8D7;color:#8A9A8E;box-shadow:0 5px 0 #C5CFB9}
  .q{font-size:14px;font-weight:800;margin-bottom:8px;color:var(--ink)}
  .opts{display:grid;grid-template-columns:1fr 1fr;gap:6px}
  .opts span{border:2px solid #E1E8D7;border-radius:12px;padding:8px;font-size:11.5px;font-weight:700}
  .opts .ok{border-color:#3FA36A;background:#F1F9E6;color:#1F6B45}
  .exp{margin-top:8px;font-size:11.5px;font-weight:600;color:var(--muted);background:#F1F9E6;border-radius:10px;padding:7px 9px}
  .art-row{display:flex;gap:8px;align-items:center;margin:6px 0;font-size:12px;font-weight:700}
  .art-row i{width:30px;height:30px;border-radius:9px;background:var(--soft);flex:none;display:grid;place-items:center;font-style:normal}
  .art-row small{display:block;color:var(--muted);font-weight:600;font-size:10.5px}
  .ring{width:110px;height:110px;border-radius:50%;background:conic-gradient(#3FA36A 0 100%);display:grid;place-items:center}
  .ring span{width:84px;height:84px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:24px;font-weight:800;color:var(--c)}
  .pills{display:flex;gap:6px;justify-content:center;margin-top:10px}
  .pills span{background:#fff;border-radius:999px;padding:5px 10px;font-size:12px;font-weight:800;box-shadow:0 4px 10px rgba(31,107,69,.12)}
  .rev{display:flex;gap:6px}
  .rev span{flex:1;text-align:center;background:#fff;border-radius:14px;padding:10px 4px;font-size:11px;font-weight:700;color:var(--muted);box-shadow:0 4px 10px rgba(31,107,69,.1)}
  .rev b{display:block;font-size:18px;color:var(--c)}
  .sts{display:flex;flex-direction:column;gap:6px}
  .sts span{background:#fff;border-radius:12px;padding:7px 10px;font-size:12px;font-weight:700;box-shadow:0 4px 10px rgba(31,107,69,.08)}
  .sts .on{background:var(--c);color:#fff}''',
  tag=L('Onalar viktorinasi','Викторины для мам'),
  h1=L('Onalik haqida kuniga bir necha daqiqada','О материнстве за несколько минут в день'),
  lead=L('MamaQuest muhim mavzularni tushunarli izohli qisqa va samimiy viktorinalarga aylantiradi.',
         'MamaQuest превращает важные темы в короткие и добрые викторины с понятными объяснениями.'),
  note=L('Bepul · oʻzbek, rus va ingliz tillarida · 16 yoshdan','Бесплатно · на узбекском, русском и английском · с 16 лет'),
  stage='''        <img class="float" style="width:96px;right:2%;top:8%;border-radius:26px" src="../assets/mamaquest.png" alt="">
        <div class="phone"><div class="screen">
          <div class="notch"></div>
          <div class="stats"><span>''' + L('12-hafta','12 неделя') + '''</span><span>🔥 3 · ⭐ 250</span></div>
          <div class="task"><b>''' + L('Kun topshirigʻi','Задание дня') + '''</b>''' + L('Uchta qisqa savol','Три коротких вопроса') + '''<div class="bar"><i></i></div></div>
          <div class="stagec">''' + L('1-bosqich','Этап 1') + '''<b>''' + L('Farzand kutyapman','Жду малыша') + '''</b></div>
          <div class="path">
            <div class="node done" style="left:30px;top:0">✓</div>
            <div class="node now" style="left:100px;top:52px">▶</div>
            <div class="node lock" style="left:44px;top:128px">🔒</div>
            <div class="node lock" style="left:132px;top:150px">🏆</div>
          </div>
        </div></div>''',
  h2=L('Qadamma-qadam oʻrganing','Учитесь шаг за шагом'),
  intro=L('Hozir siz uchun muhim mavzudan boshlaymiz. Qolganlari ham ochiq.','Начнём с темы, которая важна сейчас. Остальные тоже открыты.'),
  feats='\n'.join([
    feat('', '<div class="ui"><div class="h">' + L('Bosqichingizni tanlang','Выберите свой этап') + '</div><div class="sts"><span>' + L('Sikl va salomatlik','Цикл и здоровье') + '</span><span class="on">' + L('Farzand kutyapman','Жду малыша') + '</span><span>' + L('Bolaning birinchi yili','Первый год малыша') + '</span></div></div>',
         'Oʻz bosqichingiz','Свой этап',
         'Sikl va salomatlik, homiladorlikni rejalashtirish, farzand kutish yoki bolaning birinchi yili.',
         'Цикл и здоровье, планирование беременности, ожидание малыша или первый год малыша.'),
    feat('', '<div class="ui"><div class="q">' + L('UTT apparati rasmni nima yordamida oladi?','С помощью чего аппарат УЗИ получает картинку?') + '</div><div class="opts"><span>' + L('Rentgen','Рентген') + '</span><span class="ok">' + L('Tovush toʻlqinlari','Звуковые волны') + '</span></div><div class="exp">' + L('Toʻgʻri! UTT xavfsiz tovush toʻlqinlaridan foydalanadi.','Верно! УЗИ работает на безопасных звуковых волнах.') + '</div></div>',
         'Har javobdan keyin izoh','Объяснение после каждого ответа',
         'Qisqa va samimiy savollar. Xato qilsangiz ham, nima uchun ekanini darhol bilib olasiz.',
         'Короткие и добрые вопросы. Даже при ошибке сразу понятно, почему.'),
    feat('', '<div class="ui"><div class="h">' + L('Maqolalar','Статьи') + '</div><div class="art-row"><i>🤰</i><div>' + L('Homiladorlik: kutilmaydigan belgilar','Беременность: признаки, с которыми не ждут') + '<small>' + L('2 daqiqa','2 мин') + '</small></div></div><div class="art-row"><i>🥗</i><div>' + L('Homiladorlikda ovqatlanish','Еда при беременности') + '<small>' + L('2 daqiqa','2 мин') + '</small></div></div></div>',
         'Manbali maqolalar','Статьи с источниками',
         'Qisqa maqolalar va homiladorlikdagi muhim belgilar roʻyxati doim qoʻl ostida.',
         'Короткие статьи и «Важные признаки» при беременности всегда под рукой.'),
    feat('', '<div><div class="ring" style="margin:0 auto"><span>5/5</span></div><div class="pills"><span>⭐ +250</span><span>🔥 ' + L('Seriya: 3','Серия: 3') + '</span></div></div>',
         'Ochko va kunlar seriyasi','Очки и серия дней',
         'Toʻgʻri javoblar uchun ochko toʻplang va yangi darajalarga koʻtariling. Bir kun oʻtkazsangiz, muzlatish yordam beradi.',
         'Получайте очки за верные ответы и растите по рангам. Пропустили день, выручит заморозка.'),
    feat('', '<div class="ui"><div class="h">' + L('Xatolar ustida ishlash','Работа над ошибками') + '</div><div class="rev"><span><b>1</b>' + L('kun','день') + '</span><span><b>3</b>' + L('kun','дня') + '</span><span><b>7</b>' + L('kun','дней') + '</span></div></div>',
         'Xatolar qaytadi','Ошибки возвращаются',
         'Notoʻgʻri javob berilgan savollar 1, 3 va 7 kundan keyin yana chiqadi, shunda bilim yodda qoladi.',
         'Вопросы с ошибками вернутся через 1, 3 и 7 дней, чтобы знания закрепились.'),
    feat('', '<div class="ui" style="text-align:center"><svg width="40" height="40" viewBox="0 0 24 24" style="margin:0 auto 6px;display:block"><path fill="#1F6B45" d="M12 2a5 5 0 0 0-5 5v3H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8a2 2 0 0 0-2-2h-1V7a5 5 0 0 0-5-5zm-3 8V7a3 3 0 1 1 6 0v3H9z"/></svg><div class="h" style="margin:0">' + L('Maʼlumotlar telefonda','Данные на телефоне') + '</div></div>',
         'Maʼlumotlaringiz sizda','Ваши данные у вас',
         'Bosqich va homiladorlik haftasi telefonda saqlanadi, ularni hech kimga bermaymiz. Maʼlumotlarni sozlamalarda oʻchirish mumkin.',
         'Этап и срок хранятся на телефоне, мы никому их не передаём. Данные можно удалить в настройках.'),
  ]),
  deco='<img class="deco" src="../assets/mamaquest.png" alt="" aria-hidden="true" style="border-radius:28px;width:120px;right:16px;top:16px">',
  dl_h=L('MamaQuest tez orada chiqadi','MamaQuest скоро выйдет'),
  dl_p=L('Google Play va App Store’da paydo boʻlishi bilan shu yerda yuklab olish tugmalari chiqadi.','Как только приложение появится в Google Play и App Store, здесь будут кнопки «Скачать».'),
  disc=L('MamaQuest oʻrganish uchun yaratilgan. U tibbiy vosita emas, tashxis qoʻymaydi va shifokor oʻrnini bosmaydi. Biror narsa bezovta qilsa, shifokorga murojaat qiling.',
         'MamaQuest создан для обучения. Это не медицинское изделие: приложение не ставит диагноз и не заменяет врача. Если что-то беспокоит, обратитесь к врачу.'),
  privacy='    <a href="https://mamaquest-54a94.web.app/privacy" target="_blank" rel="noopener" data-goatcounter-click="privacy-mamaquest" data-goatcounter-title="MamaQuest: конфиденциальность">' + L('Maxfiylik siyosati','Конфиденциальность') + '</a>',
))

for p in PAGES:
    d = os.path.join(ROOT, p['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(page(p))
    print('wrote', p['slug'])
