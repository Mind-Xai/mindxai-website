# Digital products sold through Gumroad (seller: mindxfounder). Prices must match Gumroad.
GUMROAD_USER='mindxfounder'
LIVE=True  # Gumroad products published 15 Dec 2026
GUM={'fleet-profit-tracker':'znwqig','fleet-maintenance-fuel-log':'ogtcwx','load-invoice-tracker':'deyjhp','insurance-coi-tracker':'ejvsig','freight-paperwork-101':'cebnxk','fleet-procurement-playbook':'dqiauk','fleet-owner-toolkit':'vxyrly'}
import json, html
PRODUCTS = [
  dict(slug='fleet-profit-tracker', name='Fleet Profit Tracker', price=29, kind='Excel template', page_exists=True, fmt='.xlsx (Excel, LibreOffice, Google Sheets)',
       short='See which cars make money each month after platform fees, repairs, insurance and loan payments.'),
  dict(slug='fleet-maintenance-fuel-log', name='Fleet Maintenance & Fuel Log', price=19, kind='Excel template',
       short='Fuel cost, MPG, maintenance spend, cost per mile and the next service due for every vehicle.',
       lead='Stop guessing which truck is eating your money. Log fill-ups and repairs in two simple sheets, and the summary shows cost per mile and which vehicles are due for service.',
       who='Owner-operators and small fleets (1 to 60 vehicles): trucks, vans, delivery and service vehicles.',
       incl=['<b>Vehicles sheet:</b> unit ID, model, current odometer and service interval.','<b>Fuel log:</b> price per gallon and MPG for every fill-up, worked out for you. Room for 400 fill-ups.','<b>Maintenance log:</b> parts, labour, days off road and service type, with a drop-down list. Room for 400 entries.','<b>Summary:</b> fuel cost, average MPG, maintenance cost, cost per mile, last service and next service due, with OVERDUE / DUE SOON / OK status.','How-to sheet, input cells marked in blue on yellow. Formulas only, no macros.'],
       cols=['Unit','Avg MPG','Fuel cost','Maintenance','Cost / mile','Next PM in','Status'],
       rows=[['TRK-101','6.6','$2,524','$490','$0.87','2,470 mi','OK'],['TRK-102','6.5','$1,293','$1,875','$2.55','1,860 mi','OK'],['VAN-07','17.5','$301','$635','$0.84','370 mi','DUE SOON']],
       fmt='.xlsx (Excel, LibreOffice, Google Sheets)'),
  dict(slug='load-invoice-tracker', name='Load & Invoice Tracker', price=24, kind='Excel template',
       short='Every load from pickup to payment: what to invoice, what is overdue and who owes you.',
       lead='Small carriers lose money on invoices that were never sent or never chased. This tracker shows every load\'s status, from waiting for POD to paid, and an aging table of unpaid money.',
       who='Owner-operators, small trucking companies and dispatch services handling up to 500 loads at a time.',
       incl=['<b>Loads sheet:</b> load number, customer, lanes, miles, linehaul, fuel surcharge and accessorials, with total and rate per mile worked out.','<b>Automatic status:</b> WAITING FOR POD, READY TO INVOICE, OPEN, OVERDUE or PAID, using your payment terms and today\'s date.','<b>Customers sheet:</b> loads, revenue, unpaid balance, overdue amount and average rate per mile for each customer.','<b>Aging table:</b> unpaid money in 0–30, 31–60, 61–90 and 90+ day buckets.','How-to sheet, input cells marked in blue on yellow. Formulas only, no macros.'],
       cols=['Load','Customer','Total','Rate / mile','Status'],
       rows=[['L-1001','Blue Ridge Foods','$1,035','$4.22','PAID'],['L-1002','Lakeside Supply','$965','$4.02','OVERDUE'],['L-1004','Prairie Mills','$760','$4.11','READY TO INVOICE'],['L-1005','Lakeside Supply','$995','$4.98','WAITING FOR POD']],
       fmt='.xlsx (Excel, LibreOffice, Google Sheets)'),
  dict(slug='insurance-coi-tracker', name='Insurance COI Tracker', price=15, kind='Excel template',
       short='Track certificates of insurance for carriers and vendors: expiry, minimum limits and missing holders.',
       lead='An expired or under-limit certificate of insurance can leave you exposed on a claim. List every policy once and the tracker flags what has expired, what expires soon and what is below your minimum.',
       who='Freight brokers, shippers, property managers and contractors who must hold current COIs from carriers, vendors or subcontractors.',
       incl=['<b>Settings:</b> your warning period and minimum limit for each policy type (auto liability, cargo, general liability, workers\' comp, umbrella).','<b>Certificates sheet:</b> one row per policy with insurer, policy number, limit, dates and whether you are named as certificate holder. Room for 500 policies.','<b>Automatic status:</b> EXPIRED, EXPIRING, BELOW MINIMUM, HOLDER MISSING or OK.','<b>Dashboard:</b> count of each status and what to do about it.','How-to sheet, input cells marked in blue on yellow. Formulas only, no macros.'],
       cols=['Company','Policy','Limit','Days left','Status'],
       rows=[['Eagle Haul LLC','Auto Liability','$1,000,000','76','OK'],['Swift Lane Transport','Auto Liability','$750,000','182','BELOW MINIMUM'],['Metro Forklift Repair','General Liability','$1,000,000','5','EXPIRING'],['Prime Dock Labor','Workers\' Comp','$500,000','−44','EXPIRED']],
       fmt='.xlsx (Excel, LibreOffice, Google Sheets)',
       note='The tracker helps you manage documents. It does not verify that a policy is valid; confirm with the insurer when in doubt.'),
  dict(slug='freight-paperwork-101', name='Freight Paperwork 101 (mini-course + certificate)', price=19, kind='Mini-course · PDF',
       short='Nine short lessons on rate confirmations, BOLs, PODs, accessorials, invoicing and getting paid, with a quiz and certificate.',
       lead='A short, practical course for new dispatchers, back-office assistants and owner-operators in US trucking. About 90 minutes of reading, with checklists you can print and a 15-question quiz.',
       who='New dispatchers, freight back-office staff and virtual assistants, owner-operators doing their own billing, and anyone hiring for those roles who wants a training guide.',
       incl=['<b>13-page course PDF</b> with nine lessons: the life of a load, the rate confirmation, the bill of lading, POD and OS&amp;D exceptions, accessorial charges, the invoice packet, quick pay and factoring, carrier onboarding documents, and the ten most common mistakes.','<b>Printable daily checklist.</b>','<b>15-question quiz.</b>','<b>Certificate of Completion:</b> email your quiz answers; score 12 of 15 or more and we email a certificate with your name, usually within two business days.'],
       cols=['Lesson','You will learn'],
       rows=[['2. Rate confirmation','The eight lines to check before signing, and spotting fake broker emails'],['4. POD &amp; exceptions','What a "clean" POD needs and how to record over, short and damaged freight'],['6. Invoice packet','The five documents to send, in order, so the invoice is not rejected'],['7. Getting paid','Net terms, quick pay, recourse vs non-recourse factoring, and an NOA']],
       fmt='PDF course + certificate by email',
       note='The certificate confirms completion of this Mind XAI course. It is not an accredited qualification, government licence or freight broker licence.'),
  dict(slug='fleet-procurement-playbook', name='Fleet Procurement Playbook + Quote Comparison Sheet', price=29, kind='Guide · PDF + Excel',
       short='A 10-chapter guide to buying vehicles, tires, parts and service for less, with a supplier quote comparison spreadsheet.',
       lead='Written by our founder from his work as a purchasing manager in fleet operations. A simple, repeatable way to buy for a fleet of 5 to 200 vehicles: specifications, quotes, total cost of ownership and negotiation.',
       who='Fleet owners, fleet managers and purchasing staff at trucking, delivery, rental and service companies.',
       incl=['<b>12-page playbook PDF</b>, 10 chapters: spend map, specifications, total cost of ownership, RFQs, comparing quotes, negotiation levers, buying used trucks, tires and parts, receiving and paying, and monthly KPIs.','<b>Ready-to-use templates:</b> RFQ email, used-vehicle checklist, new-supplier checklist.','<b>Vendor Quote Comparison spreadsheet:</b> up to 4 suppliers, total cost of ownership, weighted scoring and a recommended supplier.'],
       cols=['Supplier','Up-front','4-yr TCO','Weighted score','Rank'],
       rows=[['Northway Tire','$4,400','$4,760','4.45','2'],['Delta Fleet Supply','$4,330','$4,780','4.54','1'],['Rapid Truck Parts','$4,350','$5,070','3.48','3']],
       fmt='PDF + .xlsx'),
  dict(slug='fleet-owner-toolkit', name='Fleet Owner Toolkit (all 6 products)', price=79, kind='Bundle',
       short='All six products in one download: four Excel templates, the Freight Paperwork 101 course and the Procurement Playbook.',
       lead='Six products in one purchase: track profit per vehicle, fuel and maintenance, loads and invoices, and insurance certificates, plus the course and the procurement playbook. Bought separately: $135.',
       who='Small fleet and trucking business owners who want their numbers and paperwork in order in one go.',
       incl=['Fleet Profit Tracker (Excel)','Fleet Maintenance &amp; Fuel Log (Excel)','Load &amp; Invoice Tracker (Excel)','Insurance COI Tracker (Excel)','Freight Paperwork 101 mini-course with quiz and certificate (PDF)','Fleet Procurement Playbook + Vendor Quote Comparison (PDF + Excel)'],
       cols=['Product','Bought alone'],
       rows=[['Fleet Profit Tracker','$29'],['Fleet Maintenance &amp; Fuel Log','$19'],['Load &amp; Invoice Tracker','$24'],['Insurance COI Tracker','$15'],['Freight Paperwork 101','$19'],['Fleet Procurement Playbook','$29'],['<b>Total</b>','<b>$135</b> → <b>$79</b> in the bundle']],
       fmt='.zip with all files'),
]
ST={'OK':'profit','PAID':'profit','DUE SOON':'watch','OVERDUE':'losing','EXPIRED':'losing','EXPIRING':'watch','BELOW MINIMUM':'losing','READY TO INVOICE':'watch','WAITING FOR POD':'watch'}
def cell(v):
    return f'<span class="st st-{ST[v]}">{v}</span>' if v in ST else v
