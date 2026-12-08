# Growth pages for mindxai.org: industries, calculator, compare, glossary, how-we-work, security, forms
import json
from icons import svg
SITE = 'https://mindxai.org'
def ic(n): return svg(n, 'ico')

# ---------- Shared form (all Netlify forms use name="contact" with the same fields, so one email notification covers all) ----------
ALLF = ['name', 'email', 'company', 'phone', 'country', 'service', 'size', 'timeline', 'budget', 'nda', 'source', 'message']
def hidden_rest(used, src):
    o = f'<input type="hidden" name="form-name" value="contact"><input type="hidden" name="source" value="{src}">'
    for f in ALLF:
        if f not in used and f != 'source':
            o += f'<input type="hidden" name="{f}" value="">'
    return o + '<p hidden><label>Leave empty<input name="bot-field" tabindex="-1" autocomplete="off"></label></p>'

def mini_form(src, title, sub, btn, extra_field='', msg_default=''):
    used = ['name', 'email', 'company', 'message'] + (['size'] if extra_field else [])
    ef = extra_field
    return f'''<form class="lead-form glass" name="contact" method="POST" action="/thank-you.html" data-netlify="true" netlify-honeypot="bot-field">{hidden_rest(used, src)}
<h3 style="font-size:22px">{title}</h3><p class="note" style="margin-top:-6px">{sub}</p>
<label>Your name<input name="name" required autocomplete="name"></label><label>Work email<input name="email" type="email" required autocomplete="email"></label><label>Company<input name="company" autocomplete="organization"></label>{ef}
<input type="hidden" name="message" value="{msg_default}"><button class="btn hv" type="submit">{btn}</button></form>'''

def news_form(fid='nl-e'):
    return f'''<form class="news" name="contact" method="POST" action="/thank-you.html" data-netlify="true" netlify-honeypot="bot-field">{hidden_rest(['email', 'message'], 'newsletter')}<input type="hidden" name="message" value="Newsletter signup"><label for="{fid}"><b>Practical notes on AI and back-office work</b><span class="note">Occasional emails, no spam. Unsubscribe anytime.</span></label><div class="row"><input id="{fid}" name="email" type="email" required placeholder="you@company.com" autocomplete="email"><button class="btn sign" type="submit">Subscribe</button></div></form>'''

def quote_form():
    svc = ['Back-office team', 'Business AI automation', 'Website or app', 'Fleet AI pilot (S-Node)', 'AI strategy call', 'Not sure yet']
    size = ['1–10 people', '11–50 people', '51–200 people', '200+ people']
    tl = ['As soon as possible', 'Within 1 month', '1–3 months', 'Just exploring']
    bud = ['Under $1,000', '$1,000–$5,000', '$5,000–$20,000', '$20,000+', 'Not sure']
    def radios(name, opts):
        return '<div class="opts">' + ''.join(f'<label class="opt"><input type="radio" name="{name}" value="{o}" required><span>{o}</span></label>' for o in opts) + '</div>'
    return f'''<form class="lead-form glass qform" id="brief" name="contact" method="POST" action="/thank-you.html" data-netlify="true" netlify-honeypot="bot-field">{hidden_rest(ALLF, 'quote-form')}
<div class="qhead"><h2 style="font-size:26px">Get a fixed quote</h2><div class="qbar" aria-hidden="true"><i id="qbar"></i></div><p class="note" id="qstep">Step 1 of 4</p></div>
<fieldset class="qs" data-s="1"><legend>What do you need?</legend>{radios('service', svc)}</fieldset>
<fieldset class="qs" data-s="2" hidden><legend>How big is your company?</legend>{radios('size', size)}</fieldset>
<fieldset class="qs" data-s="3" hidden><legend>When do you want to start, and what budget do you have in mind?</legend>{radios('timeline', tl)}<p class="note" style="margin:12px 0 6px">Budget</p>{radios('budget', bud)}</fieldset>
<fieldset class="qs" data-s="4" hidden><legend>Where should we send the quote?</legend>
<label>Your name<input name="name" required autocomplete="name"></label><label>Work email<input name="email" type="email" required autocomplete="email"></label><label>Company<input name="company" autocomplete="organization"></label><label>Country<input name="country" autocomplete="country-name"></label><label>Phone or WhatsApp (optional)<input name="phone" type="tel" autocomplete="tel"></label><label>Anything else we should know?<textarea name="message"></textarea></label><label class="nda"><input type="checkbox" name="nda" value="Yes, send an NDA first"><span>Send me an NDA to sign before we discuss details</span></label></fieldset>
<p class="qerr note" id="qerr" hidden>Please choose an option to continue.</p>
<div class="qnav"><button class="btn ghost" type="button" id="qback" hidden>Back</button><button class="btn hv" type="button" id="qnext">Next</button><button class="btn hv" type="submit" id="qsend" hidden>Send and get my quote</button></div>
<p class="note">It goes straight to our founder's inbox. We reply within one business day, and we are happy to sign your NDA before you share details.</p></form>
<script>(function(){{var f=document.getElementById("brief");if(!f)return;var s=1,n=4,qs=f.querySelectorAll(".qs");function show(){{qs.forEach(function(x){{x.hidden=+x.dataset.s!==s}});document.getElementById("qback").hidden=s===1;document.getElementById("qnext").hidden=s===n;document.getElementById("qsend").hidden=s!==n;document.getElementById("qstep").textContent="Step "+s+" of "+n;document.getElementById("qbar").style.width=(s/n*100)+"%";document.getElementById("qerr").hidden=true}}
function ok(){{var fs=f.querySelector('.qs[data-s="'+s+'"]');var names={{}};fs.querySelectorAll("input[type=radio]").forEach(function(r){{names[r.name]=names[r.name]||!!fs.querySelector('input[name="'+r.name+'"]:checked')}});for(var k in names)if(!names[k])return false;return true}}
document.getElementById("qnext").onclick=function(){{if(!ok()){{document.getElementById("qerr").hidden=false;return}}s++;show()}};document.getElementById("qback").onclick=function(){{s--;show()}};
var p=new URLSearchParams(location.search).get("service");if(p){{f.querySelectorAll('input[name=service]').forEach(function(r){{if(r.value.toLowerCase().indexOf(p.toLowerCase())===0)r.checked=true}})}}show()}})();</script>'''

