# Extra content blocks for the Mind XAI site (back-office detail, services detail, badges, industries)
from icons import svg

def ic(n): return svg(n, 'ico')
def esc(t): return t.replace('&', '&amp;')

# ---- Back-office: 8 services ----
BO8 = [
 ('data', 'Data entry & processing', ['Orders, delivery notes, job sheets and trip records', 'Entry into your ERP, TMS, CRM or Excel files', 'Product lists, price lists and master data kept clean']),
 ('invoice', 'Invoicing, quotations & statements', ['Customer invoices with supporting documents attached', 'Quotations prepared from your rates and templates', 'Monthly statements, ageing reports and payment follow-up']),
 ('cart', 'Procurement support', ['Supplier quote comparison and purchase orders', 'Follow-ups on deliveries and pending orders', 'Purchase records for spare parts and consumables']),
 ('users', 'HR & payroll administration', ['Attendance, timesheets, overtime and leave records', 'Payroll inputs prepared for your approval', 'Employee files kept complete and up to date']),
 ('calendar', 'Documents & expiry tracking', ['Work permit, ID, licence and medical expiry alerts', 'Vehicle registration, insurance and permit renewals', 'Trade licence and contract renewal reminders']),
 ('shield', 'Compliance & document review', ['Insurance certificates (COIs), vendor and contractor documents', 'Checked against your rules, with missing items followed up', 'HSE, environmental and audit records organised']),
 ('box', 'Logistics & freight paperwork', ['Bills of lading, commercial invoices and packing lists', 'Shipment tracking updates and carrier follow-ups', 'Customs and delivery documents filed per job']),
 ('chart', 'Accounts support & reporting', ['Payables and receivables entries, bank reconciliations', 'Job, contract and branch cost sheets', 'Daily and monthly management reports']),
]
def bo8_cards(cls='grid4'):
    o = f'<div class="{cls}">'
    for n, t, li in BO8:
        o += f'<article class="card svc"><h3>{ic(n)}{esc(t)}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul></article>'
    return o + '</div>'
def bo8_tiles():
    return '<div class="grid4 tiles">' + ''.join(f'<div class="card tile">{ic(n)}<b>{esc(t)}</b></div>' for n, t, li in BO8) + '</div>'

CMP = [
 ('Paperwork', 'Staff spend hours on data entry, invoices and follow-ups', 'A dedicated team handles it on agreed timelines'),
 ('Cost', 'Each new role adds salary, benefits, recruitment and office cost', 'One monthly fee, often around half the in-house cost'),
 ('Speed to start', 'Weeks or months to recruit and train', 'A pilot can be live in about 2 weeks'),
 ('Scaling', 'A new contract means new hiring', 'The team grows or shrinks with your workload'),
 ('Records', 'Files spread across desks, emails and spreadsheets', 'One platform; every entry recorded and traceable'),
 ('Continuity', 'Work stops when someone is on leave', 'Cover is built in, so work continues'),
]
def cmp_table():
    rows = ''.join(f'<tr><th scope="row">{a}</th><td data-l="Hiring in-house">{b}</td><td data-l="Mind XAI back office">{c}</td></tr>' for a, b, c in CMP)
    return f'<div class="tw glass cmpw"><table class="cmp"><thead><tr><th></th><th>Hiring in-house</th><th>Mind XAI back office</th></tr></thead><tbody>{rows}</tbody></table></div>'

PLAT = [
 ('lock', 'Controlled access', 'Each user sees only what their role needs. You approve who has access.'),
 ('audit', 'Full audit trail', 'Every entry, change and approval is logged with name, date and time.'),
 ('db', 'Your data stays yours', 'Regular backups, and all records handed over at any time on request.'),
 ('plug', 'Works with your systems', 'We use your existing ERP, accounting software and Excel files. No forced change.'),
 ('clock', 'Your time zone', 'The team works in English and covers US, UK, European or GCC business hours.'),
 ('nda', 'Confidential', 'NDA as standard, and access only to the systems you choose.'),
]
def plat_grid():
    return '<div class="grid3">' + ''.join(f'<div class="card mini-card"><h3>{ic(n)}{t}</h3><p class="note">{d}</p></div>' for n, t, d in PLAT) + '</div>'

