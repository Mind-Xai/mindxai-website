# Offline AI (Chrome extension) product page + the small "Add to Chrome" banner shown on every page.
import json, html

EXT_ID = 'jibjjdbnilogjkfimhhdaepncdllallo'
STORE = f'https://chromewebstore.google.com/detail/{EXT_ID}?utm_source=mindxai.org&utm_medium=website'
SITE = 'https://mindxai.org'

def esc(s): return html.escape(s, quote=True)

# (id, kicker, title, lead, image, alt, [how-to steps], [extra bullets])
FEATURES = [
 ('chat', 'Private chat', 'An AI assistant that never sends your words anywhere',
  'Ask anything, write emails, fix code or plan your day. The AI model runs on your own computer, so nothing you type is uploaded. ⚡ Auto picks the best installed model for each job: a coder for PowerShell, a language model for Urdu, a fast one for short questions.',
  '01-private-ai-chat.jpg', 'Offline AI side panel answering how to update PowerShell, with coloured code blocks and copy buttons',
  ['Click the brain icon in the Chrome toolbar, or press <b>Alt+J</b>.', 'Type your question in "Ask anything…" and press Enter.', 'Use the buttons under each answer: <b>Copy</b>, <b>Read aloud</b>, <b>Retry</b>, <b>Share</b> or <b>Download</b>.'],
  ['Commands come in code boxes with a Copy button', 'Comparisons come as tables, how-tos as numbered steps', 'Chats are saved on your computer: search, pin, rename, group into projects', 'Private mode: a chat that is never saved']),
 ('files', 'Chat with your files', 'Ask your PDF, Word and Excel files, and get the page it came from',
  'Drop in a contract, a rate card or a 200-row spreadsheet. Offline AI reads it on your computer, answers your question and shows the file and page it used. For spreadsheets, totals, averages and per-city sums are worked out by code, so the numbers are exact, not guessed.',
  '02-knowledge-base.jpg', 'Offline AI answering detention charges from a freight rate card PDF, citing page 1 and page 2',
  ['Press <b>+</b> → <b>Upload a file</b>, or drag a file onto the panel.', 'Ask a question, or tap <b>Summarize</b>.', 'To keep a file for every chat, press the <b>📚</b> button next to it. It goes into your <b>Knowledge</b> base.'],
  ['PDF, Word (.docx), Excel (.xlsx), PowerPoint, CSV and text', 'Knowledge base: add files once; when a question matches, the answer comes from your files with page numbers', '🧮 Spreadsheet maths done by code, not by the AI']),
 ('urdu', 'Any language', 'Urdu letters, English emails, Roman Urdu chat',
  'Write a formal Urdu application (darkhwast), translate Urdu ↔ English, or just chat in Roman Urdu. Letters, emails and posts come in a clean writing card with one Copy button, ready to paste into Word or WhatsApp.',
  '03-urdu-letters.jpg', 'An Urdu application to the police station about load shedding, in a writing card with a Copy button',
  ['Type what you need in any language, for example "police station ke liye load shedding ki darkhwast urdu mein".', 'Press <b>Copy</b> on the writing card.', 'Tip: save your name and address once ("remember that my address is …") and they are filled in for you.'],
  ['22 ready skills: email writer, invoice, quotation, rent agreement, CV, LinkedIn post, meeting notes and more', 'Import more skills from any SKILL.md file or GitHub link', 'For the best Urdu, install the free gemma3:4b model (the app tells you how)']),
 ('page', 'Page tools', 'Explain, translate or summarize anything you read on the web',
  'Select text on any website and a small toolbar appears: Explain, Translate, Summarize, Fix grammar, Rewrite. A floating button sits on every page; drag it anywhere. On Google and Bing, a card lets you ask the same question privately.',
  '04-page-tools.jpg', 'Selected text on a news article with the Offline AI toolbar, and a 3-point summary in the side panel',
  ['In the panel open ⚙️ <b>Models</b> → <b>Page tools</b> → <b>Turn on</b>, and allow access.', 'Select text on any page and choose an action, or hover the floating button for page actions.', 'Drag the floating button anywhere on the screen; it stays there on every site.'],
  ['Summarize, translate or chat with the whole page', 'Never shows on password or card fields', 'Hide it on any site with one click']),
 ('pdf', 'PDF tools', '11 PDF tools that never upload your file',
  'Merge, split, extract or remove pages, reorder, rotate, add page numbers or a watermark, sign with your own signature, and convert JPG ↔ PDF. Everything happens inside Chrome on your computer, so contracts and IDs stay private.',
  '08-pdf-tools.jpg', 'The Offline AI PDF tools page: merge, split, extract, remove, organize, rotate, page numbers, watermark, sign, JPG to PDF, PDF to JPG',
  ['Press <b>+</b> → <b>PDF tools</b> in the panel (or the button on the New Tab page).', 'Pick a tool and drop your files.', 'Press the green button and download the result. Nothing is uploaded.'],
  ['Merge PDF · Split PDF · Extract pages · Remove pages · Organize', 'Rotate · Page numbers · Watermark · Sign PDF', 'JPG/PNG → PDF · PDF → JPG', 'Clear messages for password-protected or damaged files']),
 ('shot', 'Screenshots', 'Snap any part of the screen and ask the AI about it',
  'Press <b>Alt+Shift+S</b>, drag a box, and the screenshot opens with Save, Copy and Ask buttons. "Fix this error" explains an error message in simple words; "Get the text" reads the text out of the picture.',
  '11-screenshot-reader.jpg', 'A screenshot of an error message with the AI explaining what it means and how to fix it',
  ['Press <b>Alt+Shift+S</b> (or the floating button → Screenshot an area).', 'Drag a box around what you want.', 'Press <b>Save PNG</b>, <b>Copy image</b>, or one of the Ask buttons.'],
  ['Reading pictures needs a vision model such as gemma3:4b in Ollama; the app shows the one command to install it']),
 ('rec', 'Screen recorder', 'Record your screen with your voice, saved as MP4',
  'Record the whole screen, one window or one tab, with your microphone and the computer sound. Pause and resume, pick Full HD or 2K, and the MP4 file goes straight to your Downloads folder.',
  '12-screen-recorder.jpg', 'The Offline AI screen recorder with microphone and system sound options and a Start recording button',
  ['Floating button → <b>Record screen</b>, or panel <b>+</b> → <b>Record screen</b>.', 'Press <b>Start recording</b> and choose a screen, window or tab.', 'Press <b>Stop</b>; the video is saved.'],
  ['Nothing is uploaded; no watermark; no time limit']),
 ('memory', 'Memory & tasks', 'It remembers what you tell it, and keeps your to-do list',
  'Say "remember that my company is …" and every letter and email uses it. Say "task: call Ali tomorrow" and it lands on your list with a date. These commands work instantly, even before any AI model is set up.',
  '05-memory-tasks.jpg', 'The Offline AI sidebar with tasks, knowledge files, memory and notes',
  ['Type <b>remember that …</b> or <b>yaad rakho …</b> to save a fact.', 'Type <b>task: …</b>, <b>remind me to …</b> or <b>… yaad dilana</b> to add a task.', 'Type <b>my tasks</b> to see them, and <b>done 1</b> when finished.'],
  ['Tasks show on the home screen, the sidebar and the New Tab page', 'Notes with /note …', 'Turn memory off any time; it is stored only on this computer']),
 ('newtab', 'New Tab', 'A New Tab page with search, AI, tasks and shortcuts',
  'One box for Google or Offline AI (press Tab to switch), your tasks for today, your own shortcuts and quick buttons for PDF tools and the recorder. Prefer Chrome\'s page? One click switches back.',
  '10-new-tab.jpg', 'The Mind XAI New Tab page with a Google / Offline AI search box, tools, tasks and shortcuts',
  ['Open a new tab. Chrome asks once if you want to keep this page: choose <b>Keep it</b>.', 'Type in the box and press Enter; press <b>Tab</b> to switch between Google and Offline AI.', 'Click <b>Edit</b> on Shortcuts to add your own sites.'],
  ['To go back to Chrome\'s page: "Use Chrome\'s new tab instead" at the bottom']),
 ('setup', 'Never stuck', 'If something does not work, it tells you exactly what to do',
  'No model? Ollama not running? Not enough memory? Instead of an error, you get the fix: numbered steps and the PowerShell commands to copy. Type /setup any time to see which models you have and which one each job needs.',
  '06-setup-guide.jpg', 'The /setup guide showing installed models per job and the command to install the missing one',
  ['Type <b>/setup</b> (or "model kaise install karun").', 'Copy the commands into PowerShell.', 'Come back and keep <b>⚡ Auto</b> selected.'],
  ['Answers in Roman Urdu if you write in Roman Urdu']),
]