# ---------- Industries ----------
IND = [
 ('trucking-logistics', 'Trucking & logistics', 'truck', 'Back-office and AI support for trucking and logistics companies',
  'Trip sheets, PODs, driver files, fuel logs, invoices and customer statements: the paperwork behind every load, handled by a dedicated team.',
  ['Drivers and dispatchers end up doing admin instead of moving freight', 'Invoices go out late because PODs and paperwork are not matched', 'Driver licences, medicals and vehicle permits expire without warning'],
  ['Trip sheets, PODs and delivery dockets entered into your TMS', 'Customer invoicing, statements and payment follow-up', 'Fuel, tyre and maintenance logs per vehicle', 'Driver and vehicle document expiry alerts', 'Carrier and customer follow-ups by email', 'Daily load and revenue reports for management'],
  ['WhatsApp assistant for load status questions from customers', 'Automatic POD reading: data pulled from photos of signed documents', 'S-Node on-vehicle AI for fatigue and harsh-driving alerts, even with no signal (pilot stage)'],
  [('Can you work in our TMS?', 'Yes. The team works in the systems you already use, with accounts you create and control.'), ('Do you handle dispatch?', 'We support dispatch with data entry, tracking updates and follow-ups. Live dispatch decisions stay with your team.')]),
 ('freight-forwarding', 'Freight forwarding & customs', 'box', 'Back-office support for freight forwarders and customs brokers',
  'Bills of lading, commercial invoices, packing lists, customs entries and job costing, prepared accurately and filed per shipment.',
  ['Operations staff spend hours re-typing shipment documents', 'Job costing and invoicing lag behind shipments', 'Tracking updates and customer emails pile up'],
  ['Bills of lading, invoices and packing lists entered and checked', 'Shipment files opened and documents filed per job', 'Job costing sheets and customer invoicing', 'Tracking updates and carrier follow-ups', 'Customs document preparation support for your licensed broker to review', 'Weekly shipment and margin reports'],
  ['AI document reading: shipment data pulled from PDFs into your system', 'Customer shipment-status assistant on WhatsApp or your website', 'Automatic reminders for missing documents'],
  [('Do you file customs declarations?', 'No. We prepare and check documents; your licensed customs broker reviews and files them.'), ('Which systems do you work in?', 'CargoWise, Magaya, other forwarding systems or Excel, using accounts you control.')]),
 ('insurance-agencies', 'Insurance agencies & brokers', 'shield', 'Back-office support for insurance agencies and brokers',
  'Policy administration, claims support, certificates of insurance, quotes and premium billing, handled by a trained, NDA-bound team.',
  ['Producers and account managers drown in policy admin', 'COI requests and renewals are slow and error-prone', 'Claims follow-ups fall through the cracks'],
  ['Policy data entry, endorsements and renewals in your agency system', 'Certificates of insurance issued and checked against contract rules', 'Claim intake, document collection and status follow-ups', 'Quote preparation and comparison sheets', 'Premium invoices, statements and payment follow-up', 'Renewal and expiry reminder lists'],
  ['COI checking assistant that flags missing coverage against your rules', 'Client question assistant for policy documents and renewal dates', 'Automatic monthly renewal report'],
  [('Do you give insurance advice?', 'No. We handle administration only. Advice and binding decisions stay with your licensed staff.'), ('How is client data protected?', 'NDA as standard, named accounts, two-step login, and a full audit trail of every action.')]),
 ('property-management', 'Property management & real estate', 'db', 'Back-office support for property managers and real estate firms',
  'Listings, lease records, tenant files, rent tracking and maintenance logs kept accurate and up to date.',
  ['Property managers spend evenings on admin instead of tenants and owners', 'Rent arrears are noticed too late', 'Listings and lease data are out of date across systems'],
  ['Listings created and updated across portals', 'Lease and tenant records kept complete', 'Rent tracking, arrears lists and reminder follow-ups', 'Maintenance requests and vendor invoices logged', 'Owner statements and monthly reports', 'Document filing for leases, IDs and inspections'],
  ['WhatsApp assistant for viewing requests and tenant questions', 'Lead capture from listing enquiries into your CRM', 'Automatic lease expiry and renewal reminders'],
  [('Do you work with Arabic or Urdu documents?', 'Yes, the team can handle English, Urdu and Arabic documents.'), ('Can you work in our property software?', 'Yes, using accounts you create, or in shared spreadsheets if you prefer.')]),
 ('construction-contractors', 'Construction & contracting', 'cart', 'Back-office support for construction and contracting companies',
  'Purchase orders, subcontractor documents, timesheets, site reports and cost sheets, organised so projects stay on budget.',
  ['Site teams lose time on paperwork and purchase follow-ups', 'Subcontractor insurance and documents are not checked in time', 'Cost reports arrive too late to act on'],
  ['Purchase orders, quotation comparison and supplier follow-ups', 'Subcontractor and vendor document checks, including insurance certificates', 'Timesheets and payroll inputs for site staff', 'Delivery notes, stock and material records', 'Project cost sheets and monthly reports', 'Document control support: filing drawings, RFIs and transmittals'],
  ['Expiry alerts for subcontractor documents and permits', 'Daily site report summaries from WhatsApp messages', 'Dashboards for cost against budget per project'],
  [('Can you support document control?', 'Yes, with filing, registers and transmittals in your system. Technical approvals stay with your engineers.'), ('Do you work site hours?', 'The team can cover early starts and GCC, UK or US office hours.')]),
 ('waste-environmental', 'Waste & environmental services', 'truck', 'Back-office support for waste management and environmental services companies',
  'Collection trip data, weighbridge tonnage, municipality billing, workforce records and compliance reporting, all on one platform.',
  ['Many contracts, each with its own billing and monthly reports', 'Large fleets and field crews create heavy daily paperwork', 'Medical-waste and environmental records must be audit-ready'],
  ['Collection trip sheets and route logs entered daily', 'Weighbridge tickets and tonnage summaries per contract', 'Monthly invoices and statements for each municipality and client', 'Attendance, payroll inputs and visa or ID expiry tracking for crews', 'Medical-waste manifests and HSE records organised', 'Monthly KPI and ESG reports for clients and financiers'],
  ['Tonnage and route dashboards per contract', 'Automatic expiry alerts for vehicle and crew documents', 'S-Node fleet AI pilot for collection trucks on remote routes (prototype)'],
  [('Can you report per municipality?', 'Yes. Billing and reports are set up per contract, in the format each client needs.'), ('Do you handle ESG reporting?', 'We collect and organise the data and prepare the reports for your team to approve.')]),
 ('equipment-rental', 'Equipment rental & plant hire', 'wrench', 'Back-office support for equipment rental and plant hire companies',
  'Rental contracts, job sheets, operator records, maintenance logs and invoicing, kept accurate so no hire day goes unbilled.',
  ['Hire days are missed or billed late', 'Operator certificates and equipment inspections are hard to track', 'Maintenance history is scattered'],
  ['Rental contracts and off-hire records entered and checked', 'Job sheets and timesheets matched to invoices', 'Invoicing, statements and payment follow-up', 'Operator certificate and equipment inspection expiry alerts', 'Maintenance and repair logs per machine', 'Utilisation and revenue reports'],
  ['Utilisation dashboard per machine and site', 'WhatsApp assistant for availability and quote requests', 'Automatic reminders before inspections expire'],
  [('Can you catch unbilled hire days?', 'Yes. We match job sheets and off-hire dates to invoices every week and flag gaps.'), ('Do you work in our rental software?', 'Yes, with accounts you create and control.')]),
 ('ecommerce-retail', 'E-commerce & retail', 'invoice', 'Back-office support for e-commerce and retail businesses',
  'Product listings, order processing, supplier records, returns and customer support follow-ups, handled by a dedicated team.',
  ['Listings and prices are out of date across channels', 'Order issues and returns pile up', 'Supplier and stock records do not match'],
  ['Product listings, descriptions and price updates', 'Order processing, returns and refund records', 'Supplier purchase orders and stock records', 'Invoice and payment reconciliation', 'Customer email and chat follow-ups', 'Daily sales and stock reports'],
  ['Website and WhatsApp assistant for order and delivery questions', 'Automatic low-stock alerts', 'AI-written product descriptions reviewed by the team'],
  [('Which platforms do you work with?', 'Shopify, WooCommerce, marketplaces and Excel, using accounts you control.'), ('Can you cover weekends?', 'Shift cover can be agreed in the monthly quote.')]),
]

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj) + '</script>'
def crumbs(items): return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + '/' + u} for i, (n, u) in enumerate(items)]})