INDUSTRY = [
 ('truck', 'Logistics, transport & fleets', ['Trip sheets, PODs and driver logs', 'Freight documents and carrier follow-ups', 'Fuel, maintenance and vehicle document records']),
 ('shield', 'Insurance agencies & brokers', ['Policy data entry, endorsements and renewals', 'Claim intake, documents and status follow-ups', 'Certificates of insurance issued and checked, with expiry reminders', 'Quotes, premium invoices and statements']),
 ('db', 'Property & real estate', ['Listings and lease records kept up to date', 'Tenant files, rent tracking and arrears follow-up', 'Maintenance requests and vendor invoices logged']),
 ('box', 'Construction, facilities & trading', ['Subcontractor and vendor document checks', 'Purchase orders, delivery notes and stock records', 'Timesheets, site reports and cost sheets']),
]
def industry_grid():
    return '<div class="grid4">' + ''.join(f'<article class="card svc"><h3>{ic(n)}{esc(t)}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul></article>' for n, t, li in INDUSTRY) + '</div>'

KPI = [('Turnaround', 'Time from document received to entry complete'), ('Invoice cycle', 'Days from month-end to invoices issued'), ('Accuracy', 'Errors found per 1,000 entries'), ('Cost saved', 'Monthly cost compared with the same roles in-house')]
def kpi_grid():
    return '<div class="grid4">' + ''.join(f'<div class="card mini-card"><h3>{t}</h3><p class="note">{d}</p></div>' for t, d in KPI) + '</div>'

MODELS = [('Dedicated team', 'Recommended', 'Named people working your hours on agreed services, for one fixed monthly fee.'),
          ('Per-task service', 'Flexible', 'Pay per invoice, per document or per report. Good for peaks and new contracts.'),
          ('Hybrid', 'Combined', 'A core dedicated team, plus per-task help when volumes rise.')]
def models_grid():
    return '<div class="grid3">' + ''.join(f'<article class="card"><span class="tag2">{tg}</span><h3 style="margin-top:10px">{t}</h3><p class="note">{d}</p></article>' for t, tg, d in MODELS) + '</div>'

BOFAQ = [
 ('What work is not a good fit?', 'Tasks that need someone physically on site, or decisions that only your managers should make, such as approving payments. We prepare the work and you approve it.'),
 ('How does the team access our systems?', 'Through user accounts you create for them, with only the permissions the task needs. You can switch access off at any time, and every action is logged.'),
 ('How do you keep our data safe?', 'We sign an NDA before any data is shared, use named accounts with strong passwords and two-step login, and keep a record of who did what and when.'),
 ('Can the team work our business hours?', 'Yes. The team works in English and can cover US, UK, European or GCC office hours.'),
 ('What happens if we want to stop?', 'You can reduce or end the arrangement with 30 days\' notice. All your records and files are handed back to you.'),
]
def bofaq():
    return '<div class="faq glass">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in BOFAQ) + '</div>'

