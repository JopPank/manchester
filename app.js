// Bistro-Pub Manchester — demo interactions
(function () {
  const html = document.documentElement;
  const toggle = document.getElementById('langToggle');
  const burger = document.getElementById('navBurger');
  const nav = document.getElementById('mainNav');

  const titles = {
    fr: 'Bistro-Pub Manchester — Pub sportif & cuisine gourmande à Chelsea',
    en: 'Bistro-Pub Manchester — Sports pub with a gourmet kitchen in Chelsea'
  };

  function setLang(lang) {
    html.setAttribute('data-lang', lang);
    html.setAttribute('lang', lang);
    toggle.textContent = lang === 'fr' ? 'EN' : 'FR';
    document.title = titles[lang];
    var fullMenu = document.getElementById('fullMenuLink');
    if (fullMenu) fullMenu.href = 'https://www.bistropubmanchester.com/' + lang + '/menu';
    try { localStorage.setItem('manch-lang', lang); } catch (e) { /* private mode */ }
  }

  let saved = null;
  try { saved = localStorage.getItem('manch-lang'); } catch (e) { /* private mode */ }
  setLang(saved === 'en' ? 'en' : 'fr');

  toggle.addEventListener('click', function () {
    setLang(html.getAttribute('data-lang') === 'fr' ? 'en' : 'fr');
  });

  burger.addEventListener('click', function () {
    nav.classList.toggle('open');
  });
  nav.addEventListener('click', function (e) {
    if (e.target.closest('a')) nav.classList.remove('open');
  });

  document.getElementById('year').textContent = new Date().getFullYear();
})();
