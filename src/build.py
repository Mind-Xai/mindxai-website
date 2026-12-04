import os, json, html
D=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(os.path.dirname(D),'site'); os.makedirs(os.path.join(OUT,'assets'),exist_ok=True)
SITE='https://mindxai.org'
WA='https://wa.me/923118530321'
def wa(msg): return WA+'?text='+msg.replace(' ','%20').replace("'",'%27').replace(',','%2C')
NAV=[('index.html','Home'),('services.html','Services & pricing'),('fleet-ai.html','Fleet AI'),('about.html','About'),('blog.html','Blog'),('contact.html','Contact')]
ORG={"@context":"https://schema.org","@type":"Organization","name":"Mind XAI LLC","url":SITE,"logo":SITE+"/assets/logo.png","email":"founder@mindxai.org","telephone":"+92 311 8530321","address":{"@type":"PostalAddress","addressLocality":"Islamabad","addressCountry":"PK"},"founder":{"@type":"Person","name":"Wajahat Ali Khan"},"sameAs":["https://www.linkedin.com/company/mind-xai","https://x.com/Mind_X_Ai","https://www.instagram.com/Mind_X_Ai"]}

def head(title,desc,page,extra=''):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="claude:viewport-fit-sides" content="cover">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{SITE}/{'' if page=='index.html' else page}">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}/{'' if page=='index.html' else page}"><meta property="og:image" content="{SITE}/assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/assets/og.jpg"><meta name="theme-color" content="#07080d">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png"><link rel="manifest" href="site.webmanifest"><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/style.css">
<script type="application/ld+json">{json.dumps(ORG)}</script>{extra}</head><body><div class="aurora" aria-hidden="true"><i></i><i></i><i></i><i></i></div>'''

def top(page):
    links=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==page else ""}>{t}</a>' for h,t in NAV)
    return f'''<header class="top"><div class="wrap"><a class="brand" href="index.html"><img src="assets/logo.png" alt="Mind XAI logo">Mind XAI</a><nav class="nav" aria-label="Main">{links}</nav></div></header>'''

FOOT=f'''<footer class="foot band"><div class="wrap"><div><b>Mind XAI LLC</b><p>AI automation, websites and apps for growing businesses, and offline on-vehicle AI for logistics fleets.</p><p style="margin-top:12px">Islamabad, Pakistan · Delaware, USA</p></div>
<div><b>Services</b><a href="services.html#call">AI Strategy Call</a><a href="services.html#automation">Business AI Automation</a><a href="services.html#web">AI Websites &amp; Apps</a><a href="fleet-ai.html">Fleet AI Pilot</a></div>
<div><b>Company</b><a href="about.html">About</a><a href="contact.html">Contact</a><a href="privacy.html">Privacy Policy</a><a href="terms.html">Terms of Service</a></div>
<div><b>Contact</b><a href="{WA}">WhatsApp +92 311 8530321</a><a href="mailto:founder@mindxai.org">founder@mindxai.org</a><a href="https://www.linkedin.com/company/mind-xai">LinkedIn</a><a href="https://x.com/Mind_X_Ai">X / Twitter</a></div>
<small>© 2026 Mind XAI LLC. All rights reserved. Mind XAI LLC is a Delaware limited liability company operating from Islamabad, Pakistan.</small></div></footer>
<a class="wa" href="{WA}?text=Hi%20Mind%20XAI" aria-label="Chat on WhatsApp">WhatsApp</a>'''

def cta(t='Tell us what you want to improve',s='Send a message on WhatsApp. You get a reply, a clear scope and a fixed price before any work starts.'):
    return f'''<section class="cta band"><div class="wrap"><div><h2>{t}</h2><p>{s}</p></div><div class="btns"><a class="btn hv" href="{wa("Hi Mind XAI, I would like to discuss a project")}">Chat on WhatsApp</a><a class="btn ghost" href="contact.html">Send a brief</a></div></div></section>'''

SERV=[('call','AI Strategy Call','$49','/ 1 hour',['Review of your business and daily workflows','Where AI saves time and cost, ranked by payback','Written action plan within 24 hours'],'Book a call','Hi, I would like to book an AI Strategy Call',False),
('automation','Business AI Automation','from $199','',['WhatsApp and website chat assistants that answer customers 24/7','Private AI assistant that runs on your own computer, no cloud','Automatic lead capture, follow-ups and daily reports'],'Get a quote','Hi, I am interested in Business AI Automation',True),
('web','AI Websites & Apps','from $299','',['Fast business websites with SEO set up from day one','Booking, quote and dashboard systems','Mobile-first, with AI chat and lead forms built in'],'Get a quote','Hi, I would like a website or app',False),
('fleet','Fleet AI Pilot','from $1,500','/ 60 days',['For trucking, bus and logistics companies','On-vehicle AI: fatigue, harsh driving, faults and fuel','Keeps working with no signal; data stays with you'],'Apply for a pilot','Hi, I would like to discuss a Fleet AI Pilot',False)]
def cards():
    o=''
    for i,t,p,u,li,b,m,f in SERV:
        lis=''.join(f'<li>{x}</li>' for x in li)
        o+=f'''<article class="card{' feat' if f else ''}" id="{i}">{'<span class="tag">Most requested</span>' if f else ''}<h3>{t.replace('&','&amp;')}</h3><div class="price">{p} <small>{u}</small></div><ul>{lis}</ul><a class="btn {'hv' if f else 'sign'}" href="{wa(m)}">{b}</a></article>'''
    return o

STAGE='''<div class="stage" id="stage"><div class="hud"><div class="panel" aria-live="polite"><b id="f-id">PK-TRK 01</b><div>Speed <span id="f-spd">80 km/h</span> · Fuel <span id="f-fuel">62%</span> · Engine <span id="f-temp">88°C</span></div><div class="sig"><span class="dot" id="f-dot"></span><span id="f-sig">Cloud link: online</span></div></div><div class="panel"><b>S-Node event log</b><ul class="log" id="fleet-log"></ul></div></div>
<div class="ctrl"><button id="b-next">Next truck</button><button id="b-fatigue">Simulate fatigue</button><button id="b-follow" aria-pressed="false">Follow truck</button><button id="b-pause" aria-pressed="false">Pause</button><button id="b-night" aria-pressed="false">Day view</button></div><div class="hint">Drag to look around · Ctrl + scroll to zoom · tap a truck</div></div>'''
def vid(n): return f'<video class="hero-vid" autoplay muted loop playsinline preload="metadata" poster="assets/hero-{n}.jpg" aria-hidden="true"><source src="assets/hero-{n}.mp4" type="video/mp4"></video><div class="hero-shade" aria-hidden="true"></div><script>if(matchMedia("(prefers-reduced-motion: reduce)").matches)document.querySelectorAll(".hero-vid").forEach(function(v){{v.pause();v.removeAttribute("autoplay")}})</script>'
THREE='''<script src="assets/control.js"></script><script>(function(){var st=document.getElementById("stage");if(!st)return;var done=false;function load(){if(done)return;done=true;var a=document.createElement("script");a.src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";a.onload=function(){var b=document.createElement("script");b.src="assets/fleet3d.js";document.body.appendChild(b);};document.body.appendChild(a);}if(!("IntersectionObserver" in window)){load();return;}new IntersectionObserver(function(e,o){if(e[0].isIntersecting){o.disconnect();load();}},{rootMargin:"600px"}).observe(st);})();</script>'''

CTL='''<section class="band ctl-band"><div class="wrap"><div class="sec-head"><h2>Live fleet control room</h2><p class="lead">The same four trucks as the 3D view, seen the way a dispatcher sees them. Watch what happens to alerts when a truck loses signal.</p></div>
<div class="ctl glass"><div class="kpis"><div><span>Trucks on cloud</span><b id="k-on">4 / 4</b><small id="k-off">0 on S-Node</small></div><div><span>Alerts handled</span><b id="k-alerts">0</b><small>this session</small></div><div><span>Distance driven</span><b id="k-km">0</b><small id="k-offkm">0 km with no signal</small></div></div>
<div class="ctl-grid"><div class="ctl-card"><h3>Route map</h3><canvas id="ctl-map" aria-label="Route map with truck positions"></canvas></div>
<div class="ctl-card"><h3>Speed and fuel · <span id="ctl-sel">PK-TRK 01</span></h3><canvas id="ctl-chart" aria-label="Speed and fuel chart for the selected truck"></canvas><p class="legend"><i style="background:#2de2d0"></i>Speed km/h <i style="background:#b4f24a"></i>Fuel % <i style="background:rgba(232,60,245,.5)"></i>No signal</p></div></div>
<div class="ctl-grid"><div class="ctl-card"><h3>Fleet</h3><div class="tw"><table><thead><tr><th>Truck</th><th>Route</th><th>Speed</th><th>Fuel</th><th>Link</th><th>Alerts</th></tr></thead><tbody id="ctl-rows"></tbody></table></div></div>
<div class="ctl-card"><h3>Event feed <button class="mini" id="ctl-fatigue" type="button">Simulate fatigue</button></h3><ul class="feed" id="ctl-events"></ul></div></div></div>
<p class="note" style="margin-top:14px">Simulated demo data. In a pilot, this screen shows your own vehicles.</p></div></section>'''

STEPS='''<div class="steps"><div class="step"><div class="n">1</div><h3>Talk to us</h3><p>Message on WhatsApp or book a strategy call. Tell us the problem in your own words.</p></div><div class="step"><div class="n">2</div><h3>Fixed quote in 24 hours</h3><p>A clear scope, price and timeline. You approve before any work starts.</p></div><div class="step"><div class="n">3</div><h3>Build, launch, support</h3><p>We deliver, train your team and stay on WhatsApp for fixes and updates.</p></div></div>'''

FAQ=[('How fast can you deliver?','Most websites go live in 7 to 14 days. Chat and WhatsApp assistants take 5 to 10 days. A fleet pilot starts with a 2-week setup.'),
('Do you work with businesses outside Pakistan?','Yes. We work remotely with clients in the GCC, UK, USA and Canada, and price in USD. Pakistani businesses can pay in PKR.'),
('What does "offline AI" mean?','The AI model runs on a device you own, in your office or in the vehicle, so it keeps working without internet and your data is not sent to an outside cloud.'),
('How do payments work?','50% to start and 50% on delivery for fixed projects, by bank transfer or international card. Pilots are billed per phase.')]
def faq(): return '<div class="faq glass">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)+'</div>'
FAQLD='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]})+'</script>'

pages={}
pages['index.html']=(head('Mind XAI | AI Automation, Websites & Offline Fleet AI','Mind XAI builds AI automation, websites and apps for growing businesses, and offline on-vehicle AI for trucking and logistics fleets. Fixed prices, fast delivery.','index.html',FAQLD)+top('index.html')+f'''
<main><section class="hero band vhero">{vid("home")}<div class="wrap"><div class="hero-head"><div><div class="pill glass"><span class="dot"></span>AI studio · Islamabad · Delaware</div><h1>AI that works for your business, <span class="gt">even where the internet doesn't</span></h1><p class="lead" style="margin-top:16px">We build AI assistants, websites and apps for growing companies, and S-Node, an AI unit that rides inside trucks and keeps fleets safe on routes with no signal.</p></div><div class="hero-cta"><a class="btn hv" href="{wa("Hi Mind XAI, I would like to discuss a project")}">Chat on WhatsApp</a><a class="btn ghost" href="services.html">See prices</a></div></div>
{STAGE}</div></section>
{CTL}
<section class="strip band"><div class="wrap glass"><div><b>Fixed prices</b><span>Quote before any work starts</span></div><div><b>7–14 day delivery</b><span>For most websites and assistants</span></div><div><b>Private by design</b><span>AI that can run on your own hardware</span></div><div><b>Built from field experience</b><span>Fleet procurement and truck trading in the UAE</span></div></div></section>
<section class="band" id="services"><div class="wrap"><div class="sec-head"><h2>Four ways to start with AI</h2><p class="lead">Pick one service or combine them. Every price below is a starting point; you get a fixed quote after a short call.</p></div><div class="grid4">{cards()}</div><p class="note" style="margin-top:16px">Prices in USD. Local pricing available for Pakistan.</p></div></section>
<section class="band tint"><div class="wrap"><div class="sec-head"><h2>How a project runs</h2><p class="lead">No long contracts and no surprises. You talk to the person who builds your system.</p></div>{STEPS}</div></section>
<section class="band"><div class="wrap grid2"><div><h2>Questions people ask first</h2><p class="lead" style="margin-top:14px">Still unsure? Send a WhatsApp message and ask anything.</p></div>{faq()}</div></section>
{cta()}</main>'''+FOOT+THREE+'</body></html>')

pages['services.html']=(head('Services & Pricing | Mind XAI','Prices for AI strategy calls, business AI automation, AI websites and apps, and fleet AI pilots from Mind XAI.','services.html')+top('services.html')+f'''
<main><section class="pagehead band"><div class="wrap"><h1>Services and pricing</h1><p class="lead">Clear starting prices. A fixed quote after a short call. You approve before any work starts.</p></div></section>
<section class="band"><div class="wrap"><div class="grid4">{cards()}</div><p class="note" style="margin-top:16px">Prices in USD. 50% to start, 50% on delivery. Local pricing available for Pakistan.</p></div></section>
<section class="band tint"><div class="wrap grid2"><div><h2>What every project includes</h2></div><ul style="margin:0;padding-left:20px;color:var(--mut);font-size:17px"><li>One point of contact on WhatsApp from start to finish</li><li>Mobile-friendly design and basic SEO setup</li><li>Training video or session for your team</li><li>30 days of free fixes after launch</li><li>Your code, content and data belong to you</li></ul></div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>How it works</h2><p class="lead">From first message to launch.</p></div>{STEPS}</div></section>
{cta('Not sure which service fits?','Book the $49 strategy call. If you then hire us for a project, the call fee is deducted from the price.')}</main>'''+FOOT+'</body></html>')

pages['fleet-ai.html']=(head('Fleet AI & S-Node | Offline AI for Trucks | Mind XAI','S-Node runs AI inside the truck: fatigue and harsh-driving alerts, fault warnings and fuel monitoring that keep working with no signal. Apply for a 60-day pilot.','fleet-ai.html')+top('fleet-ai.html')+f'''
<main><section class="hero band vhero vfull">{vid("fleet")}<div class="wrap"><div class="hero-head"><div><div class="pill glass"><span class="dot"></span>Prototype · pilots open</div><h1>S-Node: the AI rides <span class="gt">inside the truck</span></h1><p class="lead" style="margin-top:16px">Cloud fleet tools go quiet where coverage drops. S-Node runs AI on board, alerts the driver on the spot and syncs only when the fleet chooses. Scroll down: the 3D view follows one truck through a no-signal zone.</p></div><div class="hero-cta"><a class="btn hv" href="{wa("Hi, I would like to discuss a Fleet AI Pilot")}">Apply for a pilot</a></div></div></div></section>
<section class="band story"><div class="wrap story-grid"><div class="story-steps">
<div class="story-step on" data-shot="0"><span class="n">1</span><h3>A fleet on the move</h3><p>Four trucks run a long route. Towers cover the north side. The south side, in magenta, has no signal, like many desert and mountain roads.</p></div>
<div class="story-step" data-shot="1"><span class="n">2</span><h3>The signal drops</h3><p>The camera follows a truck into the dead zone. A cloud-only system goes blind here. S-Node keeps every model running on board.</p></div>
<div class="story-step" data-shot="2"><span class="n">3</span><h3>The driver gets tired</h3><p>Eyes close for 1.8 seconds. S-Node warns the driver in the cab at once, with no internet, and logs the event. Watch the roof light flash.</p></div>
<div class="story-step" data-shot="3"><span class="n">4</span><h3>Back in coverage</h3><p>When the truck reaches a tower, S-Node sends a short summary to the depot. Video stays on the truck unless the fleet chooses to sync it.</p></div>
</div><div class="story-stick">{STAGE}</div></div></section>
{CTL}
<section class="band"><div class="wrap"><div class="sec-head"><h2>What S-Node watches</h2><p class="lead">Each unit connects to cab cameras and the vehicle data port and runs models locally.</p></div><div class="grid4">
<article class="card"><h3>Driver fatigue</h3><p class="note">Eye-closure and yawning detection with an in-cab warning in under a second.</p></article>
<article class="card"><h3>Risky driving</h3><p class="note">Harsh braking, lane drift and over-speed events logged with time and place.</p></article>
<article class="card"><h3>Vehicle health</h3><p class="note">Engine temperature and fault codes flagged before a breakdown on the road.</p></article>
<article class="card"><h3>Fuel</h3><p class="note">Sudden drops and long idling detected and reported to the depot.</p></article></div></div></section>
<section class="band tint"><div class="wrap grid2"><div><h2>The 60-day pilot</h2><p class="lead" style="margin-top:14px">From $1,500 for up to 5 vehicles. We are looking for 1–2 logistics companies in Pakistan, the GCC or Canada.</p></div><div class="steps" style="grid-template-columns:minmax(0,1fr)"><div class="step"><div class="n">1</div><h3>Weeks 1–2: setup</h3><p>Install units, connect cameras and data port, train dispatch.</p></div><div class="step"><div class="n">2</div><h3>Weeks 3–8: live routes</h3><p>Weekly report on alerts, fuel and uptime compared with your current tools.</p></div><div class="step"><div class="n">3</div><h3>Day 60: decision</h3><p>Keep the units on a monthly licence, or stop with no further cost.</p></div></div></div></section>
<section class="band"><div class="wrap"><p class="note">S-Node is at prototype stage. Pilot results will be published with each partner's permission. Hardware and features may change during development.</p></div></section>
{cta('Run S-Node on your routes','Tell us your fleet size, routes and the problem you want solved.')}</main>'''+FOOT+THREE+'</body></html>')

pages['about.html']=(head('About Mind XAI | Founder Wajahat Ali Khan','Mind XAI LLC is an AI studio founded in 2026 by Wajahat Ali Khan, with a background in fleet procurement, truck trading and property in the UAE and Pakistan.','about.html')+top('about.html')+'''
<main><section class="pagehead band"><div class="wrap"><h1>Built by people who have run vehicles, not just code</h1><p class="lead">Mind XAI LLC was founded in January 2026 to bring practical, private AI to businesses and fleets that the big cloud platforms do not serve well.</p></div></section>
<section class="band"><div class="wrap grid2"><figure class="founder"><img src="assets/founder.jpg" width="720" height="900" alt="Wajahat Ali Khan, founder and CEO of Mind XAI" loading="lazy"><figcaption><b>Wajahat Ali Khan</b><span>Founder &amp; CEO, Mind XAI LLC</span></figcaption></figure><div style="display:grid;gap:14px;align-content:start"><h2>Our story</h2><div style="display:grid;gap:14px;color:var(--mut);font-size:17px"><p>Our founder spent years buying fleet parts for a UAE transport operator and trading buses and trucks. He saw fleet tools stop working on desert and mountain routes, and companies uneasy about sending vehicle video to foreign servers.</p><p>Mind XAI builds two things: practical AI systems for growing businesses today, and S-Node, an on-board AI unit for fleets, now in prototype.</p><p>We are a small team. You speak directly to the person who builds your system.</p></div></div></section>
<section class="band tint"><div class="wrap"><h2 style="margin-bottom:28px">Team</h2><div class="grid2">
<article class="card"><h3>Wajahat Ali Khan</h3><p class="note">Founder &amp; CEO</p><p class="note">Purchasing for Emirates Transport (2026), manager and partner at East Link Global Contracting FZC in Ajman (2025–2026), and proprietor of Sahil Real Estate Construction &amp; Deals in Cars, Islamabad, since 2020.</p></article>
<article class="card"><h3>Steve Munich</h3><p class="note">Strategic Advisor</p><p class="note">Advises on growth strategy, partnerships and investment readiness.</p></article></div></div></section>
<section class="band"><div class="wrap grid2"><div><h2>Company details</h2></div><ul style="margin:0;padding-left:20px;color:var(--mut);font-size:17px"><li>Mind XAI LLC, a Delaware limited liability company</li><li>Operations: Islamabad, Pakistan</li><li>Founded: January 2026</li><li>Contact: founder@mindxai.org · +92 311 8530321</li></ul></div></section>'''+cta()+'</main>'+FOOT+'</body></html>')

pages['contact.html']=(head('Contact Mind XAI | WhatsApp, Email, Project Brief','Contact Mind XAI on WhatsApp +92 311 8530321 or email founder@mindxai.org. Send a project brief and get a fixed quote.','contact.html')+top('contact.html')+f'''
<main><section class="pagehead band"><div class="wrap"><h1>Contact us</h1><p class="lead">The fastest way is WhatsApp. Or fill in the brief below and send it from your WhatsApp in one tap.</p></div></section>
<section class="band"><div class="wrap grid2"><div style="display:grid;gap:18px"><div class="card"><h3>WhatsApp</h3><p>+92 311 8530321</p><a class="btn hv" href="{WA}?text=Hi%20Mind%20XAI">Open WhatsApp</a></div><div class="card"><h3>Email</h3><p>founder@mindxai.org</p></div><div class="card"><h3>Office</h3><p>Islamabad, Pakistan<br>Mind XAI LLC, Delaware, USA</p></div></div>
<form class="lead-form glass" id="brief"><h2 style="font-size:28px">Project brief</h2><label for="n">Your name<input id="n" required autocomplete="name"></label><label for="c">Company<input id="c" autocomplete="organization"></label><label for="s">Service<select id="s"><option>AI Strategy Call</option><option>Business AI Automation</option><option>AI Website or App</option><option>Fleet AI Pilot</option><option>Something else</option></select></label><label for="m">What do you want to improve?<textarea id="m" required></textarea></label><button class="btn hv" type="submit">Prepare WhatsApp message</button><div id="ok" class="ok" hidden></div></form></div></section></main>'''+FOOT+'''<script>{const f=document.getElementById('brief');f.addEventListener('submit',e=>{e.preventDefault();const v=id=>document.getElementById(id).value.trim();const t='Hi Mind XAI, I am '+v('n')+(v('c')?' from '+v('c'):'')+'. Service: '+v('s')+'. '+v('m');const u='https://wa.me/923118530321?text='+encodeURIComponent(t);const ok=document.getElementById('ok');ok.textContent='';const p=document.createElement('p');p.textContent='Your message is ready. Tap the link to open WhatsApp and press send:';const a=document.createElement('a');a.href=u;a.textContent='Open WhatsApp with this message';a.className='btn sign';a.style.marginTop='10px';ok.append(p,a);ok.hidden=false;});}</script></body></html>''')

def legal(page,title,desc,body):
    return head(title+' | Mind XAI',desc,page)+top(page)+f'<main><section class="pagehead band"><div class="wrap"><h1>{title}</h1><p class="lead">Last updated: 4 December 2026</p></div></section><section class="band"><div class="wrap legal glass">{body}</div></section></main>'+FOOT+'</body></html>'
pages['privacy.html']=legal('privacy.html','Privacy Policy','How Mind XAI LLC collects, uses and protects personal data.','''
<p>This policy explains how Mind XAI LLC ("Mind XAI", "we") handles personal data when you visit mindxai.org, contact us or use our services.</p>
<h2>Who we are</h2><p>Mind XAI LLC is a Delaware limited liability company operating from Islamabad, Pakistan. Contact: founder@mindxai.org, +92 311 8530321.</p>
<h2>Data we collect</h2><ul><li>Details you send us: name, company, phone, email and your message, through WhatsApp, email or forms.</li><li>Basic technical data from our website host, such as pages visited, browser type and approximate location, used in aggregate.</li><li>For clients: data needed to deliver the project, such as account access you choose to share.</li><li>For fleet pilots: vehicle and driver event data processed on the S-Node device. By design this stays on the client's hardware unless the client chooses to sync it.</li></ul>
<h2>How we use it</h2><ul><li>To reply to you and prepare quotes</li><li>To deliver, support and invoice our services</li><li>To improve our website and services</li><li>To meet legal and tax obligations</li></ul><p>We do not sell personal data.</p>
<h2>Sharing</h2><p>We share data only with providers that help us run the business (website hosting, email, payments, messaging) and only as needed, or when required by law.</p>
<h2>Retention</h2><p>Enquiries are kept for up to 24 months. Client records are kept as long as required for tax and legal purposes.</p>
<h2>Your rights</h2><p>You may ask to see, correct or delete your personal data, or object to its use, by emailing founder@mindxai.org. We reply within 30 days.</p>
<h2>Cookies</h2><p>Our website uses only cookies needed for it to work and basic, privacy-friendly analytics from our host.</p>
<h2>Security</h2><p>We use access controls and encrypted connections. No method is 100% secure, and we will tell affected clients promptly about any breach that affects them.</p>
<h2>Changes</h2><p>We may update this policy and will change the date above when we do.</p>''')
pages['terms.html']=legal('terms.html','Terms of Service','Terms for using mindxai.org and buying services from Mind XAI LLC.','''
<p>These terms apply to your use of mindxai.org and to services bought from Mind XAI LLC. A signed proposal or contract for a project takes priority over these terms.</p>
<h2>Quotes and payment</h2><p>Prices on the website are starting prices. Each project gets a written quote with scope, price and timeline. Unless agreed otherwise, 50% is due before work starts and 50% on delivery.</p>
<h2>Delivery and changes</h2><p>We deliver to the agreed scope. Changes outside the scope are quoted separately. Timelines depend on receiving your content and approvals on time.</p>
<h2>Ownership</h2><p>After full payment, you own the deliverables made for you. We may reuse general know-how and non-client-specific code. We may mention you as a client only with your permission.</p>
<h2>Support</h2><p>Projects include 30 days of free fixes for defects after launch. Ongoing support is available on a monthly plan.</p>
<h2>Fleet pilots</h2><p>S-Node is in prototype and is an assistance tool. It does not replace driver responsibility, vehicle maintenance or legal safety duties. Pilot terms are set in a separate agreement.</p>
<h2>Liability</h2><p>To the extent the law allows, our total liability for a project is limited to the amount paid for it, and we are not liable for indirect losses.</p>
<h2>Refunds</h2><p>The strategy call fee is refundable if we cancel. Project deposits are refundable for work not yet started.</p>
<h2>Law</h2><p>These terms are governed by the laws of the State of Delaware, USA, unless the project contract says otherwise.</p>
<h2>Contact</h2><p>founder@mindxai.org · +92 311 8530321</p>''')

# ---------- Blog ----------
POSTS=[
('offline-ai-for-trucks.html','Offline AI for trucks: keeping fleets safe where there is no signal','How on-vehicle (edge) AI keeps fatigue, harsh-driving and fault alerts working on routes with no mobile signal, and what to check before you buy.','Fleet AI','''
<p>Most fleet telematics and dashcam systems send data to the cloud first and think later. That works in cities. On long highways, desert routes and mountain passes, coverage drops, and so do the alerts that matter most.</p>
<h2>What "offline AI" means for a truck</h2>
<p>Offline, or edge, AI means the model runs on a small computer inside the vehicle. The camera and vehicle data are processed on board, so a warning can reach the driver in under a second whether or not the truck has a signal.</p>
<ul><li><b>Driver fatigue:</b> eye closure and yawning detected from a cab camera.</li><li><b>Risky driving:</b> harsh braking, lane drift and over-speed events.</li><li><b>Vehicle health:</b> engine temperature and fault codes from the data port.</li><li><b>Fuel:</b> sudden drops and long idling.</li></ul>
<h2>Why it matters on GCC and Pakistan routes</h2>
<p>Long-haul routes in the region cross stretches with weak or no coverage, often at night, which is exactly when fatigue risk is highest. A system that only works while connected leaves the riskiest part of the trip unwatched.</p>
<h2>Privacy is a second benefit</h2>
<p>When AI runs on the truck, the video does not need to leave it. The depot receives short event summaries, and the fleet decides what, if anything, to upload. That is simpler for data-protection rules and easier to explain to drivers.</p>
<h2>Five questions to ask any vendor</h2>
<ol><li>Which alerts still work with zero signal?</li><li>Where is driver video stored, and who can see it?</li><li>How fast does the in-cab warning fire?</li><li>What happens to events recorded offline when the truck reconnects?</li><li>Can we run a short pilot on our own routes before committing?</li></ol>
<p>Mind XAI's S-Node is built around these questions. It is at prototype stage, and we are running 60-day pilots with a small number of fleets. You can <a href="fleet-ai.html">try the live 3D demo</a> to see how it behaves in a no-signal zone.</p>'''),
('whatsapp-ai-assistant-small-business.html','WhatsApp AI assistant for small businesses: what it does and what it costs','A plain guide to WhatsApp and website AI assistants for small businesses in Pakistan and the GCC: what they can answer, setup steps, and typical starting prices.','Business AI','''
<p>For many businesses in Pakistan and the Gulf, WhatsApp is the main sales channel. Customers ask the same questions every day: price, availability, location, timings. An AI assistant can answer these instantly, day and night, and pass serious buyers to you.</p>
<h2>What a WhatsApp AI assistant can do</h2>
<ul><li>Answer common questions from your own price list, menu or catalogue</li><li>Collect the customer's name, need and budget before handing over to a person</li><li>Book appointments or site visits into a calendar</li><li>Send a daily summary of new leads to the owner</li><li>Reply in English and Urdu (Roman or script)</li></ul>
<h2>What it should not do</h2>
<p>It should not make promises you have not approved, quote prices it was not given, or pretend to be a person. A good setup tells the customer they are talking to an assistant and hands over to a human when needed.</p>
<h2>How setup works</h2>
<ol><li><b>A short call:</b> we list the questions you get most and the answers you want given.</li><li><b>Build:</b> the assistant is trained on your information and connected to WhatsApp Business or your website.</li><li><b>Test:</b> you and your team try it before customers see it.</li><li><b>Launch and adjust:</b> we review real conversations in the first weeks and improve the answers.</li></ol>
<h2>Cost</h2>
<p>At Mind XAI, business AI automation starts from $199, with a fixed quote before any work starts. Running costs depend on message volume and the WhatsApp provider. We explain both clearly before you decide.</p>
<p>Not sure if it fits your business? Book a <a href="services.html#call">$49 strategy call</a>, and the fee is deducted if you go ahead.</p>'''),
('driver-fatigue-detection-guide.html','Driver fatigue detection: a buyer’s guide for fleet managers','How camera-based driver fatigue detection works, what makes a system accurate and accepted by drivers, and how to run a fair pilot.','Fleet AI','''
<p>Fatigue is one of the hardest road risks to manage because drivers often do not notice it themselves. Camera-based detection gives an independent, real-time warning.</p>
<h2>How it works</h2>
<p>A small infrared camera faces the driver. An AI model tracks eye closure, blink length, head position and yawning. When the pattern crosses a threshold, for example eyes closed for more than about a second and a half, the system sounds an alarm in the cab and records the event.</p>
<h2>What separates a good system</h2>
<ul><li><b>Works at night:</b> infrared lighting so detection does not depend on daylight.</li><li><b>Works offline:</b> the warning must fire even with no signal. See our guide on <a href="blog-offline-ai-for-trucks.html">offline AI for trucks</a>.</li><li><b>Few false alarms:</b> drivers switch off or cover systems that beep too often.</li><li><b>Clear privacy rules:</b> drivers should know what is recorded and who sees it.</li></ul>
<h2>Getting drivers on board</h2>
<p>Present it as a safety aid, not surveillance. Share the rules in writing, show drivers their own reports, and reward safe driving rather than only punishing alerts.</p>
<h2>Running a fair pilot</h2>
<ol><li>Pick 3 to 5 vehicles on routes with night driving.</li><li>Record a baseline for two weeks: incidents, near-misses and driver feedback.</li><li>Run the system for six to eight weeks and compare.</li><li>Decide on facts: alerts per 1,000 km, false alarms, and what drivers say.</li></ol>
<p>Mind XAI's <a href="fleet-ai.html">Fleet AI pilot</a> follows this structure over 60 days, starting from $1,500 for up to five vehicles.</p>'''),
]
def blogpage(slug,title,desc,tag,body):
    ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BlogPosting","headline":title,"description":desc,"datePublished":"2026-12-04","author":{"@type":"Person","name":"Wajahat Ali Khan"},"publisher":{"@type":"Organization","name":"Mind XAI LLC","logo":{"@type":"ImageObject","url":SITE+"/assets/logo.png"}},"mainEntityOfPage":SITE+"/blog-"+slug})+'</script>'
    return head(title+' | Mind XAI',desc,'blog-'+slug,ld)+top('blog.html')+f'<main><section class="pagehead band"><div class="wrap"><p class="kicker">{tag} · 4 December 2026 · Wajahat Ali Khan</p><h1>{title}</h1><p class="lead">{desc}</p></div></section><section class="band"><div class="wrap legal glass article">{body}</div></section>'+cta()+'</main>'+FOOT+'</body></html>'
for slug,title,desc,tag,body in POSTS:
    pages['blog-'+slug]=blogpage(slug,title,desc,tag,body)
pages['blog.html']=head('Blog | AI for Business and Fleets | Mind XAI','Practical guides on business AI automation, WhatsApp assistants, offline fleet AI and driver safety from Mind XAI.','blog.html')+top('blog.html')+'<main><section class="pagehead band"><div class="wrap"><h1>Guides</h1><p class="lead">Practical notes on business AI and fleet safety. No hype.</p></div></section><section class="band"><div class="wrap grid3">'+''.join(f'<a class="card post" href="blog-{s}"><span class="tag2">{tg}</span><h3>{t}</h3><p class="note">{d}</p><span class="more">Read guide →</span></a>' for s,t,d,tg,b in POSTS)+'</div></section>'+cta()+'</main>'+FOOT+'</body></html>'

for name,src in pages.items():
    open(os.path.join(OUT,name),'w').write(src)
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}/{"" if p=="index.html" else p}</loc><lastmod>2026-12-04</lastmod></url>' for p in pages)+'</urlset>\n')
import shutil
for f in os.listdir(os.path.join(D,'assets')): shutil.copy(os.path.join(D,'assets',f),os.path.join(OUT,'assets',f))
open(os.path.join(OUT,'404.html'),'w').write(head('Page not found | Mind XAI','This page does not exist. Go back to Mind XAI.','404.html').replace('<link rel="canonical" href="https://mindxai.org/404.html">','<meta name="robots" content="noindex">').replace('href="assets/','href="/assets/').replace('href="site.webmanifest"','href="/site.webmanifest"')+top('').replace('href="','href="/').replace('src="assets','src="/assets')+'<main><section class="pagehead band"><div class="wrap"><p class="kicker">Error 404 · no signal here</p><h1>This road has no signal.</h1><p class="lead">The page you wanted does not exist or has moved. Our AI keeps working offline, but this link does not.</p><div class="btns" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn hv" href="/">Back to home</a><a class="btn ghost" href="/services.html">See services</a><a class="btn ghost" href="https://wa.me/923118530321?text=Hi%20Mind%20XAI">WhatsApp us</a></div></div></section></main>'+FOOT.replace('href="services','href="/services').replace('href="fleet','href="/fleet').replace('href="about','href="/about').replace('href="contact','href="/contact').replace('href="privacy','href="/privacy').replace('href="terms','href="/terms')+'</body></html>')
open(os.path.join(OUT,'site.webmanifest'),'w').write(json.dumps({"name":"Mind XAI","short_name":"Mind XAI","start_url":"/","display":"standalone","background_color":"#07080d","theme_color":"#07080d","icons":[{"src":"/assets/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"/assets/icon-512.png","sizes":"512x512","type":"image/png"}]}))
print('ok',list(pages))