def table(p):
    h=''.join(f'<th>{c}</th>' for c in p['cols']); b=''.join('<tr>'+''.join(f'<td>{cell(v)}</td>' for v in r)+'</tr>' for r in p['rows'])
    return f'<div style="overflow-x:auto" class="glass"><table class="trk"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'
def buybox(p):
    return _buybox(p)
def buybtn(p,subj):
    if LIVE:
        return f'<a class="btn hv gumroad-button" href="https://{GUMROAD_USER}.gumroad.com/l/{GUM[p["slug"]]}?wanted=true" data-gumroad-overlay-checkout="true">Buy now · ${p["price"]}</a><p class="note" style="margin-top:12px">Secure checkout by Gumroad: card, PayPal, Apple Pay or Google Pay. You get the download link by email straight away.</p>'
    return f'<a class="btn hv" href="mailto:founder@mindxai.org?subject={subj}%20order">Buy now · ${p["price"]}</a><p class="note" style="margin-top:12px">Card checkout is being set up. Until it is live, email founder@mindxai.org to order.</p>'
def _buybox(p):
    subj=p['name'].replace('&','and').replace(' ','%20')
    return f'''<div class="card" style="margin-top:22px;max-width:520px"><p style="margin:0;font:700 44px 'Space Grotesk',sans-serif">${p['price']} <span style="font:500 16px Inter,sans-serif;color:var(--mut)">USD · one-time payment</span></p><p class="note" style="margin:6px 0 16px">Format: {p['fmt']}. Instant download after payment. Taxes calculated at checkout. 14-day money-back guarantee.</p>{buybtn(p,subj)}</div>'''
