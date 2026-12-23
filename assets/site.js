// Общий скрипт страниц: язык (uz/ru) и ссылка на Nozik в Google Play.
// Когда Nozik выйдет в Google Play, впишите сюда ссылку — кнопки «Скачать» появятся на главной и на странице Nozik.
var NOZIK_PLAY_URL = "";

(function () {
  // Метка источника: ?ref= (короткая) или ?utm_source=. Без метки: откуда пришли, иначе site.
  // Уходит в Google Play (referrer виден в Play Console), App Store (кампания) и в бота (/stats → «Откуда пришли»).
  // Партнёру — ссылка ?ref=p_имя, например ?ref=p_mamalife.
  function findSource() {
    var params = new URLSearchParams(location.search);
    var tag = (params.get("ref") || params.get("utm_source") || "").toLowerCase();
    if (/^[a-z0-9_-]{1,40}$/.test(tag)) return tag;
    var from = "";
    try { from = new URL(document.referrer).hostname; } catch (e) {}
    if (/(^|\.)threads\.(net|com)$/.test(from)) return "th";
    if (/(^|\.)instagram\.com$/.test(from)) return "ig";
    return "site";
  }
  var source = findSource();
  // Бот знает эти метки и партнёров p_…; остальное для него — лендинг.
  var botTag = /^(th|ig|channel|friend|p_[a-z0-9_-]+)$/.test(source) ? source : "site";
  document.querySelectorAll('a[href^="https://play.google.com/store/apps/details"]').forEach(function (a) {
    var url = new URL(a.href);
    url.searchParams.set("referrer", "utm_source=" + source + "&utm_medium=landing");
    a.href = url.href;
  });
  // App Store: pt — наш номер издателя, ct — метка (до 30 знаков). Видно в App Store Connect → Analytics → Campaigns
  // после пяти установок по метке.
  document.querySelectorAll('a[href="https://apps.apple.com/app/id6840331461"]').forEach(function (a) {
    a.href = "https://apps.apple.com/app/apple-store/id6840331461?pt=129888510&ct=" + source.slice(0, 30) + "&mt=8";
  });
  document.querySelectorAll('a[href="https://t.me/baby_wearbot"]').forEach(function (a) { a.href += "?start=" + botTag; });

  var html = document.documentElement;
  var btns = document.querySelectorAll(".lang button");
  function setLang(l) {
    if (l !== "ru" && l !== "uz") l = "uz";
    html.lang = l;
    btns.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.set === l)); });
    try { localStorage.setItem("lang", l); } catch (e) {}
    // Ссылки между страницами несут язык с собой
    document.querySelectorAll("a[data-keep-lang]").forEach(function (a) {
      var base = a.getAttribute("data-href") || a.getAttribute("href");
      a.setAttribute("data-href", base);
      a.setAttribute("href", base.split("?")[0] + "?lang=" + l + (source === "site" ? "" : "&ref=" + source));
    });
  }
  var saved = null; try { saved = localStorage.getItem("lang"); } catch (e) {}
  var q = new URLSearchParams(location.search).get("lang");
  var nav = (navigator.language || "").toLowerCase().indexOf("ru") === 0 ? "ru" : "uz";
  setLang(q || saved || nav);
  btns.forEach(function (b) { b.addEventListener("click", function () { setLang(b.dataset.set); }); });

  if (NOZIK_PLAY_URL) {
    document.querySelectorAll("[data-nozik-play]").forEach(function (a) { a.href = NOZIK_PLAY_URL; a.hidden = false; });
    document.querySelectorAll("[data-nozik-soon]").forEach(function (e) { e.hidden = true; });
  }
})();