COMMANDS = [('remember that …  /  yaad rakho …', 'Save a fact about you (name, company, address)'), ('forget …  /  bhool jao …', 'Remove a saved fact'), ('my memory', 'See everything saved'),
 ('task: …  /  remind me to …  /  … yaad dilana', 'Add a task (add "today", "tomorrow", "kal", "aaj")'), ('my tasks  /  mere kaam', 'List open tasks'), ('done 2', 'Mark task 2 as done'),
 ('/note …', 'Save a note'), ('/setup', 'Which models to install, with commands')]
KEYS = [('Alt + J', 'Open Offline AI'), ('Alt + Shift + S', 'Screenshot an area'), ('Ctrl + mouse wheel', 'Bigger or smaller text'), ('Ctrl + 0', 'Normal text size'), ('Tab (New Tab page)', 'Switch Google ↔ Offline AI')]

FAQS = [
 ('Is Offline AI really free?', 'Yes. The Chrome extension is free and has no account or sign-up. The AI models it uses are free and open too.'),
 ('Does it work without internet?', 'Yes, once a model is on your computer. You download a model once (from Ollama, or inside the browser), then chat, files, PDF tools and the recorder all work offline. Only things like Google search need the internet.'),
 ('Is my data sent anywhere?', 'No. Your messages, files, screenshots and recordings are processed on your own computer and saved only there. Mind XAI never receives them. Cloud models in Ollama are hidden and blocked on purpose.'),
 ('What computer do I need?', 'A normal Windows, Mac or Linux laptop with 8 GB of memory runs the small models well. 16 GB or more runs the bigger, smarter ones. A graphics card helps but is not required with Ollama.'),
 ('What is Ollama and do I need it?', 'Ollama is a free app that runs AI models on your computer. It is optional but recommended: it gives bigger and faster models. Without it, Offline AI can download a small model into the browser instead.'),
 ('Is it as good as ChatGPT?', 'For everyday writing, summaries and questions about your own files it is very useful. For the very hardest questions, big cloud models are still stronger. The trade-off is privacy, offline use and zero cost.'),
 ('Does it support Urdu?', 'Yes: Urdu script, Roman Urdu and English, plus a ready template for formal Urdu applications. The gemma3:4b model gives the best Urdu on a normal laptop.'),
 ('Can my company use it?', 'Yes. Teams use it for private documents that must not go to the cloud. For company setup, training or a branded version, contact Mind XAI on WhatsApp.'),
]

