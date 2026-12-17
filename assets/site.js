// Общий скрипт страниц: язык (uz/ru) и ссылка на Nozik в Google Play.
// Когда Nozik выйдет в Google Play, впишите сюда ссылку — кнопки «Скачать» появятся на главной и на странице Nozik.
var NOZIK_PLAY_URL = "";

(function () {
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
      a.setAttribute("href", base.split("?")[0] + "?lang=" + l);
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
