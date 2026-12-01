// Britannia Pub : le thème de l'admin est soit « clair », soit « sombre ».
// (Exécuté avant le démarrage de l'admin : remplace l'ancien choix « système ».)
(function () {
  try {
    var t = localStorage.getItem("adminTheme");
    if (t !== "light" && t !== "dark") localStorage.setItem("adminTheme", "light");
  } catch (e) {}
})();
