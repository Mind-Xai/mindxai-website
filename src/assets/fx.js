/* Mind XAI site effects: progress bar, header on scroll, mobile menu, reveal on scroll,
   card spotlight, command palette (Ctrl/Cmd+K), back-to-top, live status. No dependencies. */
(function () {
  var d = document, w = window, root = d.documentElement;
  var reduce = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.classList.add('fx');

  /* 1. Scroll progress bar + header state + back-to-top */
  var bar = d.createElement('div'); bar.className = 'fx-progress'; bar.setAttribute('aria-hidden', 'true'); d.body.appendChild(bar);
  var top = d.querySelector('header.top');
  var btt = d.createElement('button'); btt.className = 'fx-top'; btt.type = 'button'; btt.setAttribute('aria-label', 'Back to top'); btt.innerHTML = '&#8593;';
  btt.addEventListener('click', function () { w.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });
  d.body.appendChild(btt);
  var lastY = w.scrollY, ticking = false;
  function onScroll() {
    var y = w.scrollY, h = root.scrollHeight - w.innerHeight;
    bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, y / h) : 0) + ')';
    if (top) {
      top.classList.toggle('fx-scrolled', y > 24);
      var menuOpen = top.classList.contains('fx-open');
      top.classList.toggle('fx-hide', !menuOpen && y > 400 && y > lastY + 4);
      if (y < lastY - 4) top.classList.remove('fx-hide');
    }
    btt.classList.toggle('on', y > 900);
    lastY = y; ticking = false;
  }
  w.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* 2. Mobile menu button */
  if (top) {
    var nav = top.querySelector('.nav'), wrap = top.querySelector('.wrap');
    if (nav && wrap) {
      if (!nav.id) nav.id = 'main-nav';
      var mb = d.createElement('button'); mb.className = 'fx-burger'; mb.type = 'button';
      mb.setAttribute('aria-controls', nav.id); mb.setAttribute('aria-expanded', 'false'); mb.setAttribute('aria-label', 'Open menu');
      mb.innerHTML = '<span></span><span></span><span></span>';
      wrap.appendChild(mb);
      function setOpen(o) {
        top.classList.toggle('fx-open', o); mb.setAttribute('aria-expanded', String(o));
        mb.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); root.classList.toggle('fx-lock', o);
      }
      mb.addEventListener('click', function () { setOpen(!top.classList.contains('fx-open')); });
      nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
      d.addEventListener('keydown', function (e) { if (e.key === 'Escape') setOpen(false); });
      w.addEventListener('resize', function () { if (w.innerWidth > 760) setOpen(false); });
    }
  }

  /* 3. Reveal on scroll (content stays visible without JS or with reduced motion) */
  var sel = '.sec-head, .card, .step, .strip .wrap, .faq, .glass.legal, .media, .founder, .ctl, .badges, .cta .wrap, .grid2 > div, figure';
  var items = [].slice.call(d.querySelectorAll('main ' + sel.split(', ').join(', main ')));
  if (!reduce && 'IntersectionObserver' in w) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('fx-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) {
      if (el.closest('.hero') || el.closest('.stage')) return;
      var r = el.getBoundingClientRect();
      if (r.top < w.innerHeight * 0.92) return; /* already on screen: leave it */
      var sib = el.parentElement ? [].indexOf.call(el.parentElement.children, el) : 0;
      el.style.setProperty('--fx-d', Math.min(sib, 5) * 70 + 'ms');
      el.classList.add('fx-rv'); io.observe(el);
    });
  }

  /* 4. Spotlight that follows the pointer on cards and glass panels */
  if (!reduce && w.matchMedia('(hover: hover)').matches) {
    d.addEventListener('pointermove', function (e) {
      var c = e.target.closest && e.target.closest('.card, .glass');
      if (!c || c.closest('.stage')) return;
      var r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      c.style.setProperty('--my', (e.clientY - r.top) + 'px');
      c.classList.add('fx-spot');
    }, { passive: true });
  }

  /* 5. Command palette: Ctrl/Cmd + K or "/" */
  var PAGES = [
    ['Home', 'index.html', 'start overview'], ['Services & pricing', 'services.html', 'price cost quote'],
    ['Back-office teams', 'back-office.html', 'data entry invoicing payroll hr offshore'], ['Fleet AI & S-Node', 'fleet-ai.html', 'truck offline driver fatigue 3d'],
    ['Industries', 'industries.html', 'logistics insurance property construction'], ['Savings calculator', 'calculator.html', 'roi cost save'],
    ['Compare options', 'compare.html', 'in-house freelancer agency'], ['How we work', 'how-we-work.html', 'process steps'],
    ['Security', 'security.html', 'data privacy nda'], ['Free checklists', 'resources.html', 'download guide'],
    ['Glossary', 'glossary.html', 'terms words'], ['Blog', 'blog.html', 'guides articles'], ['About & founder', 'about.html', 'team story wajahat'],
    ['Contact & project brief', 'contact.html', 'email form quote'], ['Chat on WhatsApp', 'https://wa.me/923118530321?text=Hi%20Mind%20XAI', 'message call'],
    ['Book a $49 strategy call', 'services.html#call', 'consult meeting'], ['Products & templates', 'products.html', 'store buy excel template course certificate'], ['Fleet Profit Tracker ($29)', 'fleet-profit-tracker.html', 'product buy excel template'], ['Load & Invoice Tracker ($24)', 'load-invoice-tracker.html', 'invoice pod factoring template'], ['Freight Paperwork 101 course ($19)', 'freight-paperwork-101.html', 'course certificate bol pod training'], ['Fleet Procurement Playbook ($29)', 'fleet-procurement-playbook.html', 'purchasing quotes guide'], ['Refund policy', 'refund-policy.html', 'money back'], ['Privacy policy', 'privacy.html', 'gdpr'], ['Terms of service', 'terms.html', 'legal']
  ];
  var pal = null, inp, list, act = 0, shown = [];
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function build() {
    pal = d.createElement('div'); pal.className = 'fx-pal'; pal.hidden = true;
    pal.innerHTML = '<div class="fx-pal-box" role="dialog" aria-modal="true" aria-label="Search the site"><input id="fx-pal-q" type="search" placeholder="Search pages, services, guides…" autocomplete="off" aria-controls="fx-pal-list"><ul id="fx-pal-list" role="listbox"></ul><p class="fx-pal-tip"><kbd>↑</kbd><kbd>↓</kbd> to move · <kbd>Enter</kbd> to open · <kbd>Esc</kbd> to close</p></div>';
    d.body.appendChild(pal); inp = pal.querySelector('input'); list = pal.querySelector('ul');
    pal.addEventListener('click', function (e) { if (e.target === pal) closeP(); });
    inp.addEventListener('input', render);
    inp.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { act = Math.min(act + 1, shown.length - 1); paint(); e.preventDefault(); }
      else if (e.key === 'ArrowUp') { act = Math.max(act - 1, 0); paint(); e.preventDefault(); }
      else if (e.key === 'Enter' && shown[act]) { location.href = shown[act][1]; }
      else if (e.key === 'Escape') closeP();
    });
  }
  function render() {
    var q = inp.value.trim().toLowerCase();
    shown = PAGES.filter(function (p) { return !q || (p[0] + ' ' + p[2]).toLowerCase().indexOf(q) > -1; });
    act = 0;
    list.innerHTML = shown.length ? shown.map(function (p, i) { return '<li role="option" id="fx-o' + i + '"><a href="' + esc(p[1]) + '">' + esc(p[0]) + '</a></li>'; }).join('') : '<li class="fx-none">No match. Try "price" or "fleet".</li>';
    paint();
  }
  function paint() {
    [].forEach.call(list.querySelectorAll('li[role=option]'), function (li, i) { li.classList.toggle('on', i === act); li.setAttribute('aria-selected', String(i === act)); });
    var on = list.querySelector('li.on'); if (on) { inp.setAttribute('aria-activedescendant', on.id); on.scrollIntoView({ block: 'nearest' }); }
  }
  function openP() { if (!pal) build(); pal.hidden = false; inp.value = ''; render(); inp.focus(); root.classList.add('fx-lock'); }
  function closeP() { if (pal) { pal.hidden = true; root.classList.remove('fx-lock'); } }
  d.addEventListener('keydown', function (e) {
    var k = e.key && e.key.toLowerCase();
    var typing = /input|textarea|select/i.test((d.activeElement || {}).tagName || '') || (d.activeElement && d.activeElement.isContentEditable);
    if ((k === 'k' && (e.ctrlKey || e.metaKey)) || (k === '/' && !typing)) { e.preventDefault(); pal && !pal.hidden ? closeP() : openP(); }
  });
  if (top) {
    var sb = d.createElement('button'); sb.type = 'button'; sb.className = 'fx-search'; sb.setAttribute('aria-label', 'Search the site');
    sb.innerHTML = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 20l-3.5-3.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><span>Search</span><kbd>Ctrl K</kbd>';
    sb.addEventListener('click', openP);
    var tw = top.querySelector('.wrap'), burger = tw && tw.querySelector('.fx-burger');
    if (tw) tw.insertBefore(sb, burger || null);
  }

  /* 6. Local time in Islamabad, with the reply promise already stated on the site */
  var st = d.createElement('div'); st.className = 'fx-status'; st.setAttribute('aria-live', 'off');
  function tick() {
    var now = new Date(), utc = now.getTime() + now.getTimezoneOffset() * 60000, pk = new Date(utc + 5 * 3600000);
    var t = pk.toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' });
    st.innerHTML = '<i class="on"></i>Islamabad ' + t + ' · we usually reply within one business day';
  }
  var foot = d.querySelector('footer.foot .wrap > div');
  if (foot) { foot.appendChild(st); tick(); setInterval(tick, 30000); }
})();