COMMON_FAQ = [('How quickly can we start?', 'After a free process review, a 2-week pilot can usually start within a week.'), ('How much does it cost?', 'A 2-week pilot is $450 for one team member, and a full-time dedicated team member starts from $899 per month. You get a fixed quote first.'), ('Is our data safe?', 'We sign an NDA before any data is shared, use named accounts with two-step login, and keep a full audit trail.')]

IMG = {'trucking-logistics': 'ind-logistics', 'freight-forwarding': 'ind-logistics', 'insurance-agencies': 'ind-insurance', 'property-management': 'ind-property', 'construction-contractors': 'ind-construction', 'waste-environmental': 'ind-waste', 'equipment-rental': 'ind-construction', 'ecommerce-retail': 'bo-docs', 'accounting-firms': 'bo-docs', 'healthcare-clinics': 'bo-team', 'law-firms': 'bo-docs', 'moving-relocation': 'ind-logistics'}
def banner(img, alt, pos='50% 50%'):
    return f'<section class="band bannerband"><div class="wrap"><img class="banner" style="object-position:{pos}" src="assets/{img}.jpg" width="1344" height="756" alt="{alt}" loading="eager" fetchpriority="high"></div></section>'
def industry_page(head, top, FOOT, cta, wa, d):
    slug, short, icon, h1, lead, pains, tasks, ai, faq = d
    page = f'industry-{slug}.html'
    allfaq = faq + COMMON_FAQ
    extra = crumbs([('Home', ''), ('Industries', 'industries.html'), (short, page)]) + ld({"@context": "https://schema.org", "@type": "Service", "name": h1, "serviceType": "Back-office outsourcing and business AI", "provider": {"@type": "Organization", "name": "Mind XAI LLC", "url": SITE}, "areaServed": "Worldwide", "url": SITE + '/' + page}) + ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in allfaq]})
    pl = ''.join(f'<div class="card"><p class="pain">{ic("alert")}<span>{p}</span></p></div>' for p in pains)
    tl = ''.join(f'<li>{t}</li>' for t in tasks)
    al = ''.join(f'<li>{t}</li>' for t in ai)
    fq = '<div class="faq glass">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in allfaq) + '</div>'
    others = ''.join(f'<a href="industry-{x[0]}.html">{x[1].replace("&", "&amp;")}</a>' for x in IND if x[0] != slug)
    return head(f'{h1} | Mind XAI', lead[:155], page, extra) + top('industries.html') + f'''
<main><section class="pagehead band"><div class="wrap"><p class="kicker"><a href="industries.html">Industries</a> · {short.replace('&', '&amp;')}</p><h1>{h1.replace('&', '&amp;')}</h1><p class="lead">{lead} Often for around half the cost of hiring in-house, on one secure platform where every entry is recorded.</p><div class="btns" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn hv" href="contact.html?service=Back-office#brief">Get a fixed quote</a><a class="btn ghost" href="calculator.html">Estimate your savings</a></div></div></section>
{banner(IMG.get(slug, 'bo-team'), 'Illustration: ' + short.replace('&', 'and') + ' work supported by a back-office team')}
<section class="band"><div class="wrap"><div class="sec-head"><h2>Sound familiar?</h2><p class="lead">The problems we hear most from {short.lower().replace('&', 'and')} teams.</p></div><div class="grid3">{pl}</div></div></section>
<section class="band tint"><div class="wrap grid2"><div><h2>What our team takes over</h2><p class="lead" style="margin-top:12px">A dedicated, AI-assisted team, trained on your rules and working your business hours. A person checks and signs off every task.</p></div><div class="card svc"><h3>{ic(icon)}Back-office tasks</h3><ul>{tl}</ul></div></div></section>
<section class="band"><div class="wrap grid2"><div><h2>Where AI helps next</h2><p class="lead" style="margin-top:12px">Once the routine work is steady, we add automation that saves more time.</p></div><div class="card svc"><h3>{ic('robot')}AI add-ons</h3><ul>{al}</ul></div></div></section>
<section class="band tint"><div class="wrap"><div class="sec-head"><h2>How we start</h2><p class="lead">Free review, fixed proposal, 2-week pilot on your real work, then scale. <a href="how-we-work.html">See every step</a>.</p></div><div class="chips"><span>NDA before any data is shared</span><span>Your systems, your accounts</span><span>Daily report</span><span>30 days' notice to stop</span><span>USD contract with a US company</span></div></div></section>
<section class="band"><div class="wrap grid2"><div><h2>Questions</h2><p class="lead" style="margin-top:14px">Something else? <a href="{wa('Hi, I have a question about back-office support')}">Ask on WhatsApp</a>.</p></div>{fq}</div></section>
<section class="band"><div class="wrap"><p class="note">Other industries: </p><div class="links-row">{others}</div></div></section>
{cta('Start with a 2-week pilot', 'Tell us the tasks your team spends the most time on. You get a plan and a fixed pilot price within one business day.')}</main>''' + FOOT + '</body></html>'

