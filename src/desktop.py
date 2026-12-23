# "Mind XAI Offline for Windows" desktop app: download page with SEO metadata.
import json, html

SITE = 'https://mindxai.org'
VERSION = '1.0.6'
DATE = '2026-12-23'
SIZE_MB = 130
SHA256 = '8dbb2887d9b528f56d92966f52dfb4fb5c61c16ec9d81099a9eb216ff27fc040'
FILE = f'MindXAI_Offline_Setup_{VERSION}.exe'
DL = f'https://github.com/Mind-Xai/mindxai-website/releases/download/desktop-v{VERSION}/{FILE}'

def esc(s): return html.escape(s, quote=True)

FEATS = [
 ('💬', 'ChatGPT-style chat, offline', 'Ask anything, write emails and letters, fix code. ⚡ Auto picks the best model on your PC for each job.'),
 ('🧠', 'Uses your Ollama models', 'Already have Ollama? Your downloaded models work at once, even when Ollama is closed. No second download.'),
 ('🧾', 'Invoices and quotations', 'Describe the job in plain words; you get a clean invoice with totals worked out by code, and a PDF to send.'),
 ('📄', 'Chat with PDF, Word and Excel', 'Drop in a contract or a rate card and ask questions. Answers show the page they came from.'),
 ('▶', 'Run commands safely', 'PowerShell answers get a Run button. Every command needs your OK, and risky ones show a warning first.'),
 ('🧰', '11 PDF tools', 'Merge, split, sign, watermark, page numbers, JPG ↔ PDF. Files never leave your computer.'),
 ('📸', 'Screenshot any area', 'Press Ctrl+Alt+S anywhere in Windows, drag a box, then save, copy or ask the AI about it.'),
 ('🎥', 'Screen recorder', 'Record your screen with your voice and save an MP4 straight to Downloads.'),
]
FAQS = [
 ('Is the desktop app free?', 'Yes. Mind XAI Offline for Windows is free to download and use, with no account or sign-up.'),
 ('Does it really work without internet?', 'Yes. You download an AI model once (1 to 5 GB). After that, chat, files, invoices, PDF tools and screenshots all work offline. The app blocks its own pages from reaching the internet.'),
 ('Why does Windows say "Windows protected your PC"?', 'The installer is new and not yet code-signed, so Microsoft SmartScreen shows a warning. Click "More info", then "Run anyway". You can check the file with the SHA-256 checksum on this page.'),
 ('What computer do I need?', 'Windows 10 or 11 (64-bit) with 8 GB of memory runs the small models. 16 GB runs the bigger, smarter ones. No graphics card is needed; models run on the processor.'),
 ('Do I need Ollama?', 'No. The AI engine (llama.cpp) is built in, and the app downloads a model for you on first start. If you already use Ollama, the app finds your models and uses them too.'),
 ('Is my data sent anywhere?', 'No. Your chats, files and screenshots are processed and saved on your computer. The only downloads are the AI model files you choose. Ollama cloud models are hidden on purpose.'),
 ('How is it different from the Chrome extension?', 'Same assistant, but as a Windows app: it has its own fast engine, works outside the browser, takes screenshots of any program, and can run commands after you approve them. The Chrome extension is better for working on web pages.'),
 ('How does it update?', 'Automatically. When your computer is online, the app checks mindxai.org for a new version, downloads it in the background and installs it the next time the app starts (or when you click "Restart to update" in the tray). Every update is digitally signed by Mind XAI and checked before it runs, so a fake update cannot be installed. You can turn automatic updates off in the tray menu.'),
 ('Is it safe from hackers?', 'It is built to be. Updates must carry Mind XAI\'s digital signature and match a signed checksum. Your chats and settings are encrypted on disk with Windows\' own user encryption. The app\'s pages cannot load anything from the internet, web pages cannot use its local AI engine, and commands only run after you approve each one.'),
 ('How do I uninstall it?', 'Windows Settings → Apps → Installed apps → Mind XAI Offline → Uninstall. It asks whether to keep or delete the downloaded models and chats.'),
]

