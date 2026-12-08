(function () {
  const LANGS = ['ro', 'ru', 'en'];
  const STORE = 'rudy-lang';

  function currentLang() {
    const q = new URLSearchParams(location.search).get('lang');
    if (LANGS.includes(q)) return q;
    try { const s = localStorage.getItem(STORE); if (LANGS.includes(s)) return s; } catch (e) {}
    return 'ro';
  }

  // Opening hours in Chișinău local time. Keep in sync with HOURS in the page generator.
  // day: 0 = Sunday … 6 = Saturday; [open, close] in minutes from midnight
  // Read from <body data-hours> (generated from the same HOURS table as the page).
  let OPEN = { 1: [420, 1140], 2: [420, 1140], 3: [420, 1140], 4: [420, 1140], 5: [420, 1140], 6: [480, 1020], 0: [480, 1020] };
  try { if (document.body.dataset.hours) OPEN = JSON.parse(document.body.dataset.hours); } catch (e) {}
  const fmt = m => String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0');

  function chisinauNow() {
    try {
      const p = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Chisinau', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
        .formatToParts(new Date()).reduce((a, x) => (a[x.type] = x.value, a), {});
      const day = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[p.weekday];
      return { day, min: (+p.hour) * 60 + (+p.minute) };
    } catch (e) {
      const d = new Date();
      return { day: d.getDay(), min: d.getHours() * 60 + d.getMinutes() };
    }
  }

  function renderStatus(t) {
    const { day, min } = chisinauNow();
    const [o, c] = OPEN[day];
    let open = false, txt;
    if (min >= o && min < c) { open = true; txt = t('status.open') + ' · ' + t('status.until').replace('{t}', fmt(c)); }
    else if (min < o) txt = t('status.closed') + ' · ' + t('status.opensToday').replace('{t}', fmt(o));
    else txt = t('status.closed') + ' · ' + t('status.opensTomorrow').replace('{t}', fmt(OPEN[(day + 1) % 7][0]));
    document.querySelectorAll('.open-status').forEach(el => {
      el.classList.toggle('is-open', open);
      el.querySelector('.txt').textContent = txt;
    });
    document.querySelectorAll('.hours tr[data-days]').forEach(tr => {
      const days = tr.dataset.days === '1-5' ? [1, 2, 3, 4, 5] : [6, 0];
      tr.classList.toggle('today', days.includes(day));
    });
  }

  let currentLangCode = 'ro';

  function setLang(lang) {
    if (!LANGS.includes(lang) || !window.I18N || !I18N[lang]) lang = 'ro';
    const d = I18N[lang], fb = I18N.ro;
    const t = k => (d[k] != null ? d[k] : fb[k]);
    const each = (sel, fn) => document.querySelectorAll(sel).forEach(fn);

    document.documentElement.lang = lang;
    each('[data-i18n]', el => { const v = t(el.dataset.i18n); if (v != null) el.textContent = v; });
    each('[data-i18n-html]', el => { const v = t(el.dataset.i18nHtml); if (v != null) el.innerHTML = v; });
    each('[data-i18n-alt]', el => { const v = t(el.dataset.i18nAlt); if (v != null) el.alt = v; });
    each('[data-i18n-aria]', el => { const v = t(el.dataset.i18nAria); if (v != null) el.setAttribute('aria-label', v); });
    each('[data-i18n-title]', el => { const v = t(el.dataset.i18nTitle); if (v != null) el.title = v; });
    each('[data-i18n-content]', el => { const v = t(el.dataset.i18nContent); if (v != null) el.content = v; });
    each('.lang button', b => b.setAttribute('aria-pressed', String(b.dataset.lang === lang)));

    // keep the chosen language on internal links
    each('a[href*=".html"]', a => {
      const u = new URL(a.getAttribute('href'), location.href);
      if (u.origin !== location.origin) return;
      u.searchParams.set('lang', lang);
      a.href = u.pathname.split('/').pop() + u.search + u.hash;
    });

    currentLangCode = lang;
    const frame = document.querySelector('#mapBox iframe');
    if (frame) {
      const u = new URL(frame.getAttribute('src'));
      if (u.searchParams.get('hl') !== lang) { u.searchParams.set('hl', lang); frame.setAttribute('src', u.toString()); }
      frame.title = t('contact.mapTitle');
    }

    renderStatus(t);

    try { localStorage.setItem(STORE, lang); } catch (e) {}
    const u = new URL(location.href);
    u.searchParams.set('lang', lang);
    history.replaceState(null, '', u);
  }

  document.querySelectorAll('.lang button').forEach(b => b.addEventListener('click', () => setLang(b.dataset.lang)));
  setLang(currentLang());

  // footer year
  document.querySelectorAll('.year').forEach(el => { el.textContent = new Date().getFullYear(); });

  // contact map: load Google Maps only when asked
  const box = document.getElementById('mapBox');
  const loadBtn = document.getElementById('mapLoad');
  if (box && loadBtn) {
    loadBtn.addEventListener('click', () => {
      const f = document.createElement('iframe');
      const u = new URL(box.dataset.src);
      u.searchParams.set('hl', currentLangCode);
      f.src = u.toString();
      f.title = box.title;
      f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade';
      box.replaceChildren(f);
      box.classList.add('loaded');
    });
  }

  // menu page: sticky category chips with scroll-spy
  const chips = [...document.querySelectorAll('.chip')];
  if (chips.length) {
    const bar = chips[0].parentElement;
    const mark = id => chips.forEach(c => {
      const on = c.getAttribute('href').endsWith('#' + id);
      c.classList.toggle('active', on);
      if (on) { c.setAttribute('aria-current', 'true'); bar.scrollTo({ left: c.offsetLeft - (bar.clientWidth - c.clientWidth) / 2, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }
      else c.removeAttribute('aria-current');
    });
    const secs = [...document.querySelectorAll('.menu-cat')];
    let last = null, ticking = false, lockUntil = 0;
    // a tapped chip stays active while the page scrolls to it (sections can share a top in the 2-column menu)
    chips.forEach(c => c.addEventListener('click', () => { const id = c.getAttribute('href').split('#')[1]; last = id; mark(id); lockUntil = Date.now() + 1200; }));
    const spy = () => {
      ticking = false;
      if (Date.now() < lockUntil) return;
      const line = bar.getBoundingClientRect().bottom + 24;
      let cur = secs[0];
      let best = -Infinity;
      for (const sec of secs) { const top = sec.getBoundingClientRect().top; if (top <= line && top > best + 1) { best = top; cur = sec; } }
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) cur = secs[secs.length - 1];
      if (cur.id !== last) { last = cur.id; mark(cur.id); }
    };
    window.addEventListener('scroll', () => { if (!ticking) { ticking = true; setTimeout(spy, 50); } }, { passive: true });
    spy();
  }
})();