# ---- Services detail ----
SVC_DETAIL = f'''<section class="band tint" id="detail"><div class="wrap"><div class="sec-head"><h2>What each service includes</h2><p class="lead">The detail behind every card above, so you know exactly what you are buying.</p></div>
<div class="media"><img src="assets/ai-whatsapp.jpg" width="1344" height="756" alt="A phone showing an AI chat assistant conversation in a cafe" loading="lazy"><div><p class="kicker">Business AI automation</p><h3 class="h3big">AI that answers, captures and reports, around the clock</h3><div class="grid2" style="gap:14px;margin-top:14px">
<article class="card svc"><h3>{ic('chat')}WhatsApp &amp; website assistants</h3><ul><li>Answer customer questions 24/7 in English, Arabic, Urdu and other languages</li><li>Take bookings, quote requests and service complaints</li><li>Pass qualified leads to your sales team with full details</li><li>Driver and staff check-ins, delivery and job status updates</li></ul></article>
<article class="card svc"><img class="cimg" src="assets/ai-private.jpg" width="1344" height="756" alt="A small office computer running a private AI, shown as a glowing brain with a lock" loading="lazy"><h3>{ic('cpu')}Private AI &amp; workflow automation</h3><ul><li>A private AI assistant that runs on your own computer or server, with no outside cloud</li><li>Automatic lead capture and follow-up messages</li><li>Daily reports built from your sheets and systems</li><li>Document reading: data pulled from invoices and forms</li></ul></article></div></div></div>
<div class="media rev" style="margin-top:28px"><div class="laptop">{open(__import__('os').path.join(__import__('os').path.dirname(__file__),'laptop.svg')).read()}</div><div><p class="kicker">AI websites &amp; business systems</p><h3 class="h3big">Fast websites and simple systems that replace scattered spreadsheets</h3><div class="grid2" style="gap:14px;margin-top:14px">
<article class="card svc"><h3>{ic('web')}Business websites</h3><ul><li>Professional company websites, live in 7 to 14 days</li><li>SEO set up from day one so customers can find you</li><li>AI chat and lead forms built in, sent to your email or WhatsApp</li></ul></article>
<article class="card svc"><h3>{ic('dash')}Booking, quotation &amp; dashboard systems</h3><ul><li>Online booking and quotation request systems</li><li>Management dashboards for sales, jobs, fleet or stock</li><li>Built on your data, with training for your team</li></ul></article></div></div></div>
<div style="margin-top:34px"><p class="kicker">AI strategy call</p><h3 class="h3big">A clear plan showing where AI saves you time and money</h3><div class="grid4" style="margin-top:14px">
<div class="card mini-card"><h3>{ic('search')}Review</h3><p class="note">We look at your business and daily workflows with your managers.</p></div>
<div class="card mini-card"><h3>{ic('rank')}Rank</h3><p class="note">We list where AI and outsourcing save time and cost, ranked by payback.</p></div>
<div class="card mini-card"><h3>{ic('doc')}Plan</h3><p class="note">You receive a written action plan within 24 hours.</p></div>
<div class="card mini-card"><h3>{ic('coin')}Credit</h3><p class="note">The call fee is deducted if you go ahead with a project.</p></div></div></div>
</div></section>'''

# ---- Industries strip ----
IND = ['Logistics &amp; freight', 'Transport &amp; fleets', 'Waste &amp; environmental services', 'Construction &amp; contracting', 'Equipment rental', 'Facilities management', 'Property &amp; real estate', 'Trading &amp; distribution', 'Insurance', 'E-commerce &amp; retail']
INDSEC = '<section class="band"><div class="wrap"><div class="sec-head"><h2>Industries we serve</h2><p class="lead">We work remotely with growing companies in the USA, UK, Canada, Europe, the GCC and Asia.</p></div><div class="chips">' + ''.join(f'<span>{x}</span>' for x in IND) + '</div></div></section>'

# ---- Google Developer badges ----
BADGES = ['Google Developer Program member', 'Google Cloud Innovator', 'Google Cloud &amp; NVIDIA community', 'Google Maps Platform Innovators', 'Firebase Studio Developer Community', 'Google I/O 2026 registered', 'AI Explorer', 'Completed AI-powered travel app solution', 'GDG on Campus, University of Sharjah', 'Android Studio user', 'Chrome DevTools user', 'The Android Show, Fall 2025']
BADGESEC = '<section class="band"><div class="wrap"><div class="sec-head"><h2>Google Developer Program</h2><p class="lead">Community, learning and event badges on our founder\'s public Google Developer profile. These are not certifications; you can check them on the <a href="https://me.developers.google.com/u/mindxai" target="_blank" rel="noopener">public profile</a>.</p></div><div class="badges">' + ''.join(f'<div class="card"><img src="assets/badge-{i}.png" width="48" height="48" alt="" loading="lazy"><span>{b}</span></div>' for i, b in enumerate(BADGES)) + '</div></div></section>'