def page(head, top, FOOT, cta):
    ld_app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Offline AI by Mind XAI", "applicationCategory": "BrowserApplication", "applicationSubCategory": "AI assistant",
              "operatingSystem": "Windows, macOS, Linux, ChromeOS (Google Chrome)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
              "description": "Private AI in Chrome that works without internet: chat, chat with PDF, Word and Excel files, 11 PDF tools, Urdu letters, screenshots, screen recording, memory and tasks.",
              "url": SITE + "/offline-ai.html", "downloadUrl": STORE.split('?')[0], "image": SITE + "/assets/og-offline-ai.jpg",
              "screenshot": [SITE + "/assets/offline/" + f[4] for f in FEATURES], "featureList": [f[2] for f in FEATURES],
              "publisher": {"@type": "Organization", "name": "Mind XAI LLC", "url": SITE}}
    ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
    ld_how = {"@context": "https://schema.org", "@type": "HowTo", "name": "How to install Offline AI in Chrome", "totalTime": "PT10M",
              "step": [{"@type": "HowToStep", "name": "Add the extension", "text": "Open the Chrome Web Store page and press Add to Chrome."},
                       {"@type": "HowToStep", "name": "Install Ollama (recommended)", "text": "In PowerShell run: winget install --id Ollama.Ollama -e"},
                       {"@type": "HowToStep", "name": "Download a model", "text": "In PowerShell run: ollama pull qwen2.5:7b (or llama3.2:3b on 8 GB laptops)"},
                       {"@type": "HowToStep", "name": "Connect", "text": "Open Offline AI, go to Models, press Connect under Ollama and choose Auto."}]}
    extra = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld_app, ld_faq, ld_how))
    extra += '<meta name="keywords" content="offline AI, private AI, local AI Chrome extension, Ollama Chrome extension, chat with PDF offline, AI without internet, Urdu AI, offline PDF tools">'
    H = head('Offline AI for Chrome: Private AI That Works Without Internet | Mind XAI',
             'Free Chrome extension: private AI on your own computer. Chat, ask your PDF, Word and Excel files, 11 PDF tools, Urdu letters, screenshots and screen recording. Nothing is uploaded.',
             'offline-ai.html', extra)
    add_btn = f'<a class="btn hv ox-add" href="{STORE}" target="_blank" rel="noopener"><img src="assets/offline/brain-128.png" alt="" width="22" height="22">Add to Chrome, it\'s free</a>'
    toc = ''.join(f'<a href="#{f[0]}">{esc(f[1])}</a>' for f in FEATURES)
    feats = ''
    for i, (fid, kick, title, lead, img, alt, steps, extras) in enumerate(FEATURES):
        st = ''.join(f'<li>{s}</li>' for s in steps)
        ex = ''.join(f'<li>{esc(x)}</li>' for x in extras)
        feats += f'''<section class="band ox-feat{' ox-flip' if i % 2 else ''}" id="{fid}"><div class="wrap ox-row">
<div class="ox-text"><p class="kicker">{esc(kick)}</p><h2>{esc(title)}</h2><p class="lead">{lead}</p>
<div class="ox-how glass"><b>How to use it</b><ol>{st}</ol></div>{f'<ul class="ox-ex">{ex}</ul>' if ex else ''}</div>
<figure class="ox-pic"><img src="assets/offline/{img}" alt="{esc(alt)}" width="1280" height="800" loading="{'eager' if i == 0 else 'lazy'}" decoding="async"><figcaption>{esc(alt)}</figcaption></figure>
</div></section>'''
    cmds = ''.join(f'<tr><td><code>{esc(c)}</code></td><td>{esc(d)}</td></tr>' for c, d in COMMANDS)
    keys = ''.join(f'<tr><td><kbd>{esc(k)}</kbd></td><td>{esc(d)}</td></tr>' for k, d in KEYS)
    faqs = '<div class="faq glass">' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQS) + '</div>'
    gal = ''.join(f'<a href="assets/offline/{f}" target="_blank"><img src="assets/offline/{f}" alt="{esc(a)}" loading="lazy" width="1280" height="800"></a>' for f, a in [('07-tables.jpg', 'Comparison answered as a table'), ('09-merge-pdf.jpg', 'Merging three PDFs on the computer'), ('03-urdu-letters.jpg', 'Urdu application in a writing card')])
    body = f'''<main>
<section class="pagehead band ox-hero"><div class="wrap ox-row">
<div class="ox-text"><p class="kicker">Free Chrome extension · by Mind XAI</p><h1>Private AI that <span class="gt">works without internet</span></h1>
<p class="lead">Offline AI puts a ChatGPT-style assistant inside Chrome, but the AI runs on <b>your own computer</b>. Chat, ask your PDF and Excel files, write Urdu letters, use 11 PDF tools, take screenshots and record your screen. Nothing you type or open is uploaded.</p>
<div class="ox-cta">{add_btn}<a class="btn ghost" href="#install">How to install</a></div>
<ul class="ox-badges"><li>✓ Free, no sign-up</li><li>✓ Works offline</li><li>✓ Files never leave your PC</li><li>✓ English · Urdu · Roman Urdu</li></ul>
<p class="note ox-ver">New: <a href="desktop-app.html">Offline AI for Windows</a>, a free desktop app with its own engine. Newest version 2.7 (PDF tools, knowledge base, screenshots, recorder, New Tab) is rolling out on the Chrome Web Store.</p></div>
<figure class="ox-pic"><img src="assets/offline/01-private-ai-chat.jpg" alt="Offline AI side panel next to a web page" width="1280" height="800" fetchpriority="high"></figure>
</div></section>
<nav class="band ox-toc" aria-label="Features"><div class="wrap">{toc}<a href="#install">Install</a><a href="#commands">Commands</a><a href="#faq">FAQ</a></div></nav>
{feats}
<section class="band" id="install"><div class="wrap"><div class="sec-head"><div><p class="kicker">Setup · about 10 minutes</p><h2>How to install</h2></div><p class="lead">Step 1 is enough to start. Steps 2 to 4 give you bigger, smarter models through Ollama (free, recommended).</p></div>
<ol class="ox-steps">
<li class="glass"><b>Add to Chrome</b><p>Open the Chrome Web Store page and press <b>Add to Chrome</b>. Then pin the brain icon: puzzle icon → 📌.</p>{add_btn}</li>
<li class="glass"><b>Install Ollama</b><p>Open PowerShell (Start → type "PowerShell") and run:</p><pre><code>winget install --id Ollama.Ollama -e</code></pre><p class="note">Or download from <a href="https://ollama.com/download" rel="noopener">ollama.com/download</a>.</p></li>
<li class="glass"><b>Download a model</b><p>Pick by your computer's memory:</p><pre><code>ollama pull llama3.2:3b   # 8 GB laptops, fast
ollama pull qwen2.5:7b    # 16 GB, smarter
ollama pull gemma3:4b     # best Urdu + reads screenshots</code></pre></li>
<li class="glass"><b>Connect</b><p>Click the brain icon → ⚙️ <b>Models</b> → <b>Connect</b> under Ollama → choose <b>⚡ Auto</b>. Done. Type <b>/setup</b> any time to check.</p></li>
</ol></div></section>
<section class="band" id="commands"><div class="wrap grid2">
<div><p class="kicker">Cheat sheet</p><h2>Commands</h2><p class="lead" style="margin-bottom:16px">Type these in the chat. They work instantly, even without a model.</p><div class="ox-tbl glass"><table class="cmp"><tbody>{cmds}</tbody></table></div></div>
<div><p class="kicker">Keyboard</p><h2>Shortcuts</h2><p class="lead" style="margin-bottom:16px">Change them at chrome://extensions/shortcuts.</p><div class="ox-tbl glass"><table class="cmp"><tbody>{keys}</tbody></table></div></div>
</div></section>
<section class="band"><div class="wrap"><div class="sec-head"><div><p class="kicker">More screens</p><h2>See it in action</h2></div></div><div class="ox-gal">{gal}</div></div></section>
<section class="band" id="privacy"><div class="wrap grid2"><div><p class="kicker">Privacy</p><h2>Your computer, your data</h2></div><div class="glass ox-priv"><ul>
<li>The AI model runs on your computer. Messages, files, screenshots and recordings are processed there.</li><li>Chats, memory, tasks and knowledge files are saved in Chrome on your computer only. Delete them any time.</li>
<li>Cloud models are hidden and blocked, so a mistake cannot send your text to the internet.</li><li>Page tools only run after you turn them on, and never on password or card fields.</li>
<li>Read the full <a href="privacy.html#offline-ai-extension">privacy policy</a>.</li></ul></div></div></section>
<section class="band" id="faq"><div class="wrap"><div class="sec-head"><div><p class="kicker">Questions</p><h2>FAQ</h2></div></div>{faqs}</div></section>
<section class="band"><div class="wrap ox-final glass"><img src="assets/offline/brain-128.png" alt="" width="72" height="72"><div><h2>Try Offline AI free</h2><p class="lead">Private AI in Chrome. No account, no upload, no monthly bill.</p></div>{add_btn}</div></section>
''' + cta('Want Offline AI for your whole team?', 'Company setup, training, your own logo and a private knowledge base for your documents. Message us on WhatsApp.') + '</main>'
    return H + top('offline-ai.html') + body + FOOT + '</body></html>'