def industries_index(head, top, FOOT, cta):
    cards = ''.join(f'<a class="card post" href="industry-{s}.html"><h3>{ic(i)}{short.replace("&", "&amp;")}</h3><p class="note">{lead}</p><span class="more">See how we help →</span></a>' for s, short, i, h1, lead, *_ in IND)
    return head('Industries | Back-Office & AI Support by Industry | Mind XAI', 'Back-office teams and business AI for trucking, freight forwarding, insurance, property, construction, waste management, equipment rental and e-commerce companies worldwide.', 'industries.html', crumbs([('Home', ''), ('Industries', 'industries.html')])) + top('industries.html') + f'''
<main><section class="pagehead band"><div class="wrap"><h1>Industries we serve</h1><p class="lead">The same dedicated back-office team and AI tools, set up around how your industry works. We serve companies in the USA, UK, Canada, Europe, the GCC and Asia.</p></div></section>
<section class="band"><div class="wrap grid3 indgrid">{cards}</div></section>{cta()}</main>''' + FOOT + '</body></html>'

# ---------- Calculator ----------
def calculator(head, top, FOOT, cta, wa):
    form = mini_form('calculator', 'Want a fixed quote for these roles?', 'We send a written quote based on your real tasks within one business day.', 'Send me a quote', '<input type="hidden" name="size" id="calc-size" value="">', 'Calculator quote request')
    return head('Back-Office Savings Calculator | In-House vs Mind XAI', 'Estimate how much you could save by moving back-office roles such as data entry, invoicing and payroll admin to a dedicated Mind XAI team.', 'calculator.html', crumbs([('Home', ''), ('Savings calculator', 'calculator.html')])) + top('calculator.html') + f'''
<main><section class="pagehead band"><div class="wrap"><h1>Back-office savings calculator</h1><p class="lead">Enter what one back-office role costs you today. The estimate updates as you type.</p></div></section>
{banner('bo-docs', 'Invoice on a laptop and checked documents on a desk')}
<section class="band"><div class="wrap calc"><div class="glass calc-in"><label>How many back-office roles?<input type="number" id="c-n" min="1" max="200" value="3"></label><label>Monthly salary per role (USD)<input type="number" id="c-s" min="0" step="50" value="2500"></label><label>Extra costs on top of salary <output id="c-ov-o">30%</output><input type="range" id="c-ov" min="0" max="80" value="30"><span class="note">Benefits, visas, recruitment, training, office space and equipment.</span></label><label>Mind XAI monthly price per role (USD)<input type="number" id="c-m" min="0" step="50" value="899"><span class="note">Our starting price for a full-time dedicated team member. Your quote may differ.</span></label></div>
<div class="glass calc-out" aria-live="polite"><p class="note">Estimated yearly saving</p><div class="big" id="c-save">$0</div><p id="c-pct" class="lead" style="margin-top:4px"></p><div class="bars"><div><span>In-house per year</span><i id="b-in"></i><b id="c-in"></b></div><div><span>Mind XAI per year</span><i id="b-mx"></i><b id="c-mx"></b></div></div><p class="note" style="margin-top:14px">Estimate only. Your real cost depends on hours, shift and task complexity; we confirm it with a fixed written quote.</p></div></div></section>
<section class="band tint"><div class="wrap grid2"><div><h2>Make it real</h2><p class="lead" style="margin-top:12px">A free process review turns this estimate into a fixed monthly quote. Or start with a 2-week pilot for $450 and measure the result on your own work.</p><p style="margin-top:16px"><a class="btn ghost" href="back-office.html">See back-office services</a></p></div>{form}</div></section>
<script>(function(){{function $(i){{return document.getElementById(i)}}function f(v){{return "$"+Math.round(v).toLocaleString("en-US")}}function u(){{var n=Math.max(0,+$("c-n").value||0),s=Math.max(0,+$("c-s").value||0),o=+$("c-ov").value,m=Math.max(0,+$("c-m").value||0);$("c-ov-o").textContent=o+"%";var a=n*s*(1+o/100)*12,b=n*m*12,d=a-b;$("c-in").textContent=f(a);$("c-mx").textContent=f(b);$("c-save").textContent=d>0?f(d):"$0";$("c-pct").textContent=a>0?(d>0?Math.round(d/a*100)+"% lower than in-house":"In-house is cheaper at these numbers"):"";var mx=Math.max(a,b,1);$("b-in").style.width=(a/mx*100)+"%";$("b-mx").style.width=(b/mx*100)+"%";var cs=$("calc-size");if(cs)cs.value=n+" roles at $"+s+"/month, est. saving "+f(Math.max(d,0))+"/year"}}["c-n","c-s","c-ov","c-m"].forEach(function(i){{$(i).addEventListener("input",u)}});u()}})();</script>
{cta()}</main>''' + FOOT + '</body></html>'

