(function () {
  'use strict';
  var root = document.documentElement;
  var stored = null;
  try { stored = localStorage.getItem('repcar-docs-theme'); } catch (e) {}
  if (stored) root.setAttribute('data-theme', stored);
  var toggle = document.querySelector('[data-theme-toggle]');
  var themeIcon = toggle ? toggle.querySelector('i') : null;
  function syncThemeIcon() {
    if (!themeIcon) return;
    themeIcon.className = root.getAttribute('data-theme') === 'dark' ? 'fa-solid fa-sun' : 'fa-regular fa-moon';
  }
  if (toggle) {
    syncThemeIcon();
    toggle.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      syncThemeIcon();
      try { localStorage.setItem('repcar-docs-theme', next); } catch (e) {}
    });
  }
  var mobile = document.querySelector('[data-nav-toggle]');
  var sidebar = document.querySelector('.docs-sidebar');
  var topnav = document.querySelector('.topnav');
  var navPanel = sidebar || topnav;
  function setDocsNav(open) {
    if (!mobile || !navPanel) return;
    navPanel.classList.toggle('is-open', open);
    mobile.setAttribute('aria-expanded', open ? 'true' : 'false');
    mobile.setAttribute('aria-controls', navPanel.id || 'docsSidebar');
    mobile.setAttribute('aria-label', open ? 'Close documentation menu' : 'Open documentation menu');
    var icon = mobile.querySelector('i');
    if (icon) icon.className = open ? 'fa-solid fa-xmark' : 'fa-solid fa-bars';
  }
  if (mobile && navPanel) {
    mobile.addEventListener('click', function () {
      setDocsNav(!navPanel.classList.contains('is-open'));
    });
    document.addEventListener('click', function (event) {
      if (!navPanel.classList.contains('is-open')) return;
      if (navPanel.contains(event.target) || mobile.contains(event.target)) return;
      setDocsNav(false);
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && navPanel.classList.contains('is-open')) {
        setDocsNav(false);
        mobile.focus();
      }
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

  // Screenshot lightbox. Every .shot-card image becomes a keyboard-accessible
  // preview trigger; the native <dialog> handles focus and Escape.
  var dialog = document.querySelector('[data-lightbox-dialog]');
  var shots = Array.prototype.slice.call(document.querySelectorAll('.shot-card img'));
  if (dialog && shots.length && typeof dialog.showModal === 'function') {
    var image = dialog.querySelector('[data-lightbox-image]');
    var title = dialog.querySelector('#lightboxTitle');
    var caption = dialog.querySelector('[data-lightbox-caption]');
    var closeBtn = dialog.querySelector('[data-lightbox-close]');
    var prevBtn = dialog.querySelector('[data-lightbox-prev]');
    var nextBtn = dialog.querySelector('[data-lightbox-next]');
    var entries = shots.map(function (img) {
      var card = img.closest('.shot-card');
      var strong = card ? card.querySelector('figcaption strong') : null;
      var span = card ? card.querySelector('figcaption span') : null;
      return {
        src: img.currentSrc || img.src,
        alt: img.alt || '',
        title: strong ? strong.textContent.trim() : '',
        caption: span ? span.textContent.trim() : ''
      };
    });
    var index = 0;
    var lastFocus = null;

    function render(i) {
      index = (i + entries.length) % entries.length;
      var entry = entries[index];
      image.src = entry.src;
      image.alt = entry.alt;
      title.textContent = entry.title || 'Screenshot';
      caption.textContent = entry.caption;
    }
    function open(i) {
      lastFocus = document.activeElement;
      render(i);
      dialog.showModal();
      document.body.classList.add('lightbox-open');
      closeBtn.focus();
    }
    function close() {
      if (dialog.open) dialog.close();
    }
    shots.forEach(function (img, i) {
      img.setAttribute('tabindex', '0');
      img.setAttribute('role', 'button');
      img.setAttribute('aria-label', 'Preview screenshot: ' + (entries[i].title || entries[i].alt));
      img.addEventListener('click', function () { open(i); });
      img.addEventListener('keydown', function (event) {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault();
          open(i);
        }
      });
    });
    closeBtn.addEventListener('click', close);
    prevBtn.addEventListener('click', function () { render(index - 1); });
    nextBtn.addEventListener('click', function () { render(index + 1); });
    dialog.addEventListener('click', function (event) {
      if (event.target === dialog) close();
    });
    dialog.addEventListener('close', function () {
      document.body.classList.remove('lightbox-open');
      if (lastFocus && lastFocus.focus) lastFocus.focus();
    });
    dialog.addEventListener('cancel', function (event) {
      event.preventDefault();
      close();
    });
    document.addEventListener('keydown', function (event) {
      if (!dialog.open) return;
      if (event.key === 'ArrowLeft') { event.preventDefault(); render(index - 1); }
      if (event.key === 'ArrowRight') { event.preventDefault(); render(index + 1); }
    });
  }
}());