CSS4 = '''
/* --- Offline AI page --- */
.ox-row{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(24px,4vw,56px);align-items:center}
.ox-flip .ox-row{grid-template-columns:minmax(0,7fr) minmax(0,5fr)}.ox-flip .ox-text{order:2}
.ox-text h2{margin:8px 0 14px}.ox-text .lead{margin-bottom:18px}
.ox-pic{margin:0}.ox-pic img{width:100%;height:auto;display:block;border-radius:16px;border:1px solid var(--edge);box-shadow:0 30px 80px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.04)}
.ox-pic figcaption{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.ox-hero h1{margin:10px 0 16px}.ox-cta{display:flex;flex-wrap:wrap;gap:12px;margin:22px 0 16px}
.ox-add{display:inline-flex;align-items:center;gap:10px}.ox-add img{width:22px;height:22px}
.ox-badges{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:8px 18px;color:var(--teal);font-size:15px}
.ox-ver{margin-top:14px;font-size:13.5px}
.ox-toc{padding-block:6px}.ox-toc .wrap{display:flex;flex-wrap:wrap;gap:8px;justify-content:center}
.ox-toc a{border:1px solid var(--edge);background:var(--glass);border-radius:999px;padding:7px 14px;font-size:14px;text-decoration:none}.ox-toc a:hover{border-color:var(--lime)}
.ox-how{padding:16px 18px}.ox-how b{font-family:"Space Grotesk",Inter,sans-serif}.ox-how ol{margin:8px 0 0;padding-left:20px;display:grid;gap:6px;color:var(--mut)}.ox-how ol b{color:var(--ink);font-family:inherit}
.ox-ex{margin:14px 0 0;padding-left:20px;display:grid;gap:4px;color:var(--mut);font-size:15px}.ox-ex li::marker{color:var(--teal)}
.ox-steps{list-style:none;counter-reset:s;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.ox-steps li{counter-increment:s;padding:20px;display:flex;flex-direction:column;gap:10px}
.ox-steps li::before{content:counter(s);width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--grad);color:#07080d;font-weight:700}
.ox-steps b{font-family:"Space Grotesk",Inter,sans-serif;font-size:19px}.ox-steps p{color:var(--mut);font-size:15px}
.ox-steps pre{margin:0;background:#0b0d14;border:1px solid var(--edge);border-radius:10px;padding:10px 12px;overflow-x:auto;font-size:13px}
.ox-steps .btn{margin-top:auto;align-self:flex-start}
.ox-tbl{overflow-x:auto}.ox-tbl code,.ox-tbl kbd{font:13.5px ui-monospace,Consolas,monospace;color:var(--lime);white-space:nowrap}
.ox-tbl td:last-child{color:var(--mut)}
.ox-gal{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.ox-gal img{width:100%;height:auto;border-radius:14px;border:1px solid var(--edge);display:block}
.ox-priv{padding:20px 24px}.ox-priv ul{margin:0;padding-left:20px;display:grid;gap:10px;color:var(--mut)}
.ox-final{display:flex;align-items:center;gap:24px;padding:28px;flex-wrap:wrap}.ox-final>div{flex:1;min-width:220px}
@media(max-width:900px){.ox-row,.ox-flip .ox-row{grid-template-columns:minmax(0,1fr)}.ox-flip .ox-text{order:0}.ox-steps{grid-template-columns:minmax(0,1fr)}.ox-gal{grid-template-columns:minmax(0,1fr)}}
/* --- 3D city: lit and featured pins --- */
.world .pin.lit{border-color:var(--teal);background:rgba(16,22,34,.94);box-shadow:0 0 22px rgba(45,226,208,.35)}
.world .pin.hot{border-color:rgba(232,60,245,.65);box-shadow:0 0 0 1px rgba(232,60,245,.25),0 0 26px rgba(232,60,245,.35)}
.world .pin.hot::after{background:var(--mag)}
.world .pin.below::after{bottom:auto;top:-7px}
.world .pin.hot b{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
/* --- small "Add to Chrome" banner --- */
.oxb{position:fixed;left:50%;top:calc(76px + env(safe-area-inset-top,0px));transform:translate(-50%,-160%);z-index:30;display:flex;align-items:center;gap:12px;padding:10px 12px 10px 14px;max-width:min(560px,calc(100vw - 24px));border-radius:16px;background:rgba(16,18,28,.92);border:1px solid var(--edge);box-shadow:0 18px 50px rgba(0,0,0,.5);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);transition:transform .45s cubic-bezier(.2,.9,.25,1.1)}
.oxb[hidden]{display:none}
.oxb.on{transform:translate(-50%,0)}
.oxb img{width:34px;height:34px;flex:none}.oxb p{margin:0;font-size:14px;line-height:1.35}.oxb p b{display:block;font-size:14.5px}.oxb p span{color:var(--mut);font-size:13px}
.oxb .btn{padding:9px 14px;font-size:14px;white-space:nowrap}
.oxb .x{background:none;border:0;color:var(--mut);font-size:20px;cursor:pointer;padding:2px 6px;line-height:1}
@media(max-width:520px){.oxb p span{display:none}.oxb{gap:8px}.oxb .btn{padding:8px 10px;font-size:13px}}
@media(prefers-reduced-motion:reduce){.oxb{transition:none}}
'''