# ---------- Compare ----------
def compare(head, top, FOOT, cta):
    rows = [('Time to start', 'Weeks to months to recruit and train', 'Days, but you manage the person', 'Weeks of onboarding and contracts', 'Pilot live in about 2 weeks'),
            ('Monthly cost', 'Salary plus benefits, office and recruitment', 'Low hourly rate, variable quality', 'Often large minimum contracts', 'Fixed monthly fee, often around half of in-house'),
            ('Who manages the work', 'Your managers', 'You do', 'Account manager, many layers', 'Our team lead, with a daily report'),
            ('Quality checks', 'Depends on your process', 'Usually none', 'Formal, but slow to change', 'AI checks plus a human sign-off on every task'),
            ('Records and audit trail', 'Spread across desks and email', 'Rarely', 'Usually yes', 'Every entry recorded on one platform'),
            ('Cover for leave', 'Work stops', 'Work stops', 'Yes', 'Yes, cover is built in'),
            ('Commitment', 'Employment contract', 'Per task', 'Long contracts', '30 days\' notice')]
    t = '<div class="tw glass cmpw"><table class="cmp cmp4"><thead><tr><th></th><th>Hiring in-house</th><th>Freelance marketplace</th><th>Large outsourcing firm</th><th>Mind XAI</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{r[0]}</th><td data-l="Hiring in-house">{r[1]}</td><td data-l="Freelance marketplace">{r[2]}</td><td data-l="Large outsourcing firm">{r[3]}</td><td data-l="Mind XAI">{r[4]}</td></tr>' for r in rows) + '</tbody></table></div>'
    return head('Mind XAI vs Hiring In-House vs Freelancers vs Large BPO | Compare', 'Compare the ways to get back-office work done: hiring in-house, freelance marketplaces, large outsourcing firms and a dedicated Mind XAI team.', 'compare.html', crumbs([('Home', ''), ('Compare options', 'compare.html')])) + top('compare.html') + f'''
<main><section class="pagehead band"><div class="wrap"><h1>Four ways to get back-office work done</h1><p class="lead">An honest comparison. Each option fits some companies; here is where a dedicated Mind XAI team fits best.</p></div></section>
<section class="band"><div class="wrap">{t}<p class="note" style="margin-top:14px">General comparison based on typical arrangements. Individual providers and hires vary.</p></div></section>
<section class="band tint"><div class="wrap grid2"><div><h2>When Mind XAI is the right fit</h2></div><ul style="margin:0;padding-left:20px;color:var(--mut);font-size:17px;display:grid;gap:8px"><li>You have steady, rules-based work: data entry, invoicing, statements, POs, payroll inputs, document checks</li><li>You want a named team that learns your process, not a different freelancer each week</li><li>You need records of who did what and when</li><li>You want to start small with a pilot before committing</li></ul></div></section>
<section class="band"><div class="wrap grid2"><div><h2>When it is not</h2></div><ul style="margin:0;padding-left:20px;color:var(--mut);font-size:17px;display:grid;gap:8px"><li>Work that needs someone physically on site</li><li>Decisions only your managers should make, such as approving payments</li><li>One-off tasks of a few hours: a freelancer may be simpler</li></ul></div></section>
<section class="band tint"><div class="wrap" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn hv" href="calculator.html">Estimate your savings</a><a class="btn ghost" href="contact.html?service=Back-office#brief">Get a fixed quote</a></div></section>
{cta()}</main>''' + FOOT + '</body></html>'