# ---- S-Node gallery ----
SNGAL = '<section class="band"><div class="wrap"><div class="sec-head"><h2>Inside the cab</h2><p class="lead">How S-Node is designed to sit in a truck: a small unit behind the dashboard, a driver display, and cab cameras.</p></div><div class="gal"><figure><img src="assets/snode-cab.jpg" width="800" height="547" alt="Concept visualisation of a truck cab with the S-Node unit and a driver display" loading="lazy"><figcaption>Concept visualisation: S-Node and driver display in the cab</figcaption></figure><figure><img src="assets/snode-unit.jpg" width="700" height="500" alt="Concept render of the S-Node unit with GPS, vehicle data and sensor ports" loading="lazy"><figcaption>S-Node prototype unit (concept render)</figcaption></figure></div></div></section>'

CSS = '''
/* --- added: detail sections --- */
.ico{width:22px;height:22px;flex:none;color:var(--teal);vertical-align:-4px;margin-right:10px}
.card.svc h3{display:flex;align-items:center;font-size:18px;line-height:1.3}
.card.svc ul{margin:12px 0 0;padding-left:18px;color:var(--mut);font-size:15px;display:grid;gap:6px}
.mini-card h3{display:flex;align-items:center;font-size:17px;margin-bottom:6px}
.tiles .tile{display:flex;align-items:center;gap:4px;padding:16px}
.tiles .tile b{font-size:15px;line-height:1.3}
.cmpw{padding:6px 6px;border-radius:18px}
.cmp{width:100%;border-collapse:collapse;font-size:15px;min-width:560px}
.cmp th,.cmp td{text-align:left;padding:12px 14px;border-bottom:1px solid var(--edge);vertical-align:top}
.cmp thead th{color:var(--ink);font-family:"Space Grotesk",Inter,sans-serif;font-size:16px}
.cmp tbody th{color:var(--ink);font-weight:600;width:22%}
.cmp td{color:var(--mut)}
.cmp td:last-child{color:var(--teal)}
.cmp tr:last-child th,.cmp tr:last-child td{border-bottom:0}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chips span{border:1px solid var(--edge);background:var(--glass);border-radius:999px;padding:7px 14px;font-size:15px}
.media{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:28px;align-items:start}
.media.rev{grid-template-columns:minmax(0,380px) minmax(0,1fr)}
.media>img,.media .laptop{width:100%;border-radius:18px;border:1px solid var(--edge)}.media>img{height:auto;aspect-ratio:16/9;object-fit:cover}
.media .laptop{background:#f4f1ff;padding:14px}
.h3big{font-size:clamp(22px,2.6vw,28px);line-height:1.2;margin-top:6px}
.gal{display:grid;grid-template-columns:1.25fr 1fr;gap:16px}
.gal figure{margin:0}
.gal img{width:100%;height:clamp(220px,32vw,400px);object-fit:cover;border-radius:18px;border:1px solid var(--edge);display:block}
.gal figcaption{font-size:13px;color:var(--mut);margin-top:8px}
.badges{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.badges .card{display:flex;align-items:center;gap:12px;padding:12px 14px;font-size:14px;line-height:1.3}
.badges img{width:48px;height:48px;flex:none;border-radius:50%}
.ctl-img{width:100%;height:clamp(180px,28vw,360px);object-fit:cover;border-radius:18px;border:1px solid var(--edge);display:block;margin-bottom:18px}

.steps.steps4{grid-template-columns:repeat(4,minmax(0,1fr))}
@media(max-width:900px){.steps.steps4{grid-template-columns:repeat(2,minmax(0,1fr))}.media,.media.rev{grid-template-columns:minmax(0,1fr)}.media>img{max-height:260px;object-fit:cover}.media .laptop{max-width:420px}.badges{grid-template-columns:repeat(2,minmax(0,1fr))}.gal{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.badges,.steps.steps4{grid-template-columns:minmax(0,1fr)}.cmp{min-width:0}.cmp thead{display:none}.cmp tr{display:block;padding:12px 6px;border-bottom:1px solid var(--edge)}.cmp tr:last-child{border-bottom:0}.cmp th,.cmp td{display:block;border:0;padding:3px 8px;width:auto!important}.cmp td::before{content:attr(data-l);display:block;font-size:12px;color:var(--ink);opacity:.7}}
'''
