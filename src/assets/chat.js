/* Mind XAI website assistant widget. Talks to /api/chat (Netlify Function). No storage, no tracking. */
(function () {
  if (window.__mxChat) return; window.__mxChat = 1;
  var WA = 'https://wa.me/923118530321?text=' + encodeURIComponent('Hi Mind XAI, I came from your website');
  var css = '' +
    '.mxc-btn{position:fixed;left:max(16px,env(safe-area-inset-left));bottom:max(16px,env(safe-area-inset-bottom));z-index:9998;display:flex;align-items:center;gap:8px;padding:12px 16px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:linear-gradient(135deg,#2de2d0,#e83cf5);color:#07080d;font:600 15px/1 system-ui,-apple-system,Segoe UI,sans-serif;cursor:pointer;box-shadow:0 10px 30px rgba(0,0,0,.45)}' +
    '.mxc-btn:focus-visible{outline:3px solid #b4f24a;outline-offset:3px}' +
    '.mxc-box{position:fixed;left:max(16px,env(safe-area-inset-left));bottom:calc(max(18px,env(safe-area-inset-bottom)) + 62px);z-index:9999;width:min(380px,calc(100vw - 36px));height:min(540px,calc(100vh - 110px));display:flex;flex-direction:column;background:#0d0f17;color:#f2f3f7;border:1px solid rgba(255,255,255,.14);border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.6);overflow:hidden;font:15px/1.45 system-ui,-apple-system,Segoe UI,sans-serif}' +
    '.mxc-box[hidden]{display:none}' +
    '.mxc-hd{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:14px 16px;border-bottom:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.04)}' +
    '.mxc-hd b{font-size:15px}.mxc-hd small{display:block;color:#aab0c0;font-size:12px;font-weight:400}' +
    '.mxc-x{background:none;border:0;color:#aab0c0;font-size:22px;line-height:1;cursor:pointer;padding:4px 8px}' +
    '.mxc-log{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px}' +
    '.mxc-m{max-width:86%;padding:9px 12px;border-radius:14px;white-space:pre-wrap;word-wrap:break-word}' +
    '.mxc-b{align-self:flex-start;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.08)}' +
    '.mxc-u{align-self:flex-end;background:#2de2d0;color:#07080d}' +
    '.mxc-m a{color:#2de2d0}.mxc-u a{color:#07080d}' +
    '.mxc-chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 10px}' +
    '.mxc-chips button{background:transparent;border:1px solid rgba(255,255,255,.18);color:#f2f3f7;border-radius:999px;padding:6px 10px;font-size:13px;cursor:pointer}' +
    '.mxc-f{display:flex;gap:8px;padding:10px;border-top:1px solid rgba(255,255,255,.1)}' +
    '.mxc-f input{flex:1;min-width:0;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:12px;color:#f2f3f7;padding:10px 12px;font-size:15px}' +
    '.mxc-f button{background:#e83cf5;border:0;color:#07080d;font-weight:700;border-radius:12px;padding:0 14px;cursor:pointer}' +
    '.mxc-f button:disabled{opacity:.5}' +
    '.mxc-ft{padding:0 12px 10px;color:#aab0c0;font-size:11.5px;text-align:center}.mxc-ft a{color:#aab0c0}' +
    '@media (prefers-reduced-motion:no-preference){.mxc-box{animation:mxcIn .18s ease-out}@keyframes mxcIn{from{opacity:0;transform:translateY(8px)}}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var btn = document.createElement('button');
  btn.className = 'mxc-btn'; btn.type = 'button';
  btn.setAttribute('aria-label', 'Chat with Mind XAI assistant'); btn.setAttribute('aria-expanded', 'false');
  btn.innerHTML = '<span aria-hidden="true">💬</span><span>Ask Mind XAI</span>';

  var box = document.createElement('div');
  box.className = 'mxc-box'; box.hidden = true; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', 'Mind XAI assistant');
  box.innerHTML =
    '<div class="mxc-hd"><div><b>Mind XAI assistant</b><small>AI answers · a human replies on WhatsApp</small></div><button class="mxc-x" type="button" aria-label="Close chat">×</button></div>' +
    '<div class="mxc-log" aria-live="polite"></div>' +
    '<div class="mxc-chips"></div>' +
    '<form class="mxc-f"><input type="text" maxlength="600" placeholder="Type your question…" aria-label="Your message" autocomplete="off"><button type="submit">Send</button></form>' +
    '<div class="mxc-ft">AI can make mistakes. Please do not share passwords, card or ID numbers. <a href="' + WA + '" rel="noopener">WhatsApp a human</a></div>';

  document.body.appendChild(btn); document.body.appendChild(box);
  var log = box.querySelector('.mxc-log'), form = box.querySelector('form'), input = form.querySelector('input'), send = form.querySelector('button'), chips = box.querySelector('.mxc-chips');
  var history = [], busy = false, started = false;

  function esc(s) { return s.replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function linkify(s) {
    return esc(s).replace(/(https?:\/\/[^\s<]+[^\s<.,;:!?)])/g, '<a href="$1" target="_blank" rel="noopener">$1</a>')
      .replace(/(^|[\s(])(mindxai\.org\/[a-z0-9\-]+\.html)/gi, '$1<a href="https://$2">$2</a>');
  }
  function add(role, text) {
    var d = document.createElement('div');
    d.className = 'mxc-m ' + (role === 'user' ? 'mxc-u' : 'mxc-b');
    d.innerHTML = linkify(text);
    log.appendChild(d); log.scrollTop = log.scrollHeight; return d;
  }
  function chip(t) {
    var b = document.createElement('button'); b.type = 'button'; b.textContent = t;
    b.onclick = function () { ask(t); }; chips.appendChild(b);
  }
  function open() {
    box.hidden = false; btn.setAttribute('aria-expanded', 'true');
    if (!started) {
      started = true;
      add('bot', 'Hi! I can answer questions about Mind XAI: services, prices, back-office support and the S-Node fleet pilot. What would you like to know?');
      ['What services do you offer?', 'Back-office pricing', 'What is S-Node?', 'Talk to a human'].forEach(chip);
    }
    setTimeout(function () { input.focus(); }, 50);
  }
  function close() { box.hidden = true; btn.setAttribute('aria-expanded', 'false'); btn.focus(); }
  btn.onclick = function () { box.hidden ? open() : close(); };
  box.querySelector('.mxc-x').onclick = close;
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !box.hidden) close(); });

  function ask(text) {
    text = (text || '').trim(); if (!text || busy) return;
    chips.innerHTML = '';
    if (/^talk to a human$/i.test(text)) {
      add('user', text);
      add('bot', 'Sure! Message Wajahat on WhatsApp: ' + WA.split('?')[0] + ' or email founder@mindxai.org. You can also use the quote form: https://mindxai.org/contact.html');
      return;
    }
    add('user', text); history.push({ role: 'user', text: text });
    busy = true; send.disabled = true;
    var t = add('bot', '…');
    fetch('/api/chat', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ messages: history.slice(-12) }) })
      .then(function (r) { return r.json(); })
      .then(function (d) {
        var reply = (d && d.reply) || 'Sorry, something went wrong. Please WhatsApp us: +92 311 8530321.';
        t.innerHTML = linkify(reply); history.push({ role: 'bot', text: reply });
      })
      .catch(function () { t.innerHTML = linkify('Sorry, I could not connect. Please WhatsApp us: +92 311 8530321.'); })
      .then(function () { busy = false; send.disabled = false; log.scrollTop = log.scrollHeight; input.focus(); });
  }
  form.onsubmit = function (e) { e.preventDefault(); var v = input.value; input.value = ''; ask(v); };
})();
