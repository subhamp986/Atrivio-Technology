"""Generates every HTML page of the Atrivio Technologies site.
Edit CONTACT below, run `python build.py`, and the pages are rebuilt."""
CONTACT = {"phone": "+1 (307) 201-6777", "tel": "+13072016777", "wa": "13072016777",
           "email": "info@atriviotechnologies.com",
           "address": "30 N Gould St, Sheridan, Wyoming 82801, US"}   # <- your real details
from urllib.parse import quote
WA_URL = "https://wa.me/" + CONTACT["wa"] + "?text=" + quote("Hello Atrivio Technologies, I would like to know more about your services.")
MAP_URL = "https://www.google.com/maps/search/?api=1&query=" + quote(CONTACT["address"])
WA_ICON = '<svg viewBox="0 0 24 24" width="30" height="30" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'

def _svg(p): return '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>'
ICON = {
 "staffing": _svg('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17.5" cy="9" r="2.4"/><path d="M17 14.2c2.4.3 4 2.3 4 4.8"/>'),
 "cloud": _svg('<path d="M7 18h10a4 4 0 0 0 .6-7.9A6 6 0 0 0 6.2 9.6 4.2 4.2 0 0 0 7 18z"/>'),
 "billing": _svg('<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/>'),
 "accounting": _svg('<path d="M4 20V10M10 20V4M16 20v-7M2 20h20"/>'),
 "target": _svg('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>'),
 "lock": _svg('<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
 "compass": _svg('<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>'),
 "shield": _svg('<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>'),
 "report": _svg('<path d="M6 3h12v18H6z"/><path d="M9 8h6M9 12h6M9 16h3"/>'),
 "bolt": _svg('<path d="M13 3L5 13h6l-1 8 8-10h-6z"/>'),
 "trend": _svg('<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>'),
 "check": _svg('<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>'),
 "tick": '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="var(--amber)"/><path d="M5.5 10.4l3 3 6-6.4" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
LOGO = '<a class="logo" href="index.html" aria-label="Atrivio Technologies home"><svg class="mark" viewBox="0 0 40 40" width="40" height="40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="var(--teal)"/><path d="M11 29 20 10l9 19" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M15 23.5h10" stroke="var(--amber)" stroke-width="3.4" stroke-linecap="round"/></svg><span class="lt">Atrivio<small>Technologies</small></span></a>'
def ph(cls, file, alt, w=None, h=None, eager=False):
    """Photo slot: shows assets/img/<file>. If the file is missing a soft placeholder is shown."""
    size = f' width="{w}" height="{h}"' if w and h else ''
    load = 'eager' if eager else 'lazy'
    return f'<div class="ph {cls}" data-file="Add photo: {file}"><img src="assets/img/{file}" alt="{alt}"{size} loading="{load}" onerror="this.style.display=\'none\'"></div>'

NAV = [("index.html","Home"),("about.html","About"),("services.html","Services"),("portfolio.html","Portfolio"),("faq.html","FAQ"),("contact.html","Contact")]
SERVICES = [
 ("staffing.html",ICON["staffing"],"Staffing Solutions","Skilled professionals for short-term cover, long-term roles and full teams."),
 ("cloud.html",ICON["cloud"],"Cloud Solutions","Move to the cloud, keep it secure and keep the monthly bill under control."),
 ("medical-billing.html",ICON["billing"],"Medical Billing","Clean claims, faster payments and fewer denials for healthcare practices."),
 ("accounting.html",ICON["accounting"],"Accounting & Bookkeeping","Accurate books, on-time filings and clear monthly reports."),
]

def page(fname, title, desc, body, hero=None):
    nav = "".join(f'<li><a href="{h}"{" class=on" if h==fname else ""}>{t}</a></li>' for h,t in NAV[:-1])
    nav += '<li><a class="btn" href="contact.html">Get in touch</a></li>'
    svc = "".join(f'<li><a href="{h}">{t}</a></li>' for h,_,t,_ in SERVICES)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Atrivio Technologies</title><meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800&family=Sora:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css"><script>document.documentElement.classList.add('js')</script></head><body>
<div class="progress" aria-hidden="true"></div>
<header class="site"><div class="wrap">{LOGO}
<button class="burger" aria-label="Open menu" aria-expanded="false">&#9776;</button>
<nav aria-label="Main"><ul>{nav}</ul></nav></div></header>
{hero or ""}
{body}
<footer><div class="wrap"><div class="cols">
<div>{LOGO}<p>Staffing, cloud, medical billing and accounting support for growing businesses.</p></div>
<div><h4>Company</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="portfolio.html">Portfolio</a></li><li><a href="faq.html">FAQ</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Reach us</h4><ul><li><a href="tel:{CONTACT["tel"]}">{CONTACT["phone"]}</a></li><li><a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a></li><li><a href="{MAP_URL}" target="_blank" rel="noopener">{CONTACT["address"]}</a></li><li><a href="{WA_URL}" target="_blank" rel="noopener">Chat on WhatsApp</a></li></ul></div>
</div><div class="copy">&copy; 2026 Atrivio Technologies. All rights reserved.</div></div></footer>
<a class="wa" href="{WA_URL}" target="_blank" rel="noopener" aria-label="Chat with Atrivio on WhatsApp"><span class="wa-tip">Chat with us</span>{WA_ICON}</a>
<script src="assets/main.js"></script></body></html>'''

def inner(fname, title, lead):
    return f'<div class="page-hero"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / {title}</div><h1>{title}</h1><p>{lead}</p></div></div>'

def cta(text="Tell us what you need and we will reply within one working day."):
    return f'<div class="cta"><div class="wrap"><h2>Ready to talk?</h2><p>{text}</p><a class="btn" href="contact.html">Contact Atrivio</a></div></div>'

def cards():
    return '<div class="grid g4">'+"".join(f'<a class="card" href="{h}"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p><span class="more">Learn more</span></a>' for h,i,t,d in SERVICES)+'</div>'

pages = {}

# HOME
hero = f'''<div class="hero2"><div class="wrap">
<div class="hcopy"><h1>Reliable people, systems and numbers behind every business</h1>
<p>Atrivio Technologies takes care of hiring, cloud tools, medical billing and bookkeeping, so you can spend your time on growth.</p>
<ul class="chips"><li>{ICON["tick"]}Staffing</li><li>{ICON["tick"]}Cloud</li><li>{ICON["tick"]}Medical billing</li><li>{ICON["tick"]}Accounting</li></ul>
<div class="acts"><a class="btn accent" href="contact.html">Get started today</a><a class="btn ghost" href="services.html">Explore services</a></div></div>
<div class="hvis">{ph("hero-img","hero.jpg","Smiling Atrivio team standing together in a bright office corridor",1200,960,True)}<div class="floatcard"><b>One contact</b><span>for every service you use</span></div></div>
</div></div>'''
pages["index.html"] = ("Home","Atrivio Technologies offers staffing, cloud, medical billing and accounting solutions for modern enterprises.", f'''
<section><div class="wrap split rev"><div class="collage">{ph("c1","about-1.jpg","Two colleagues discussing work on a laptop",700,800)}{ph("c2","about-2.jpg","Professional reviewing a report at his desk",700,400)}{ph("c3","about-3.jpg","Team meeting around a table in a modern office",700,400)}</div>
<div><h2>A partner that keeps the work moving</h2>
<p>We are a business solutions company for organisations that want dependable support without building every department themselves.</p>
<div class="point"><div class="ico">{ICON["staffing"]}</div><div><h3>Four services, one team</h3><p>Hiring, cloud, billing and accounting handled by people who already know your business.</p></div></div>
<div class="point"><div class="ico">{ICON["accounting"]}</div><div><h3>Clear prices, clear reports</h3><p>You always know what you are paying for and what has been done.</p></div></div>
<a class="btn" href="about.html">More about us</a></div></div></section>

<section class="alt"><div class="wrap"><div class="rowhead"><div class="head"><h2>Four divisions. One goal: your growth.</h2></div><a class="btn" href="services.html">View all services</a></div>
<div class="grid g4">{"".join(f'<a class="card top" href="{h}"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p><span class="more">Read more</span></a>' for h,i,t,d in SERVICES)}</div></div></section>

<section><div class="wrap split"><div class="stack">{ph("wide","whatwedo.jpg","Consultant explaining a plan on a whiteboard to the team",1200,900)}</div>
<div><h2>What we do for you</h2>
<p>We take over the day-to-day tasks that slow a business down, then report back in plain language.</p>
<ul class="ticks"><li>Find and place skilled people for your open roles</li><li>Keep your cloud systems safe, fast and affordable</li><li>Submit claims and chase payments for healthcare practices</li><li>Keep your books accurate and your filings on time</li></ul>
<a class="btn" href="contact.html">Talk to our team</a></div></div></section>

<section class="dark"><div class="wrap split"><div><h2>Industries we support</h2>
<p>Each client gets support shaped around the way their industry really works.</p>
<ul class="ticks light two"><li>Healthcare and medical practices</li><li>Staffing and recruitment firms</li><li>Accounting and finance providers</li><li>Startups and growing companies</li><li>Retail and service businesses</li><li>Small, medium and large enterprises</li></ul></div>
<div class="stack">{ph("tall","industries.jpg","Colleagues collaborating around a laptop",1000,1100)}</div></div></section>

<section><div class="wrap"><div class="head c"><h2>What you can count on</h2></div>
<div class="stats"><div><b>1 day</b><span>Typical first reply</span></div><div><b>100%</b><span>Confidential handling of your data</span></div><div><b>4</b><span>Services under one roof</span></div><div><b>Flexible</b><span>Short and long-term terms</span></div></div></div></section>
<!-- Testimonials: when you have real client quotes, add a section here. -->
{cta()}''', hero)

# ABOUT
pages["about.html"] = ("About Us","Learn who Atrivio is, our story, our vision and what we believe in.", f'''
<section><div class="wrap split rev"><div><span class="eyebrow">Who we are</span><h2>A business solutions company built around people and precision</h2>
<p>Atrivio Technologies is a business solutions company. We combine skilled people, modern technology and sound working practice so our clients can spend their time on what they do best.</p>
<p>We do not believe in one-size-fits-all support. Every organisation has its own pace, its own tools and its own priorities, so we begin by listening and then shape our work around the way you operate.</p>
<ul class="ticks"><li>Dedicated point of contact for every client</li><li>Plain-language updates, not jargon</li><li>Flexible terms that change as your needs change</li></ul></div>
<div class="stack">{ph("illus","about-who.jpg","Illustration of three colleagues sharing ideas around a lightbulb",1376,916)}</div></div></section>

<section class="alt"><div class="wrap split"><div class="stack">{ph("illus","about-story.jpg","Illustration of a team planning with sticky notes on a whiteboard",1456,1088)}</div>
<div><span class="eyebrow">Our story</span><h2>Why Atrivio exists</h2>
<p>Growing businesses are often asked to do more with less. Important work, such as keeping systems running, records accurate and projects moving, competes for attention with everything else on the to-do list.</p>
<p>Atrivio was created to take that weight off. Our tagline, engineering excellence and empowering growth, is the standard we hold ourselves to: do the work carefully, explain it clearly, and leave clients in a stronger position than when we started.</p>
<p>Today we work as an extension of our clients' teams, not as a distant vendor, and we measure ourselves by how much easier their day-to-day work becomes.</p></div></div></section>

<section class="dark"><div class="wrap"><div class="grid g2">
<div><span class="eyebrow" style="background:rgba(255,255,255,.12);color:#fff">Our mission</span><h2>Make essential business work easier to manage</h2><p style="margin-top:12px">To be the trusted partner that modern enterprises call when they need reliable people, reliable systems and reliable numbers, delivered with care and clear communication.</p></div>
<div><span class="eyebrow" style="background:rgba(255,255,255,.12);color:#fff">Our vision</span><h2>A trusted partner in the way businesses grow</h2><p style="margin-top:12px">To build lasting relationships through people, process and consistent service, growing alongside the organisations and teams we support.</p></div>
</div></div></section>

<section><div class="wrap"><div class="head c"><span class="eyebrow">About Atrivio</span><h2>How we work with every client</h2><p>The same simple process, whatever the size of the project.</p></div>
<div class="steps">
<div><h3>Understand</h3><p>We learn your goals, current workflow and the challenges you want solved.</p></div>
<div><h3>Plan</h3><p>We agree scope, responsibilities and communication in writing.</p></div>
<div><h3>Deliver</h3><p>Our team carries out the work with attention to detail and regular check-ins.</p></div>
<div><h3>Review and improve</h3><p>We review progress together and adjust as your needs change.</p></div></div></div></section>

<section class="alt"><div class="wrap"><div class="head c"><span class="eyebrow">What we believe</span><h2>Principles behind every client relationship</h2></div>
<div class="grid g3">
<div class="card"><div class="ico">{ICON["shield"]}</div><h3>Integrity</h3><p>We are honest, responsible and clear in the way we communicate and work.</p></div>
<div class="card"><div class="ico">{ICON["target"]}</div><h3>Accuracy</h3><p>Details matter. We give records, systems and processes the care they deserve.</p></div>
<div class="card"><div class="ico">{ICON["staffing"]}</div><h3>Partnership</h3><p>We listen first and work alongside you toward shared priorities.</p></div>
<div class="card"><div class="ico">{ICON["check"]}</div><h3>Accountability</h3><p>We take ownership of what we agree to do and keep communication moving.</p></div>
<div class="card"><div class="ico">{ICON["trend"]}</div><h3>Improvement</h3><p>We welcome feedback and look for practical ways to make the work better.</p></div>
<div class="card"><div class="ico">{ICON["lock"]}</div><h3>Confidentiality</h3><p>Your data and your clients' information are protected at every step.</p></div></div></div></section>

<section><div class="wrap"><div class="head c"><span class="eyebrow">Why choose us</span><h2>What sets Atrivio apart</h2><p>Practical expertise, clear accountability and dependable work.</p></div>
<div class="grid g4">
<div class="card"><div class="ico">{ICON["compass"]}</div><h3>Tailored to your workflow</h3><p>We adapt to the tools and routines you already use instead of forcing rigid templates.</p></div>
<div class="card"><div class="ico">{ICON["shield"]}</div><h3>Experienced people</h3><p>You work directly with professionals who know their field and take pride in it.</p></div>
<div class="card"><div class="ico">{ICON["report"]}</div><h3>Plain-language reporting</h3><p>Clear updates, honest timelines and one dedicated contact. No hidden fees.</p></div>
<div class="card"><div class="ico">{ICON["bolt"]}</div><h3>Work that moves faster</h3><p>Quicker turnarounds, fewer errors and clear ownership at every stage.</p></div>
</div></div></section>

<section class="alt"><div class="wrap"><div class="stats"><div><b>1 day</b><span>Typical first reply</span></div><div><b>100%</b><span>Confidential handling of your data</span></div><div><b>Flexible</b><span>Contract models</span></div><div><b>Dedicated</b><span>Account contact</span></div></div></div></section>
{cta()}''',"inner")

# SERVICES
pages["services.html"] = ("Our Services","Staffing, cloud, medical billing and accounting services from Atrivio Technologies.", f'''
<section><div class="wrap">{cards()}</div></section>{cta()}''',"inner")

def svc(file, title, lead, intro, bullets, who, faq_note):
    b = "".join(f"<li>{x}</li>" for x in bullets)
    return (title, lead, f'''
<section><div class="wrap split"><div><h2>{title} that fit your business</h2><p>{intro}</p><ul class="ticks">{b}</ul><a class="btn" href="contact.html">Ask about {title.lower()}</a></div>
<div class="block"><h3>Who it is for</h3><p>{who}</p><h3 style="margin-top:22px">Good to know</h3><p>{faq_note}</p></div></div></section>
<section class="alt"><div class="wrap"><div class="head c"><h2>Our other services</h2></div>
<div class="grid g3">{"".join(f'<a class="card" href="{h}"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p></a>' for h,i,t,d in SERVICES if h!=file)}</div></div></section>{cta()}''',"inner")

pages["staffing.html"] = svc("staffing.html","Staffing Solutions","Skilled professionals when and where you need them.",
 "Hiring takes time you may not have. We find, screen and place qualified people so your projects and daily operations keep moving.",
 ["Temporary, contract and long-term placements","Individual specialists or complete teams","Candidate screening and skills checks","Replacement support if a placement does not work out"],
 "Companies scaling up, covering leave or seasonal demand, and teams that need a specialist for a single project.","You choose the engagement length and can extend or end it with simple notice.")
pages["cloud.html"] = svc("cloud.html","Cloud Solutions","Reliable, secure cloud infrastructure without the guesswork.",
 "We help you move to the cloud, run it safely and keep costs predictable, so your team has the tools it needs anywhere it works.",
 ["Cloud migration planning and execution","Secure storage, backup and recovery","Remote-work and collaboration setup","Monitoring and cost review"],
 "Businesses leaving on-site servers, teams going remote, and companies whose cloud bill keeps climbing.","We start with a short review of what you run today, then recommend only what you need.")
pages["medical-billing.html"] = svc("medical-billing.html","Medical Billing","Cleaner claims and faster payments for healthcare providers.",
 "Billing errors delay payment. Our team handles the full cycle so your clinicians can focus on patients.",
 ["Charge entry and claim submission","Payment posting and reconciliation","Denial follow-up and appeals","Accounts receivable tracking and monthly reports"],
 "Clinics, private practices and specialists who want better collections without growing their front-office team.","Patient information is treated as strictly confidential and access is limited to assigned staff.")
pages["accounting.html"] = svc("accounting.html","Accounting & Bookkeeping","Clear books and confident decisions.",
 "Good records are the base of every sound business decision. We keep yours accurate, current and easy to understand.",
 ["Day-to-day bookkeeping and reconciliations","Accounts payable and receivable","Monthly financial statements","Payroll and filing support"],
 "Small and mid-size businesses, startups and practices that need dependable books without a full-time hire.","You get a regular report in plain language, not just a pile of spreadsheets.")

# PORTFOLIO
# NOTE: these are representative engagement types. When you have real, approved
# client work, replace the entries below (keep the same fields) with real case studies.
PROJECTS = [
 ("staffing","Staffing","Building a project team in weeks, not months",
  "A growing company needs several skilled people at once and cannot pause delivery to run long hiring cycles.",
  "We confirm the roles and skills needed, screen candidates against them, present a focused shortlist and support the start date.",
  "The right people in place sooner, with fewer interview rounds for your own team."),
 ("staffing","Staffing","Covering a skills gap on a contract basis",
  "A team loses a key specialist mid-project, or needs expertise for a fixed period only.",
  "We match a contract professional to the task, agree the term in writing and arrange simple extension or exit terms.",
  "Work keeps moving without the cost of a permanent hire."),
 ("cloud","Cloud","Moving from on-site servers to the cloud",
  "Ageing office servers are costly to maintain, hard to back up and tie your team to one location.",
  "We review what you run today, plan the move in stages, migrate with backups in place and train your team on the new setup.",
  "Safer data, easier remote access and fewer hardware worries."),
 ("cloud","Cloud","Bringing a rising cloud bill under control",
  "Monthly cloud costs keep climbing and nobody is sure which services are really needed.",
  "We audit usage, remove what is idle, right-size what remains and set up monitoring so costs stay visible.",
  "Predictable spending and a clear view of what you pay for."),
 ("medical-billing","Medical Billing","Cleaning up claim submissions for a practice",
  "Claims are rejected for avoidable errors, which delays payment and creates extra work for the front office.",
  "We review the submission process, tighten charge entry and checks before claims go out, and track rejections to find patterns.",
  "Cleaner claims and fewer resubmissions."),
 ("medical-billing","Medical Billing","Following up on delayed and denied payments",
  "Unpaid claims sit in the system because no one has time to chase them.",
  "We work through outstanding accounts, follow up with payers, appeal where appropriate and report on what is still open.",
  "Better visibility of money owed and faster recovery."),
 ("accounting","Accounting","Catching up and organising the books",
  "Records have fallen behind, receipts are scattered and filing deadlines feel risky.",
  "We reconcile accounts, sort transactions into the right categories and set up a simple monthly routine.",
  "Accurate records you can trust and deadlines you can meet."),
 ("accounting","Accounting","Monthly reporting for a growing business",
  "Owners want to understand profit and cash position but receive only raw spreadsheets.",
  "We prepare monthly statements with a short written summary that highlights what changed and why.",
  "Clearer decisions, backed by numbers explained in plain language."),
]
def _pcard(c,tag,title,sit,how,gain):
    return (f'<article class="pcard" data-cat="{c}"><span class="ptag">{tag}</span><h3>{title}</h3><dl>'
            f'<dt>The situation</dt><dd>{sit}</dd><dt>Our approach</dt><dd>{how}</dd><dt>What you gain</dt><dd>{gain}</dd></dl></article>')
_filters=[("all","All work"),("staffing","Staffing"),("cloud","Cloud"),("medical-billing","Medical billing"),("accounting","Accounting")]
_fbar='<div class="filters" role="group" aria-label="Filter work by service">'+"".join(f'<button type="button" class="fbtn" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{v}</button>' for k,v in _filters)+'</div>'
_script='''<script>
(function(){var b=document.querySelectorAll('.fbtn'),c=document.querySelectorAll('.pcard');
b.forEach(function(x){x.addEventListener('click',function(){
b.forEach(function(y){y.setAttribute('aria-pressed',y===x?'true':'false');});
c.forEach(function(p){p.hidden=!(x.dataset.f==='all'||p.dataset.cat===x.dataset.f);});});});})();
</script>'''
_measure=[("Clarity","You always know what has been done, by whom and what comes next."),("Accuracy","Fewer errors, fewer reworks and records that stand up to review."),("Speed","Shorter turnaround from request to result."),("Fit","Support that matches how your business really works.")]
pages["portfolio.html"] = ("Our Portfolio","See the kinds of challenges Atrivio takes on and how we approach them.",
 '<section><div class="wrap"><div class="head c"><span class="eyebrow">Our work</span><h2>Challenges we solve, and how we solve them</h2>'
 '<p>These examples show the types of work we take on across our services. Each one follows the same path: understand the situation, agree a plan, deliver and review.</p></div>'
 + _fbar + '<div class="pgrid">' + "".join(_pcard(*p) for p in PROJECTS) + '</div></div></section>'
 '<section class="alt"><div class="wrap"><div class="head c"><span class="eyebrow">How we measure success</span><h2>What good work looks like</h2></div><div class="grid g4">'
 + "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t,d in _measure) + '</div></div></section>'
 + cta("Tell us about your project and we will suggest a practical way to start.") + _script, "inner")

# FAQ
qa=[("Which services do you offer?","Staffing, cloud solutions, medical billing, and accounting and bookkeeping."),
("Can I use only one service?","Yes. Many clients start with one service and add others later."),
("How quickly will I hear back after contacting you?","We aim to reply within one working day."),
("Do you offer short-term engagements?","Yes. We offer short-term, long-term and project-based options."),
("How do you protect my data?","Access is limited to the people assigned to your work, and everything is handled under confidentiality.")]
pages["faq.html"] = ("FAQ","Answers to common questions about working with Atrivio Technologies.",
 '<section><div class="wrap" style="max-width:780px">'+"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in qa)+f'</div></section>{cta("Still have a question? Send it to us.")}',"inner")

# CONTACT
opts="".join(f"<option>{t}</option>" for _,_,t,_ in SERVICES)+"<option>Something else</option>"
pages["contact.html"] = ("Contact Us","Tell us what you need and we will get back to you.", f'''
<section><div class="wrap split" style="align-items:start"><div class="info"><h2>Let's talk about your business</h2>
<p style="margin-bottom:24px">Fill in the form or reach us directly. We reply within one working day.</p>
<p><b>Phone</b><a href="tel:{CONTACT["tel"]}">{CONTACT["phone"]}</a></p><p><b>Email</b><a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a></p><p><b>Address</b><a href="{MAP_URL}" target="_blank" rel="noopener">{CONTACT["address"]}</a></p><a class="btn wa-btn" href="{WA_URL}" target="_blank" rel="noopener">{WA_ICON}<span>Chat on WhatsApp</span></a></div>
<div class="card"><form id="contact-form">
<div class="row2"><div><label for="name">Full name</label><input id="name" name="name" required></div><div><label for="company">Company</label><input id="company" name="company"></div></div>
<div class="row2"><div><label for="email">Email</label><input id="email" name="email" type="email" required></div><div><label for="phone">Phone</label><input id="phone" name="phone" type="tel"></div></div>
<div><label for="service">I am interested in</label><select id="service" name="service">{opts}</select></div>
<div><label for="message">Message</label><textarea id="message" name="message" rows="5" required></textarea></div>
<button class="btn" type="submit">Send message</button><div class="note" id="sent">Your email app should open with the message ready to send.</div></form></div></div></section>''',"inner")

for f,(t,d,body,*rest) in pages.items():
    hero=None
    if rest and rest[0]=="inner":
        hero=inner(f,t,d)
    elif rest and not isinstance(rest[0],str): hero=rest[0]
    if f=="index.html": hero=rest[0]
    open(f,"w",encoding="utf-8").write(page(f,t,d,body,hero))
print("built",list(pages))