GUMJS='<script src="https://gumroad.com/js/gumroad.js"></script>' if LIVE else ''
def ld(p):
    return json.dumps({"@context":"https://schema.org","@type":"Product","name":html.unescape(p['name']),"description":p['short'],"brand":{"@type":"Brand","name":"Mind XAI"},"offers":{"@type":"Offer","price":f"{p['price']}.00","priceCurrency":"USD","availability":"https://schema.org/InStock","url":f"https://mindxai.org/{p['slug']}.html"}})
def page(p, head, top, FOOT):
    pg=p['slug']+'.html'
    note=f'<p class="note" style="margin-top:10px">{p["note"]}</p>' if p.get('note') else ''
    return (head(f"{html.unescape(p['name'])} | Mind XAI", p['short'], pg, f'<script type="application/ld+json">{ld(p)}</script>')+top(pg)+
    f'''<main><section class="pagehead band"><div class="wrap"><p class="kicker">Digital product · {p['kind']}</p><h1>{p['name']}</h1><p class="lead">{p['lead']}</p>{buybox(p)}</div></section>
<section class="band"><div class="wrap"><div class="sec-head"><h2>A look inside</h2><p class="lead">Example rows from the product.</p></div>{table(p)}{note}</div></section>
<section class="band"><div class="wrap grid2"><div><h2>What's included</h2><ul>{''.join(f'<li>{i}</li>' for i in p['incl'])}</ul></div>
<div><h2>Who it is for</h2><p>{p['who']}</p><h2>How you get it</h2><p>Pay once. You get a download link by email straight away. Use it inside your own business on all your computers.</p><h2>Questions</h2><p>Email founder@mindxai.org or WhatsApp +92 311 8530321. Read our <a href="terms.html">Terms</a>, <a href="refund-policy.html">Refund Policy</a> and <a href="privacy.html">Privacy Policy</a>. See <a href="products.html">all products</a>.</p></div></div></section></main>'''+FOOT+GUMJS+'</body></html>')
def store(head, top, FOOT):
    cards=''.join(f'''<a class="card post" href="{p['slug']}.html"><p class="kicker" style="margin:0 0 6px">{p['kind']}</p><h3>{p['name']}</h3><p class="note">{p['short']}</p><p style="font:700 26px 'Space Grotesk',sans-serif;margin:10px 0 4px">${p['price']}</p><span class="more">See details →</span></a>''' for p in PRODUCTS)
    return (head('Products: templates and courses for fleets | Mind XAI','Excel templates, a mini-course and a procurement guide for trucking, rental and fleet businesses. One-time prices from $15.','products.html')+top('products.html')+
    f'''<main><section class="pagehead band"><div class="wrap"><p class="kicker">Digital products</p><h1>Tools for fleet and trucking businesses</h1><p class="lead">Templates, a short course and a guide, built from real fleet and back-office work. One-time payment, instant download, 14-day money-back guarantee.</p></div></section>
<section class="band"><div class="wrap"><div class="grid3">{cards}</div><p class="note" style="margin-top:18px">Prices in USD. Checkout, payment and sales tax are handled by Gumroad. See our <a href="terms.html">Terms</a> and <a href="refund-policy.html">Refund Policy</a>.</p></div></section>
<section class="band"><div class="wrap"><div class="card" style="max-width:760px"><p class="kicker" style="margin:0 0 6px">Affiliate program</p><h2 style="margin-top:0">Earn 30% recommending our tools</h2><p>Work with trucking companies, dispatchers or fleet owners? Share our templates and course with your own link and earn 30% of every digital product sale (10% on services). Sign-up, tracking and payouts are handled by Gumroad.</p><a class="btn hv" href="https://mindxfounder.gumroad.com/affiliates">Become an affiliate</a></div></div></section></main>'''+FOOT+'</body></html>')
