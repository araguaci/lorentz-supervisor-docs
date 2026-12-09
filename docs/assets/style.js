var embutido = (location.search || "").indexOf("embed=1") !== -1;
if (embutido) {
  document.documentElement.classList.add("lorentz-embed");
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