# ---------- Glossary ----------
GLOSS = [
 ('Back-office outsourcing', 'Moving routine administrative work, such as data entry, invoicing and payroll inputs, to an outside team that works in your systems under your rules.'),
 ('Business process outsourcing (BPO)', 'A broad term for contracting business tasks to an outside provider. Back-office outsourcing is one type of BPO.'),
 ('Audit trail', 'A record of who created, changed or approved each entry, and when. It makes work traceable and supports audits.'),
 ('Accounts receivable ageing', 'A report that groups unpaid customer invoices by how long they have been outstanding, used to prioritise follow-up.'),
 ('Certificate of insurance (COI)', 'A document that proves a company holds certain insurance coverage, often required from subcontractors and vendors.'),
 ('Bill of lading', 'A shipping document issued by a carrier that lists the goods, confirms receipt and acts as a contract of carriage.'),
 ('Proof of delivery (POD)', 'A signed document or record showing that goods were delivered, needed before invoicing in many logistics businesses.'),
 ('Data processing agreement (DPA)', 'A contract that sets how a service provider may handle personal data on behalf of a client, required under laws such as GDPR.'),
 ('Edge AI', 'Artificial intelligence that runs on a device close to where data is created, such as a computer inside a truck, rather than in a distant cloud.'),
 ('Offline AI', 'AI that keeps working without an internet connection because the model runs on local hardware.'),
 ('Telematics', 'Technology that collects and sends vehicle data, such as location, speed and engine status, to a fleet system.'),
 ('Driver fatigue detection', 'Camera-based AI that tracks eye closure, yawning and head position to warn a tired driver in real time.'),
 ('AI assistant', 'Software that answers questions or completes tasks in natural language, for example on WhatsApp or a website.'),
 ('Private AI', 'An AI system that runs on hardware you control, so your data is not sent to an outside provider.'),
]
def glossary(head, top, FOOT, cta):
    items = ''.join(f'<div class="card" id="{t.lower().replace(" ", "-").replace("(", "").replace(")", "")}"><h3>{t}</h3><p class="note">{d}</p></div>' for t, d in GLOSS)
    ldj = ld({"@context": "https://schema.org", "@type": "DefinedTermSet", "name": "Mind XAI glossary", "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": d} for t, d in GLOSS]})
    return head('Glossary: Back-Office Outsourcing, Edge AI & Fleet Terms | Mind XAI', 'Plain-English definitions of back-office outsourcing, audit trail, COI, bill of lading, POD, DPA, edge AI, offline AI, telematics and more.', 'glossary.html', ldj + crumbs([('Home', ''), ('Glossary', 'glossary.html')])) + top('glossary.html') + f'''
<main><section class="pagehead band"><div class="wrap"><h1>Glossary</h1><p class="lead">Plain-English definitions of the terms we use most.</p></div></section><section class="band"><div class="wrap grid2" style="gap:14px">{items}</div></section>{cta()}</main>''' + FOOT + '</body></html>'

