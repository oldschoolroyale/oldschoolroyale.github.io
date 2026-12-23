# Сайт приложений для мам и малышей

Три страницы:

- `/` — главная: карточки приложений с быстрыми кнопками «Скачать» и ссылками на страницы.
- `/bolahavo/` — страница Bolahavo: описание, функции, Google Play, App Store и бот @baby_wearbot.
- `/nozik/` — страница Nozik: описание, функции, «Скоро в Google Play».

Языки: узбекский (по умолчанию) и русский; переключатель вверху, `?lang=ru` сразу открывает русский.
Логика языка общая для всех страниц — `assets/site.js`.

Ссылки для Threads: `https://oldschoolroyale.github.io/bolahavo/` и `https://oldschoolroyale.github.io/nozik/`
(для русской версии добавьте `?lang=ru`). Главная с фильтром: `/#babies` и `/#moms`.
Картинки для превью ссылок: `assets/og-bolahavo.png`, `assets/og-nozik.png`, `assets/og.png` (главная).

Когда Nozik выйдет в Google Play: в `assets/site.js` впишите ссылку в `NOZIK_PLAY_URL` — кнопки «Скачать» появятся на главной и на странице Nozik.
Новое приложение: скопируйте папку `nozik/` как образец страницы и карточку `<article class="card">` на главной
(`data-c` — категория: `baby`, `mom` или новая, плюс кнопка в `.filters`).

Хостинг: GitHub Pages, ветка `main`, корень.

## Статистика

Счётчик GoatCounter (без cookies) подключён в `<head>` каждой страницы строкой `data-goatcounter="https://bolahavo.goatcounter.com/count"`.
Каждая кнопка и ссылка наружу помечена `data-goatcounter-click="…"`:

- главная: `bolahavo-google-play`, `bolahavo-app-store`, `bolahavo-telegram-bot`, `nozik-google-play`,
  `hub-to-bolahavo-page`, `hub-to-nozik-page`;
- страница Bolahavo: `bolahavo-page-google-play`, `bolahavo-page-app-store`, `bolahavo-page-telegram-bot`;
- страница Nozik: `nozik-page-google-play`, `nozik-page-to-bolahavo`;
- везде: `email`, `privacy-bolahavo`, `privacy-nozik`.

Посещения по страницам и клики видны в панели https://bolahavo.goatcounter.com.
Новая кнопка — добавьте ей такой же атрибут с понятным именем.

### Метки источников

`?ref=метка` (или `?utm_source=`) в ссылке на лендинг уходит дальше: в Google Play (`referrer`, видно в Play Console), в App Store (`ct`, видно в Analytics → Campaigns после 5 установок) и в бота
(`?start=`, видно в `/stats`). Пример для партнёра: `https://oldschoolroyale.github.io/bolahavo/?ref=p_mamalife`.
Без метки источник определяется по сайту, откуда пришли (Threads, Instagram), иначе `site`. В App Store метка пока не передаётся:
нужен provider token из App Store Connect.
