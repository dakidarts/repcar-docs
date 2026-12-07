(function () {
  'use strict';
  var root = document.documentElement;
  var stored = null;
  try { stored = localStorage.getItem('repcar-docs-theme'); } catch (e) {}
  if (stored) root.setAttribute('data-theme', stored);
  var toggle = document.querySelector('[data-theme-toggle]');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('repcar-docs-theme', next); } catch (e) {}
    });
  }
  var mobile = document.querySelector('[data-nav-toggle]');
  var sidebar = document.querySelector('.docs-sidebar');
  if (mobile && sidebar) {
    mobile.addEventListener('click', function () {
      var open = sidebar.classList.toggle('is-open');
      mobile.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  var search = document.querySelector('[data-docs-search]');
  if (search) {
    search.addEventListener('input', function () {
      var query = search.value.toLowerCase();
      document.querySelectorAll('.docs-nav a').forEach(function (link) {
        link.style.display = !query || link.textContent.toLowerCase().indexOf(query) !== -1 ? '' : 'none';
      });
    });
  }
  document.querySelectorAll('pre').forEach(function (pre) {
    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy-code';
    button.textContent = 'Copy';
    button.addEventListener('click', function () {
      navigator.clipboard.writeText(pre.textContent);
      button.textContent = 'Copied';
      setTimeout(function () { button.textContent = 'Copy'; }, 1600);
    });
    pre.style.position = 'relative';
    pre.appendChild(button);
  });
}());