# ---------- How we work (onboarding + service levels) ----------
def how(head, top, FOOT, cta):
    steps = [('Day 0', 'Agreement and NDA', 'We sign the NDA and the service agreement. You get a named team lead and a WhatsApp group.'),
             ('Days 1–3', 'Access and guides', 'You create user accounts for the team with only the access each task needs. We write a step-by-step guide for every task and you approve it.'),
             ('Days 4–14', 'Supervised start', 'The team works on real tasks while our lead checks every item. We fix questions quickly and update the guides.'),
             ('Week 3 onward', 'Steady work and reporting', 'A short daily report, a monthly review of turnaround, accuracy and cost, and changes agreed together.')]
    st = ''.join(f'<div class="step"><div class="n">{i + 1}</div><p class="kicker">{a}</p><h3>{b}</h3><p>{c}</p></div>' for i, (a, b, c) in enumerate(steps))
    sl = [('Reply to new enquiries', 'Within one business day'), ('Fixed proposal after review', 'Within 24 hours of the call'), ('Daily report', 'Every working day, by end of your business day'), ('Urgent client messages', 'Acknowledged within working hours, same day'), ('Monthly review', 'Turnaround, accuracy and cost, every month'), ('Ending the service', '30 days\' notice; all your records handed back')]
    slt = '<div class="tw glass cmpw"><table class="cmp"><thead><tr><th>What</th><th>Our commitment</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{a}</th><td data-l="Our commitment">{b}</td></tr>' for a, b in sl) + '</tbody></table></div>'
    return head('How We Work: Onboarding & Service Levels | Mind XAI', 'What happens after you sign with Mind XAI: NDA, access, task guides, supervised start, daily reports, monthly reviews and our service commitments.', 'how-we-work.html', crumbs([('Home', ''), ('How we work', 'how-we-work.html')])) + top('how-we-work.html') + f'''
<main><section class="pagehead band"><div class="wrap"><h1>What happens after you sign</h1><p class="lead">No surprises. Here is exactly how a back-office engagement starts and runs.</p></div></section>
<section class="band"><div class="wrap"><div class="steps steps4">{st}</div></div></section>
<section class="band tint"><div class="wrap"><div class="sec-head"><h2>Our service commitments</h2><p class="lead">Final service levels are written into your agreement.</p></div>{slt}</div></section>
<section class="band"><div class="wrap grid2"><div><h2>What we need from you</h2></div><ul style="margin:0;padding-left:20px;color:var(--mut);font-size:17px;display:grid;gap:8px"><li>A contact person who can answer questions in the first two weeks</li><li>User accounts for the systems the team will use</li><li>Examples of finished work, so we match your standard</li><li>Your rules: approval limits, naming, formats and deadlines</li></ul></div></section>
{cta()}</main>''' + FOOT + '</body></html>'

# ---------- Security & data ----------
def security(head, top, FOOT, cta):
    items = [('nda', 'NDA first', 'We sign a non-disclosure agreement before any data is shared, and every team member is bound by confidentiality terms.'),
             ('lock', 'Least access', 'The team uses accounts you create, with only the permissions each task needs. You can switch access off at any time.'),
             ('users', 'Named accounts', 'No shared logins. Every person has their own account with a strong password and two-step login where your systems support it.'),
             ('audit', 'Audit trail', 'Work is logged with who did what and when, so every entry can be traced.'),
             ('db', 'Your data stays yours', 'We do not sell or reuse client data. When the service ends, records are handed back and our copies deleted.'),
             ('shield', 'Privacy laws', 'We can sign a data processing agreement (DPA) for clients covered by GDPR or similar laws.')]
    g = ''.join(f'<div class="card mini-card"><h3>{ic(a)}{b}</h3><p class="note">{c}</p></div>' for a, b, c in items)
    return head('Security & Data Protection | Mind XAI', 'How Mind XAI protects client data: NDA first, least-privilege access, named accounts, audit trail, data return and DPA on request.', 'security.html', crumbs([('Home', ''), ('Security', 'security.html')])) + top('security.html') + f'''
<main><section class="pagehead band"><div class="wrap"><h1>Security and data protection</h1><p class="lead">Your documents, systems and customer data are the reason we exist. Here is how we protect them.</p></div></section>
{banner('secure-platform', 'Documents flowing through a shield and lock to authorised users')}
<section class="band"><div class="wrap grid3">{g}</div></section>
<section class="band tint"><div class="wrap grid2"><div><h2>Being straight with you</h2></div><div style="color:var(--mut);font-size:17px;display:grid;gap:10px"><p>Mind XAI is a young company. We do not hold SOC 2 or ISO 27001 certification today. We follow the practices above, put them in writing in your agreement, and will complete your vendor security questionnaire.</p><p>For S-Node fleet pilots, video is processed on the vehicle and stays there unless the fleet chooses to sync it.</p><p>Questions about security? Email <a href="mailto:founder@mindxai.org">founder@mindxai.org</a>.</p></div></div></section>
{cta()}</main>''' + FOOT + '</body></html>'

