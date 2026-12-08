// Menu mobile et sous-menus au clavier / au toucher. Aucun traceur, aucun appel externe.
(function () {
  var entete = document.getElementById('entete');
  if (!entete) return;
  var bouton = entete.querySelector('.bouton-menu');
  if (bouton) {
    bouton.addEventListener('click', function () {
      var ouvert = entete.classList.toggle('ouvert');
      bouton.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
      bouton.textContent = ouvert ? (bouton.dataset.fermer || 'Fermer') : (bouton.dataset.ouvrir || 'Menu');
    });
  }
  entete.querySelectorAll('.menu > button').forEach(function (b) {
    b.setAttribute('aria-expanded', 'false');
    b.addEventListener('click', function () {
      var menu = b.parentElement;
      var ouvert = menu.classList.toggle('ouvert');
      b.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
    });
  });
  // Fermer le menu mobile après un clic sur un lien d'ancre.
  entete.querySelectorAll('.nav a').forEach(function (a) {
    a.addEventListener('click', function () {
      entete.classList.remove('ouvert');
      if (bouton) { bouton.setAttribute('aria-expanded', 'false'); bouton.textContent = bouton.dataset.ouvrir || 'Menu'; }
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') entete.querySelectorAll('.menu.ouvert').forEach(function (m) { m.classList.remove('ouvert'); });
  });
})();
