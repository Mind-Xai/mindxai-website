# Batch 3: resources/downloads, exit popup, time-trap, extra industries & glossary, Person schema
import more2
from more2 import ic, hidden_rest, ld, crumbs

DOCS = [
 ('back-office-outsourcing-checklist', 'Back-office outsourcing checklist', '20 questions to answer before you hand data entry, invoicing, payroll or document work to any provider.', 'Checklist', 'audit'),
 ('ai-automation-readiness-checklist', 'AI automation readiness checklist', 'Find the tasks where AI saves time, and what to prepare before you start.', 'Checklist', 'robot'),
 ('fleet-ai-pilot-preparation', 'Fleet AI pilot: what to prepare', 'Vehicles, baseline, people and rules for a fair 60-day on-vehicle AI pilot.', 'Checklist', 'truck'),
 ('sample-back-office-monthly-report', 'Sample monthly back-office report', 'The report a back-office client receives every month. Sample data, not a real client.', 'Sample report', 'chart'),
 ('sample-ai-assistant-daily-report', 'Sample AI assistant daily report', 'The morning summary from a WhatsApp and website assistant. Sample data, not a real client.', 'Sample report', 'chat'),
 ('sample-fleet-pilot-weekly-report', 'Sample fleet pilot weekly report', 'A week-4 report during a 60-day S-Node pilot. Sample data; S-Node is a prototype.', 'Sample report', 'eye'),
]
def doc_cards():
    return '<div class="grid3">' + ''.join(f'<a class="card post" href="assets/docs/{s}.pdf" target="_blank" rel="noopener"><span class="tag2">{t}</span><h3>{ic(i)}{n}</h3><p class="note">{d}</p><span class="more">Download PDF →</span></a>' for s, n, d, t, i in DOCS) + '</div>'

def resources(head, top, FOOT, cta):
    form = more2.mini_form('resources', 'Get new checklists by email', 'Occasional emails with new guides and templates. No spam.', 'Send me new guides', '', 'Resources signup')
    return head('Free Checklists & Sample Reports | Mind XAI', 'Free back-office outsourcing checklist, AI automation readiness checklist, fleet AI pilot preparation guide, and sample monthly, daily and weekly reports.', 'resources.html', crumbs([('Home', ''), ('Resources', 'resources.html')])) + top('resources.html') + f'''
<main id="main"><section class="pagehead band"><div class="wrap"><h1>Free checklists and sample reports</h1><p class="lead">Practical tools you can use today, whether you work with us or not. Sample reports show exactly what our clients receive; the figures in them are sample data.</p></div></section>
{more2.banner('resources', 'A blank checklist on a clipboard next to a tablet and coffee')}
<section class="band"><div class="wrap">{doc_cards()}</div></section>
<section class="band tint"><div class="wrap grid2"><div><h2>Want the next one?</h2><p class="lead" style="margin-top:12px">We add new checklists and templates regularly. Leave your email and we will send them when they are ready.</p></div>{form}</div></section>{cta()}</main>''' + FOOT + '</body></html>'

def downloads(head, top, FOOT):
    return head('Your downloads | Mind XAI', 'Your free Mind XAI checklists.', 'downloads.html', '<meta name="robots" content="noindex">') + top('downloads.html') + f'''
<main id="main"><section class="pagehead band"><div class="wrap"><h1>Thank you. Your checklists are ready.</h1><p class="lead">Download them below. We have also noted your email for new guides; reply "no" to any email to stop.</p></div></section>
<section class="band"><div class="wrap">{doc_cards()}</div></section></main>''' + FOOT + '</body></html>'

