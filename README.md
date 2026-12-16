# Лендинг: приложения для мам и малышей

Одна страница: короткий заголовок и сразу карточки с кнопками «Скачать» — Bolahavo (Google Play, App Store и бот @baby_wearbot в одной карточке), Nozik — и место под новые.
Языки: узбекский (по умолчанию) и русский; переключатель вверху, `?lang=ru` сразу открывает русский.

Ссылки для Threads: `https://oldschoolroyale.github.io/#babies` и `#moms` открывают страницу с нужным фильтром.

Когда Nozik выйдет в Google Play: в `index.html` впишите ссылку в `NOZIK_PLAY_URL`.
Новое приложение: скопируйте карточку `<article class="card">`, `data-c` — категория (`baby`, `mom` или новая, плюс кнопка в `.filters`).

Хостинг: GitHub Pages, ветка `main`, корень.

## Статистика

Счётчик GoatCounter (без cookies), подключён в `<head>` строкой `data-goatcounter="https://bolahavo.goatcounter.com/count"`.
Каждая кнопка и ссылка наружу помечена `data-goatcounter-click="…"`: `bolahavo-google-play`, `bolahavo-app-store`,
`bolahavo-telegram-bot`, `nozik-google-play`, `email`, `privacy-…`. Посещения и клики видны в панели
https://bolahavo.goatcounter.com (вкладка с событиями). Новая кнопка — добавьте ей такой же атрибут с понятным именем.
Если код сайта в GoatCounter другой, поменяйте `bolahavo` в той строке.