# Shown on desktop Chrome / Edge / Brave only, after a few seconds, not on the Offline AI page, and hidden for 14 days when closed.
# If the extension is already installed it answers through externally_connectable, and the banner stays hidden.
BANNER = f'''<div class="oxb" id="oxb" role="dialog" aria-label="Get Offline AI for Chrome" hidden><img src="assets/offline/brain-128.png" alt=""><p><b>Free: Offline AI for Chrome</b><span>Private AI that works without internet. Files never leave your PC.</span></p><a class="btn hv" id="oxb-go" href="{STORE.replace('utm_medium=website','utm_medium=banner')}" target="_blank" rel="noopener">Add to Chrome</a><button class="x" type="button" aria-label="Close">×</button></div>
<script>(function(){{var b=document.getElementById("oxb");if(!b)return;var K="mx_oxb",ID="{EXT_ID}";
var ua=navigator.userAgent,mob=/Mobi|Android|iPhone|iPad/i.test(ua),chromium=!!(navigator.userAgentData&&navigator.userAgentData.brands&&navigator.userAgentData.brands.some(function(x){{return /Chromium|Google Chrome|Microsoft Edge|Brave|Opera/.test(x.brand)}}))||/Chrome\\//.test(ua);
if(mob||!chromium||/offline-ai|desktop-app/.test(location.pathname))return;
try{{var t=+localStorage.getItem(K);if(t&&Date.now()-t<12096e5)return}}catch(e){{}}
function hide(save){{b.classList.remove("on");setTimeout(function(){{b.hidden=true}},500);if(save)try{{localStorage.setItem(K,Date.now())}}catch(e){{}}}}
b.querySelector(".x").onclick=function(){{hide(true)}};document.getElementById("oxb-go").addEventListener("click",function(){{hide(true)}});
function show(){{b.hidden=false;requestAnimationFrame(function(){{requestAnimationFrame(function(){{b.classList.add("on")}})}});setTimeout(function(){{if(b.classList.contains("on"))hide(false)}},20000)}}
function check(cb){{try{{if(window.chrome&&chrome.runtime&&chrome.runtime.sendMessage){{var done=false;chrome.runtime.sendMessage(ID,{{type:"ping"}},function(r){{if(done)return;done=true;void chrome.runtime.lastError;cb(!!(r&&r.installed))}});setTimeout(function(){{if(!done){{done=true;cb(false)}}}},800);return}}}}catch(e){{}}cb(false)}}
setTimeout(function(){{check(function(has){{if(!has)show()}})}},3500);}})();</script>'''
