// LINK DA LOJA: cole o endereço do jogo na Google Play entre as aspas e salve.
// Exemplo: var LINK_PLAY_STORE = "https://play.google.com/store/apps/details?id=nome.do.jogo";
// Enquanto estiver vazio, o botão aparece como "Em breve na Google Play" e não abre nada.
var LINK_PLAY_STORE = "";

(function () {
  var link = LINK_PLAY_STORE.trim();
  if (link.indexOf("https://play.google.com/") !== 0) return;
  document.querySelectorAll("a.loja").forEach(function (b) {
    b.href = link;
    b.target = "_blank";
    b.rel = "noopener";
    b.removeAttribute("aria-disabled");
    b.querySelector("span").textContent = b.getAttribute("data-baixar");
  });
})();
