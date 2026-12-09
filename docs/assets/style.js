var embutido = (location.search || "").indexOf("embed=1") !== -1;
if (embutido) {
  document.documentElement.classList.add("lorentz-embed");
  menuLorentzCliente();
}
var all_links = document.querySelectorAll("a");
for (var i = 0; i < all_links.length; i++) {
  var a = all_links[i];
  if (!a.hostname) continue;
  if (a.hostname != location.hostname) {
    a.target = "_blank";
  } else if (embutido && a.search.indexOf("embed=1") === -1) {
    a.search = (a.search ? a.search + "&" : "?") + "embed=1";
  }
}

function menuLorentzCliente() {
  var itens = document.querySelectorAll(".md-nav--primary .md-nav__item--nested");
  var secao = null;
  for (var i = 0; i < itens.length; i++) {
    var rotulo = itens[i].querySelector(".md-ellipsis");
    if (!rotulo) continue;
    if (rotulo.textContent.replace(/\s+/g, " ").trim() === "Lorentz Cliente") {
      secao = itens[i];
      break;
    }
  }
  if (!secao) return;

  var nav = document.createElement("nav");
  nav.className = "lorentz-embed-nav";
  nav.setAttribute("aria-label", "Lorentz Cliente");

  function adicionar(href, texto, ativo) {
    if (!href || !texto) return;
    var link = document.createElement("a");
    link.href = href;
    link.textContent = texto;
    if (ativo) link.setAttribute("aria-current", "page");
    nav.appendChild(link);
  }

  var capa = secao.querySelector(".md-nav__container > a");
  if (capa) {
    adicionar(
      capa.getAttribute("href"),
      "Introdução",
      capa.className.indexOf("md-nav__link--active") !== -1
    );
  }

  var lis = secao.querySelectorAll(":scope > nav > ul > li");
  for (var j = 0; j < lis.length; j++) {
    var link = lis[j].querySelector(":scope > a");
    if (!link) continue;
    var nome = link.querySelector(".md-ellipsis");
    adicionar(
      link.getAttribute("href"),
      nome ? nome.textContent.replace(/\s+/g, " ").trim() : "",
      lis[j].className.indexOf("md-nav__item--active") !== -1
    );
  }

  var destino = document.querySelector(".md-content__inner");
  if (destino && nav.children.length) destino.insertBefore(nav, destino.firstChild);
}