POPUP = '''<div class="xpop" id="xpop" hidden role="dialog" aria-modal="true" aria-labelledby="xpop-t"><div class="xpop-in glass"><button class="xpop-x" type="button" aria-label="Close">×</button><p class="kicker">Free download</p><h2 id="xpop-t">Before you go: the back-office outsourcing checklist</h2><p class="note">20 questions to ask any provider, plus our AI readiness and fleet pilot checklists. One page each, no fluff.</p>
<form name="contact" method="POST" action="/downloads.html" data-netlify="true" netlify-honeypot="bot-field">''' + hidden_rest(['email', 'message'], 'exit-popup-checklist') + '''<input type="hidden" name="message" value="Checklist download (exit popup)"><div class="row"><input name="email" type="email" required placeholder="you@company.com" autocomplete="email" aria-label="Work email"><button class="btn hv" type="submit">Send me the checklists</button></div></form><p class="note" style="margin-top:8px">Or <a href="resources.html">download without email</a>.</p></div></div>
<script>(function(){var p=document.getElementById("xpop");if(!p)return;var k="mx_xpop";function seen(){try{return localStorage.getItem(k)}catch(e){return 1}}function mark(){try{localStorage.setItem(k,Date.now())}catch(e){}}
var path=location.pathname;if(/contact|thank-you|downloads|resources/.test(path))return;
function show(){if(seen()||!p.hidden)return;mark();p.hidden=false;var i=p.querySelector("input[type=email]");setTimeout(function(){i&&i.focus()},50)}
function hide(){p.hidden=true}p.querySelector(".xpop-x").onclick=hide;p.addEventListener("click",function(e){if(e.target===p)hide()});document.addEventListener("keydown",function(e){if(e.key==="Escape")hide()});
var t0=Date.now();document.addEventListener("mouseout",function(e){if(!e.relatedTarget&&e.clientY<8&&Date.now()-t0>8000)show()});
if(matchMedia("(pointer:coarse)").matches){setTimeout(function(){if(document.visibilityState==="visible"&&(window.scrollY>window.innerHeight*1.5))show()},45000)}})();
(function(){var t0=Date.now();document.querySelectorAll('form[name="contact"]').forEach(function(f){f.addEventListener("submit",function(e){if(Date.now()-t0<2500){e.preventDefault()}})})})();</script>'''

IND_MORE = [
 ('accounting-firms', 'Accounting & bookkeeping firms', 'chart', 'Back-office support for accounting and bookkeeping firms',
  'Client data entry, bank reconciliations, invoice processing and month-end preparation, handled by a trained team so your accountants focus on advice.',
  ['Month-end and tax season overload the team', 'Senior staff spend hours on data entry', 'Client documents arrive late and incomplete'],
  ['Bookkeeping data entry in your accounting software', 'Bank and card reconciliations', 'Supplier invoice processing and payables entries', 'Sales invoicing and receivables follow-up for clients', 'Client document collection and reminder emails', 'Month-end checklists and working papers preparation'],
  ['AI reading of receipts and invoices into your software', 'Automatic reminders for missing client documents', 'Dashboards of open items per client'],
  [('Do you sign off accounts or file taxes?', 'No. Your qualified accountants review, sign off and file. We prepare the work.'), ('Which software do you use?', 'QuickBooks, Xero, Zoho Books, Sage or your own tools, with accounts you control.')]),
 ('healthcare-clinics', 'Clinics & healthcare practices', 'users', 'Administrative back-office support for clinics and healthcare practices',
  'Appointment admin, billing support, supplier orders and staff rosters, handled by a trained team under strict confidentiality.',
  ['Front-desk staff are stretched between patients and paperwork', 'Billing and claims admin falls behind', 'Supplier orders and stock records are not tracked'],
  ['Appointment reminders and rescheduling admin', 'Billing and insurance claim admin support', 'Supplier purchase orders and stock records', 'Staff rosters, timesheets and payroll inputs', 'Licence and certificate expiry tracking for staff', 'Monthly activity and revenue reports'],
  ['WhatsApp assistant for timings, location and booking requests', 'Automatic appointment reminders', 'Private AI that runs on your own computer for sensitive work'],
  [('Do you handle medical records or advice?', 'No clinical work and no medical advice. We handle administration only, with access limited to what each task needs.'), ('Can you meet privacy rules?', 'We sign an NDA and a data processing agreement, and follow your access rules. Tell us which laws apply to you.')]),
 ('law-firms', 'Law firms', 'doc', 'Administrative back-office support for law firms',
  'Matter opening, document filing, time-entry admin, billing and client follow-ups, handled confidentially so lawyers spend more time on legal work.',
  ['Lawyers lose billable hours to admin', 'Invoices go out late and time entries are incomplete', 'Documents are filed inconsistently'],
  ['Matter opening and client intake forms', 'Document filing and indexing in your system', 'Time-entry checks and billing preparation', 'Invoices, statements and payment follow-up', 'Court and deadline calendar admin for your lawyers to confirm', 'Monthly billing and work-in-progress reports'],
  ['AI summaries of long documents for lawyer review', 'Client intake assistant on your website', 'Automatic reminders for unbilled time'],
  [('Do you give legal advice?', 'No. We do administration only. All legal work and deadlines are checked by your lawyers.'), ('How is confidentiality handled?', 'NDA before any data is shared, named accounts, least-access permissions and a full audit trail.')]),
 ('moving-relocation', 'Moving & relocation companies', 'box', 'Back-office support for moving and relocation companies',
  'Survey bookings, quotations, job files, inventory lists, invoicing and customer follow-ups, handled so your crews keep moving.',
  ['Quote requests pile up and go cold', 'Job files and inventory lists are incomplete', 'Invoices and deposits are chased late'],
  ['Survey booking and quote preparation from your rates', 'Job files, inventory lists and move schedules', 'Customs and shipping documents for international moves, for your team to review', 'Invoicing, deposits and payment follow-up', 'Customer updates before and after each move', 'Weekly jobs and revenue reports'],
  ['WhatsApp assistant for quote requests and move-date questions', 'Automatic reminders before move day', 'Review requests sent after each completed move'],
  [('Can you send quotes in our name?', 'Yes, from your email or system, using your approved rates and templates.'), ('Do you handle international moves?', 'We prepare the documents; your team or broker checks and files them.')]),
]
GLOSS_MORE = [
 ('Purchase order (PO)', 'A document a buyer sends to a supplier listing the items, quantities and agreed prices. It becomes a contract once accepted.'),
 ('Days sales outstanding (DSO)', 'The average number of days it takes to collect payment after a sale. Lower is better for cash flow.'),
 ('Bank reconciliation', 'Matching the entries in your accounting records with your bank statement, and explaining any differences.'),
 ('Accounts payable', 'Money a company owes its suppliers for goods or services received but not yet paid.'),
 ('Statement of work (SOW)', 'A document that sets out the tasks, deliverables, timeline and price for a piece of work.'),
 ('Service level agreement (SLA)', 'A written commitment on service standards, such as response times and turnaround.'),
 ('Key performance indicator (KPI)', 'A number used to track how well work is going, such as accuracy or turnaround time.'),
 ('Endorsement (insurance)', 'A written change to an existing insurance policy, such as adding a vehicle or changing cover.'),
 ('Weighbridge ticket', 'A record of a vehicle\'s weight on a weighbridge, used to calculate the tonnage carried.'),
 ('CAN bus', 'The internal network that lets a vehicle\'s electronic units share data, such as engine speed and fault codes.'),
 ('Least-privilege access', 'A security rule where each user gets only the access their task needs, and nothing more.'),
 ('Two-step login (2FA)', 'Signing in with a password plus a second check, such as a code on your phone.'),
]
def person_ld(SITE):
    return ld({"@context": "https://schema.org", "@type": "Person", "name": "Wajahat Ali Khan", "jobTitle": "Founder & CEO", "worksFor": {"@type": "Organization", "name": "Mind XAI LLC", "url": SITE}, "image": SITE + "/assets/founder.jpg", "url": SITE + "/about.html", "sameAs": ["https://www.linkedin.com/in/wajahat-ali-khan-mindxai/", "https://me.developers.google.com/u/mindxai"]})