WAITLIST = '<section class="band tint" id="waitlist"><div class="wrap grid2"><div><h2>Join the S-Node pilot list</h2><p class="lead" style="margin-top:12px">S-Node is at prototype stage. Leave your details and fleet size, and we will contact you when pilot places open on your routes.</p></div>' + mini_form('snode-waitlist', 'S-Node pilot list', 'No spam. We contact you about pilots only.', 'Join the list', '<label>Fleet size<select name="size"><option>1–10 vehicles</option><option>11–50 vehicles</option><option>51–200 vehicles</option><option>200+ vehicles</option></select></label>', 'S-Node waitlist') + '</div></section>'

CSS2 = '''
/* --- added: growth pages --- */
.bannerband{padding-top:16px!important;padding-bottom:0!important}.banner{width:100%;height:clamp(200px,34vw,440px);object-fit:cover;border-radius:22px;border:1px solid var(--edge);display:block}.card .cimg{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:12px;margin-bottom:12px;display:block}
.qs[hidden],.qnav [hidden],.qerr[hidden]{display:none!important}
.pain{display:flex;gap:10px;align-items:flex-start;font-size:16px;line-height:1.45;margin:0}.pain .ico{margin-top:2px;color:var(--mag)}
@media(min-width:901px){.foot .wrap{grid-template-columns:minmax(0,1.6fr) repeat(4,minmax(0,1fr))}}
.links-row{display:flex;flex-wrap:wrap;gap:10px 18px;margin-top:8px}.links-row a{color:var(--teal);text-decoration:none}
.indgrid .post h3{display:flex;align-items:center}
.qhead{display:grid;gap:8px}
.qbar{height:6px;border-radius:6px;background:var(--glass2);overflow:hidden}.qbar i{display:block;height:100%;width:25%;background:var(--grad);transition:width .3s}
.qs{border:0;margin:0;padding:0;display:grid;gap:10px}.qs legend{font-weight:600;font-size:18px;margin-bottom:10px;padding:0}
.opts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.opt{display:block;cursor:pointer}.opt input{position:absolute;opacity:0;pointer-events:none}
.opt span{display:block;border:1px solid var(--edge);background:var(--glass);border-radius:12px;padding:11px 14px;font-size:15px;transition:border-color .2s,background .2s}
.opt input:checked+span{border-color:var(--teal);background:rgba(45,226,208,.14)}
.opt input:focus-visible+span{outline:2px solid var(--teal);outline-offset:2px}
.qnav{display:flex;gap:10px;justify-content:flex-end;flex-wrap:wrap}
.news{display:grid;gap:10px;margin-top:18px}.news label{display:grid;gap:4px}.news .row{display:flex;gap:8px;flex-wrap:wrap}.news input{flex:1 1 200px;min-height:44px;border-radius:12px;border:1px solid var(--edge);background:var(--glass);color:var(--ink);padding:0 12px;font:inherit}
.calc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px}
.calc-in,.calc-out{padding:24px;border-radius:20px;display:grid;gap:16px;align-content:start}
.calc-in label{display:grid;gap:6px;font-weight:500}
.calc-in input[type=number]{min-height:46px;border-radius:12px;border:1px solid var(--edge);background:var(--glass);color:var(--ink);padding:0 12px;font:inherit;font-size:17px}
.calc-in input[type=range]{accent-color:#2de2d0}
.calc-in output{color:var(--teal);font-weight:600}
.calc-out .big{font-family:"Space Grotesk",Inter,sans-serif;font-size:clamp(40px,6vw,64px);line-height:1;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.bars{display:grid;gap:12px;margin-top:10px}.bars div{display:grid;grid-template-columns:150px 1fr 110px;gap:10px;align-items:center;font-size:14px}.bars i{display:block;height:14px;border-radius:7px;background:var(--mag);min-width:4px;transition:width .3s}.bars div:last-child i{background:var(--teal)}.bars b{text-align:right}
.cmp4{min-width:820px}.cmp4 td:last-child{color:var(--teal)}
@media(max-width:900px){.calc{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.opts{grid-template-columns:minmax(0,1fr)}.bars div{grid-template-columns:1fr auto}.bars i{grid-column:1/-1;order:3}.cmp4{min-width:0}}
'''