def page(head, top, FOOT, cta):
    ld_app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Mind XAI Offline", "alternateName": "Mind XAI Offline for Windows",
              "applicationCategory": "BusinessApplication", "applicationSubCategory": "AI assistant", "operatingSystem": "Windows 10, Windows 11 (64-bit)",
              "softwareVersion": VERSION, "datePublished": DATE, "fileSize": f"{SIZE_MB} MB", "downloadUrl": DL, "installUrl": DL,
              "memoryRequirements": "8 GB RAM (16 GB recommended)", "storageRequirements": "500 MB plus 1-5 GB per AI model",
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
              "description": "Free Windows app with a private AI assistant that runs on your own computer and works without internet: chat, invoices, chat with PDF, Word and Excel files, PDF tools, screenshots and safe command running.",
              "url": SITE + "/desktop-app.html", "image": SITE + "/assets/og-desktop-app.jpg",
              "screenshot": [SITE + "/assets/desktop/" + n for n in ("01-choose-model.jpg", "02-invoice.jpg", "03-run-command.jpg")],
              "featureList": [t for _, t, _ in FEATS], "publisher": {"@type": "Organization", "name": "Mind XAI LLC", "url": SITE}}
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
    ld_how = {"@context": "https://schema.org", "@type": "HowTo", "name": "How to install Mind XAI Offline on Windows", "totalTime": "PT10M",
              "step": [{"@type": "HowToStep", "name": "Download", "text": f"Download {FILE} ({SIZE_MB} MB) from mindxai.org/desktop-app.html."},
                       {"@type": "HowToStep", "name": "Run the installer", "text": "Double-click the file. If Windows shows 'Windows protected your PC', click More info, then Run anyway. No admin rights are needed."},
                       {"@type": "HowToStep", "name": "Pick a model", "text": "On first start choose the recommended model and click Download (about 2 GB, one time). Ollama users can skip this."},
                       {"@type": "HowToStep", "name": "Start chatting", "text": "Type your question. Everything now works without internet."}]}
    ld_crumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Offline AI", "item": SITE + "/offline-ai.html"},
        {"@type": "ListItem", "position": 3, "name": "Windows app", "item": SITE + "/desktop-app.html"}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld_app, ld_faq, ld_how, ld_crumb))
    extra += '<meta name="keywords" content="offline AI Windows, private AI desktop app, local AI app, ChatGPT offline, Ollama GUI Windows, llama.cpp Windows app, AI without internet, offline invoice generator, Urdu AI">'
    H = head('Mind XAI Offline for Windows: Free Private AI App That Works Offline',
             'Download the free Mind XAI Offline app for Windows 10/11: a private AI assistant that runs on your own PC. Chat, invoices, PDF and Excel files, PDF tools, screenshots. Works without internet.',
             'desktop-app.html', extra)
    btn = f'<a class="btn hv ox-add" href="{DL}" download><img src="assets/offline/brain-128.png" alt="" width="22" height="22">Download for Windows</a>'
    meta = f'<p class="note dk-meta">Version {VERSION} · {SIZE_MB} MB · Windows 10/11, 64-bit · free</p>'
    feats = ''.join(f'<div class="glass dk-f"><span class="dk-i" aria-hidden="true">{i}</span><b>{esc(t)}</b><p>{esc(d)}</p></div>' for i, t, d in FEATS)
    faqs = '<div class="faq glass">' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQS) + '</div>'
    shots = [('02-invoice.jpg', 'An invoice made from one sentence, with amounts calculated by code and a Download PDF button'),
             ('03-run-command.jpg', 'A PowerShell answer with Copy and Run buttons, the output below, and an offer to install a better model'),
             ('01-choose-model.jpg', 'First start: choose an AI model to download once')]
    gal = ''.join(f'<figure><a href="assets/desktop/{f}" target="_blank"><img src="assets/desktop/{f}" alt="{esc(a)}" width="1180" height="820" loading="lazy" decoding="async"></a><figcaption>{esc(a)}</figcaption></figure>' for f, a in shots)
    body = f'''<main id="main">
<section class="pagehead band ox-hero"><div class="wrap ox-row">
<div class="ox-text"><p class="kicker">Free Windows app · by Mind XAI</p><h1>Private AI on your PC, <span class="gt">no internet needed</span></h1>
<p class="lead">Mind XAI Offline installs like any Windows program and runs the AI on <b>your own computer</b>. Chat, make invoices, ask your PDF and Excel files, take screenshots and run commands safely. Nothing you type or open is uploaded.</p>
<div class="ox-cta">{btn}<a class="btn ghost" href="#install">How to install</a></div>{meta}
<ul class="ox-badges"><li>✓ Free, no sign-up</li><li>✓ Works offline</li><li>✓ Uses your Ollama models</li><li>✓ No admin rights needed</li></ul></div>
<figure class="ox-pic"><img src="assets/desktop/02-invoice.jpg" alt="Mind XAI Offline making an invoice with totals and a PDF button" width="1180" height="820" fetchpriority="high"></figure>
</div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><p class="kicker">What it does</p><h2>Everything you use AI for, on your own computer</h2></div></div><div class="dk-grid">{feats}</div></div></section>
<section class="band" id="install"><div class="wrap"><div class="sec-head"><div><p class="kicker">Setup · about 10 minutes</p><h2>How to install</h2></div><p class="lead">No admin password needed. It installs for your Windows user only, like Ollama.</p></div>
<ol class="ox-steps">
<li class="glass"><b>Download</b><p>Get <code>{FILE}</code> ({SIZE_MB} MB).</p>{btn}</li>
<li class="glass"><b>Run the installer</b><p>Double-click it. If you see <b>"Windows protected your PC"</b>, click <b>More info</b> → <b>Run anyway</b>. The app is new and not code-signed yet.</p></li>
<li class="glass"><b>Pick a model</b><p>On first start choose the <b>Recommended</b> model and click <b>Download</b> (about 2 GB, one time). Already using Ollama? Your models appear by themselves.</p></li>
<li class="glass"><b>Start</b><p>Type your question. From now on it works without internet. It waits in the tray near the clock; <b>Ctrl+Shift+Space</b> opens it.</p></li>
</ol></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><p class="kicker">Screens</p><h2>See it in action</h2></div></div><div class="ox-gal dk-gal">{gal}</div></div></section>
<section class="band" id="specs"><div class="wrap grid2">
<div><p class="kicker">Details</p><h2>System requirements</h2><div class="ox-tbl glass"><table class="cmp"><tbody>
<tr><td>Windows</td><td>Windows 10 or 11, 64-bit</td></tr><tr><td>Memory</td><td>8 GB (small models) · 16 GB recommended</td></tr>
<tr><td>Disk</td><td>About 500 MB for the app, plus 1 to 5 GB per model</td></tr><tr><td>Graphics card</td><td>Not needed: models run on the processor</td></tr>
<tr><td>Internet</td><td>Only to download the app and a model once</td></tr></tbody></table></div></div>
<div><p class="kicker">Check the file</p><h2>Version {VERSION}</h2><div class="ox-tbl glass"><table class="cmp"><tbody>
<tr><td>File</td><td><code>{FILE}</code></td></tr><tr><td>Size</td><td>{SIZE_MB} MB</td></tr><tr><td>Released</td><td>{DATE}</td></tr>
<tr><td>SHA-256</td><td><code class="dk-hash">{SHA256}</code></td></tr></tbody></table></div>
<p class="note" style="margin-top:12px">To check in PowerShell: <code>Get-FileHash .\\{FILE}</code></p></div>
</div></section>
<section class="band" id="privacy"><div class="wrap grid2"><div><p class="kicker">Privacy</p><h2>Your computer, your data</h2></div><div class="glass ox-priv"><ul>
<li>The AI runs on your computer. Chats, files, invoices and screenshots stay there.</li><li>The app's pages cannot reach the internet; only model downloads you start do.</li>
<li>Commands run only after you approve each one in a Windows dialog.</li><li>Chats and settings are encrypted on disk with Windows' own user encryption.</li><li>Automatic updates are digitally signed; the app refuses any update without Mind XAI's signature.</li><li>Built on open-source parts: Electron and llama.cpp (MIT licence).</li>
<li>Read the <a href="privacy.html#desktop-app">privacy policy</a>.</li></ul></div></div></section>
<section class="band" id="faq"><div class="wrap"><div class="sec-head"><div><p class="kicker">Questions</p><h2>FAQ</h2></div></div>{faqs}</div></section>
<section class="band"><div class="wrap ox-final glass"><img src="assets/offline/brain-128.png" alt="" width="72" height="72"><div><h2>Get Mind XAI Offline free</h2><p class="lead">Private AI for Windows. Prefer the browser? Get the <a href="offline-ai.html">Chrome extension</a>.</p></div>{btn}</div></section>
''' + cta('Want private AI for your whole team?', 'Company setup, training, your own logo and a private knowledge base for your documents. Message us on WhatsApp.') + '</main>'
    return H + top('desktop-app.html') + body + FOOT + '</body></html>'

CSS5 = '''
/* --- Desktop app page --- */
.dk-meta{margin:-4px 0 14px;font-size:13.5px}
.dk-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.dk-f{padding:20px;display:flex;flex-direction:column;gap:8px}.dk-f b{font-family:"Space Grotesk",Inter,sans-serif;font-size:18px}.dk-f p{color:var(--mut);font-size:15px;margin:0}
.dk-i{font-size:26px;line-height:1}
.dk-gal figure{margin:0}.dk-gal figcaption{color:var(--mut);font-size:14px;margin-top:8px}
.ox-steps p code{word-break:break-all;font-size:13px}
.dk-hash{white-space:normal!important;word-break:break-all;font-size:12px!important}
@media(max-width:1000px){.dk-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.dk-grid{grid-template-columns:minmax(0,1fr)}}
'''