CSS3 = '''
/* --- added: batch 3 --- */
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
img,video,svg{max-width:100%}
img{height:auto}
.card img{max-width:100%}
.card .cimg,.media>img,.banner,.gal img,.ctl-img{display:block}
.skip{position:absolute;left:-9999px;top:8px;z-index:100;background:#fff;color:#000;padding:8px 14px;border-radius:8px}.skip:focus{left:12px}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible,summary:focus-visible{outline:2px solid var(--teal);outline-offset:2px}
.xpop{position:fixed;inset:0;z-index:90;background:rgba(5,6,12,.72);display:grid;place-items:center;padding:16px}.xpop[hidden]{display:none!important}
.xpop-in{max-width:520px;width:100%;padding:28px;border-radius:22px;position:relative;background:rgba(18,20,34,.96)}
.xpop-in h2{font-size:clamp(22px,3vw,28px);line-height:1.2;margin:6px 0 10px}.xpop .row{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.xpop input{flex:1 1 220px;min-height:46px;border-radius:12px;border:1px solid var(--edge);background:var(--glass);color:var(--ink);padding:0 12px;font:inherit}
.xpop-x{position:absolute;right:12px;top:10px;background:none;border:0;color:var(--ink);font-size:28px;line-height:1;cursor:pointer;padding:6px}
.nda{display:flex!important;gap:10px;align-items:flex-start;font-weight:400}.nda input{width:18px;height:18px;margin-top:3px;flex:none}
.inline-news{margin:28px 0 6px;padding:18px;border:1px solid var(--edge);border-radius:16px;background:var(--glass)}
@media print{.aurora,.top,.foot,.wa,.cta,.xpop,.btn,.lead-form{display:none!important}body{background:#fff;color:#000}.glass,.card{background:#fff!important;border:1px solid #ccc!important;box-shadow:none!important;color:#000}.lead,.note,.cmp td{color:#333!important}.gt{color:#000;-webkit-text-fill-color:#000}.calc-out .big{color:#000;-webkit-text-fill-color:#000}}
'''
