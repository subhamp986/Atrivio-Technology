"""Generates every HTML page of the Atrivio Technologies site.
Edit CONTACT below, run `python build.py`, and the pages are rebuilt."""
CONTACT = {"phone": "+1 (307) 201-6777", "tel": "+13072016777",
           "email": "info@atriviotechnologies.com",
           "address": "30 N Gould St, Sheridan, Wyoming 82801, US",
           "sheet_url": "https://script.google.com/macros/s/AKfycbzRBATaeDf47_sTv43A9lKj7EocSfG3fR2Jt_43rnEMIGeGLNZL-HZsItjMWTsRcXld/exec"}
SOCIAL = {"instagram": "https://www.instagram.com/atriviotechnologies/",
          "linkedin": "https://www.linkedin.com/company/atrivio-technologies/about/"}
from urllib.parse import quote
MAP_URL = "https://www.google.com/maps/search/?api=1&query=" + quote(CONTACT["address"])

import json, html
TESTIMONIALS = [
 {"service": "Recruitment & Staffing",   "quote": "", "name": "", "role": ""},
 {"service": "Medical & Dental Billing", "quote": "", "name": "", "role": ""},
 {"service": "Software Development",     "quote": "", "name": "", "role": ""},
 {"service": "Accounting & Bookkeeping", "quote": "", "name": "", "role": ""},
]
_live_t = [t for t in TESTIMONIALS if t["quote"].strip() and t["name"].strip()]
def _initials(n):
    p = [x for x in n.split() if x]
    return (p[0][0] + (p[-1][0] if len(p) > 1 else "")).upper()
def testimonials_section():
    cards = "".join(
        f'<figure class="tcard"><span class="tq" aria-hidden="true">&ldquo;</span><blockquote>{html.escape(t["quote"].strip())}</blockquote>'
        f'<figcaption><span class="av">{html.escape(_initials(t["name"]))}</span><span><b>{html.escape(t["name"].strip())}</b><em>{html.escape(t["role"].strip())}</em></span>'
        f'<span class="tsvc">{html.escape(t["service"])}</span></figcaption></figure>' for t in _live_t)
    hid = "" if _live_t else " hidden"
    return ('<section class="alt" id="testimonials"' + hid + '><div class="wrap"><div class="head c"><span class="eyebrow">Testimonials</span>'
            '<h2>What our clients say</h2><p>Feedback from the people we work with.</p></div><div class="tgrid">' + cards + '</div></div></section>')
_reviews_json = ('<script type="application/json" id="reviews-data">' +
    json.dumps([{"s": t["service"], "q": t["quote"].strip(), "n": t["name"].strip(), "r": t["role"].strip()} for t in _live_t]).replace("</", "<\\/") +
    '</script>')

def _svg(p): return '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>'
ICON = {
 "staffing": _svg('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17.5" cy="9" r="2.4"/><path d="M17 14.2c2.4.3 4 2.3 4 4.8"/>'),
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
 "users": _svg('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17.5" cy="9" r="2.4"/><path d="M17 14.2c2.4.3 4 2.3 4 4.8"/>'),
 "handshake": _svg('<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>'),
 "search": _svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>'),
 "calendar": _svg('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>'),
 "phone": _svg('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'),
 "refresh": _svg('<path d="M20 11a8 8 0 0 0-14.5-4M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.5 4M20 20v-4h-4"/>'),
 "clipboard": _svg('<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>'),
 "dollar": _svg('<circle cx="12" cy="12" r="9"/><path d="M14.5 9.5c-.5-1-1.5-1.5-2.7-1.5-1.6 0-2.8.8-2.8 2s1.2 1.7 3 2 3 .8 3 2-1.2 2-2.8 2c-1.3 0-2.4-.6-2.9-1.6M12 6.5v1.5M12 16v1.5"/>'),
 "mail": _svg('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
 "layers": _svg('<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>'),
 "backup": _svg('<path d="M12 4v10M8 10l4 4 4-4"/><path d="M4 19h16"/>'),
 "calc": _svg('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M12 12h2M8 16h2M12 16h2"/>'),
 "briefcase": _svg('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 13h18"/>'),
 "dental": _svg('<path d="M7 4C4.5 4 3 6 3 8.5c0 2 .8 3.4 1.5 5C5.5 16 5.8 21 8 21c1.8 0 1.7-4 4-4s2.2 4 4 4c2.2 0 2.5-5 3.5-7.5.7-1.6 1.5-3 1.5-5C21 6 19.5 4 17 4c-2 0-3 1-5 1S9 4 7 4z"/>'),
 "code": _svg('<path d="M8 8l-5 4 5 4M16 8l5 4-5 4M14 5l-4 14"/>'),
 "tick": '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="var(--amber)"/><path d="M5.5 10.4l3 3 6-6.4" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
_SOC_ICON = {
 "linkedin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3.5"/><path d="M8 11v6"/><circle cx="8" cy="7.8" r=".9" fill="currentColor" stroke="none"/><path d="M12 17v-3.5a2.5 2.5 0 0 1 5 0V17"/></svg>',
 "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3.5"/><circle cx="12" cy="12" r="3.6"/><circle cx="17.2" cy="6.8" r=".8" fill="currentColor" stroke="none"/></svg>',
}
def _social(cls="social"):
    out = ""
    for key, label in (("linkedin", "LinkedIn"), ("instagram", "Instagram")):
        url = SOCIAL.get(key, "").strip()
        if url:
            out += f'<a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer" aria-label="Atrivio Technologies on {label}">{_SOC_ICON[key]}</a>'
    return f'<div class="{cls}">{out}</div>' if out else ""
LOGO = '<a class="logo" href="index.html" aria-label="Atrivio Technologies home"><img src="assets/img/logo-horizontal.svg" alt="Atrivio Technologies" width="214" height="50" decoding="async"></a>'
LOGO_W = '<a class="logo" href="index.html" aria-label="Atrivio Technologies home"><img src="assets/img/logo-horizontal-white.svg" alt="Atrivio Technologies" width="214" height="50" loading="lazy" decoding="async"></a>'
import os
def ph(cls, file, alt, w=None, h=None, eager=False):
    size = f' width="{w}" height="{h}"' if w and h else ''
    load = 'eager' if eager else 'lazy'
    prio = ' fetchpriority="high"' if eager else ''
    # Use smaller copies (e.g. hero-600.jpg) on small screens, if they exist
    stem, ext = os.path.splitext(file)
    small = [s for s in (480, 600, 800) if w and s < w and os.path.exists(f"assets/img/{stem}-{s}{ext}")]
    resp = ''
    if small:
        srcs = [f"assets/img/{stem}-{s}{ext} {s}w" for s in small] + [f"assets/img/{file} {w}w"]
        resp = f' srcset="{", ".join(srcs)}" sizes="(max-width: 900px) 100vw, 50vw"'
    return f'<div class="ph {cls}" data-file="Add photo: {file}"><img src="assets/img/{file}"{resp} alt="{alt}"{size} loading="{load}" decoding="async"{prio} onload="this.classList.add(\'loaded\')" onerror="this.style.display=\'none\'"></div>'

NAV = [("index.html","Home"),("about.html","About"),("services.html","Services"),("portfolio.html","Portfolio"),("blog.html","Blog"),("faq.html","FAQ"),("contact.html","Contact")]
SERVICES = [
 ("recruitment-staffing.html",ICON["staffing"],"Recruitment & Staffing","Recruiters and flexible staffing for permanent, contract and temporary roles."),
 ("medical-dental-billing.html",ICON["billing"],"Medical & Dental Billing","Coverage checked first, clean claims and steady follow-up for medical and dental practices."),
 ("software-development.html",ICON["code"],"Software Development","Custom web, mobile and business software built around the way you work."),
 ("accounting.html",ICON["accounting"],"Accounting & Bookkeeping","Accurate books, on-time filings and clear monthly reports."),
]

def page(fname, title, desc, body, hero=None):
    svcfiles = [h for h,_,_,_ in SERVICES]
    def _l(h,t):
        on = " class=on" if (h==fname or (h=="services.html" and fname in svcfiles)) else ""
        return f'<a href="{h}"{on}>{t}</a>'
    subs = "".join(f'<li><a href="{h}"{" class=on" if h==fname else ""}>{t}</a></li>' for h,_,t,_ in SERVICES)
    nav = (f'<li>{_l("index.html","Home")}</li><li>{_l("about.html","About")}</li>'
           f'<li class="has-sub">{_l("services.html","Services")}<ul class="sub">{subs}</ul></li>'
           f'<li>{_l("portfolio.html","Portfolio")}</li><li>{_l("blog.html","Blog")}</li><li>{_l("faq.html","FAQ")}</li>'
           f'<li><a class="btn" href="contact.html">Get in touch</a></li>'
           f'<li class="nav-social-wrap">{_social("nav-social")}</li>')

    svc = "".join(f'<li><a href="{h}">{t}</a></li>' for h,_,t,_ in SERVICES)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Atrivio Technologies</title><meta name="description" content="{desc}"><meta name="theme-color" content="#0b2545">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700;800&family=Sora:wght@600;700&display=swap" rel="stylesheet">
<link rel="icon" type="image/svg+xml" href="assets/img/favicon.svg"><link rel="stylesheet" href="assets/style.css"><script>document.documentElement.classList.add('js')</script></head><body>
<div class="progress" aria-hidden="true"></div>
<header class="site"><div class="wrap">{LOGO}
<button class="burger" aria-label="Open menu" aria-expanded="false">&#9776;</button>
<nav aria-label="Main"><ul>{nav}</ul></nav></div></header>
{hero or ""}
{body}
<footer><div class="wrap"><div class="cols">
<div>{LOGO_W}<p>Recruitment, medical and dental billing, software development and accounting support for growing businesses.</p></div>
<div><h4>Company</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="portfolio.html">Portfolio</a></li><li><a href="blog.html">Blog</a></li><li><a href="faq.html">FAQ</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h4>Services</h4><ul>{svc}</ul></div>
<div><h4>Reach us</h4><ul><li><a href="tel:{CONTACT["tel"]}">{CONTACT["phone"]}</a></li><li><a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a></li><li><a href="{MAP_URL}" target="_blank" rel="noopener">{CONTACT["address"]}</a></li></ul>{_social("social")}</div>
</div><div class="copy">&copy; 2026 Atrivio Technologies. All rights reserved.</div></div></footer>
<script src="assets/main.js"></script></body></html>'''

def inner(fname, title, lead, parent=None):
    mid = f' / <a href="{parent[0]}">{parent[1]}</a>' if parent else ''
    return f'<div class="page-hero"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a>{mid} / {title}</div><h1>{title}</h1><p>{lead}</p></div></div>'

def cta(text="Tell us what you need and we will reply within one working day."):
    return f'<div class="cta"><div class="wrap"><h2>Ready to talk?</h2><p>{text}</p><a class="btn" href="contact.html">Contact Atrivio</a></div></div>'

def cards():
    return '<div class="grid g4">'+"".join(f'<a class="card" href="{h}"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p><span class="more">Learn more</span></a>' for h,i,t,d in SERVICES)+'</div>'

pages = {}

hero = f'''<div class="hero2"><div class="wrap">
<div class="hcopy"><h1>Reliable people, systems and numbers behind every business</h1>
<p>Atrivio Technologies takes care of recruitment, medical and dental billing, software development and bookkeeping, so you can spend your time on growth.</p>
<ul class="chips"><li>{ICON["tick"]}Recruitment &amp; staffing</li><li>{ICON["tick"]}Medical &amp; dental billing</li><li>{ICON["tick"]}Software development</li><li>{ICON["tick"]}Accounting</li></ul>
<div class="acts"><a class="btn accent" href="contact.html">Get started today</a><a class="btn ghost" href="services.html">Explore services</a></div></div>
<div class="hvis">{ph("hero-img","hero.jpg","Smiling Atrivio team standing together in a bright office corridor",1200,960,True)}</div>
</div></div>'''
pages["index.html"] = ("Home","Atrivio Technologies offers recruitment and staffing, medical and dental billing, software development and accounting solutions for modern enterprises.", f'''
<section><div class="wrap split rev"><div class="collage">{ph("c1","about-1.jpg","Two colleagues discussing work on a laptop",700,800)}{ph("c2","about-2.jpg","Professional reviewing a report at his desk",700,400)}{ph("c3","about-3.jpg","Team meeting around a table in a modern office",700,400)}</div>
<div><h2>A partner that keeps the work moving</h2>
<p>We are a business solutions company for organisations that want dependable support without building every department themselves.</p>
<div class="point"><div class="ico">{ICON["staffing"]}</div><div><h3>Four services, one team</h3><p>Recruitment, billing, software and accounting handled by people who already know your business.</p></div></div>
<div class="point"><div class="ico">{ICON["shield"]}</div><div><h3>Dedicated support and accountable delivery</h3><p>Every engagement has clear ownership, documented workflows, and regular progress check-ins so nothing stalls between teams.</p></div></div>
<a class="btn" href="about.html">More about us</a></div></div></section>

<section class="alt"><div class="wrap"><div class="rowhead"><div class="head"><h2>Four services. One goal: your growth.</h2></div><a class="btn" href="services.html">View all services</a></div>
<div class="grid g4">{"".join(f'<a class="card top" href="{h}"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p><span class="more">Read more</span></a>' for h,i,t,d in SERVICES)}</div></div></section>

<section><div class="wrap split"><div class="stack">{ph("wide","whatwedo.jpg","Consultant explaining a plan on a whiteboard to the team",1200,900)}</div>
<div><h2>What we do for you</h2>
<p>We take over the day-to-day tasks that slow a business down, then report back in plain language.</p>
<ul class="ticks"><li>Find and place skilled people for your open roles</li><li>Submit claims and chase payments for medical and dental practices</li><li>Design and build software that fits the way you work</li><li>Keep your books accurate and your filings on time</li></ul>
<a class="btn" href="contact.html">Talk to our team</a></div></div></section>

<section class="dark"><div class="wrap split"><div><h2>Industries we support</h2>
<p>Each client gets support shaped around the way their industry really works.</p>
<ul class="ticks light two"><li>Medical and dental practices</li><li>Staffing and recruitment firms</li><li>Accounting and finance providers</li><li>Startups and growing companies</li><li>Retail and service businesses</li><li>Small, medium and large enterprises</li></ul></div>
<div class="stack">{ph("tall","industries.jpg","Colleagues collaborating around a laptop",1000,1100)}</div></div></section>

<section><div class="wrap"><div class="head c"><h2>What you can count on</h2></div>
<div class="stats"><div><b>1 day</b><span>Typical first reply</span></div><div><b>100%</b><span>Confidential handling of your data</span></div><div><b>4</b><span>Services under one roof</span></div><div><b>Flexible</b><span>Short and long-term terms</span></div></div></div></section>
{_reviews_json}
{cta()}''', hero)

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

def _chips(title, intro, chips):
    c = "".join(f'<span>{x}</span>' for x in chips)
    return f'<div class="xblock"><h3>{title}</h3><p>{intro}</p><div class="pills">{c}</div></div>'

DETAIL = {}
DETAIL["recruitment-staffing.html"] = dict(
 title="Recruitment & Staffing",
 lead="Recruiters who take the time to understand the role, and flexible staffing for when you need people quickly.",
 h2="Recruitment and staffing that give your team its time back",
 p=["Finding the right person takes more than posting a job. Someone has to define the role, search, screen, arrange interviews and keep every candidate informed. In most growing businesses that work lands on people who already have a full day job.",
    "Atrivio takes that work on. Our recruiters learn what the role really needs, find and screen suitable candidates and hand you a focused shortlist. When you need cover fast, our staffing support provides temporary and contract professionals, so work keeps moving."],
 hl=["Roles defined with you before any search begins","Candidates screened for skills and fit, not just keywords","Permanent, contract and temporary options","One coordinator from the first call to the first day"],
 glance=[("Best for","Growing companies, busy managers and teams covering a gap"),("Engagement","Permanent recruitment, or temporary and contract staffing"),("Reporting","Regular updates on your candidate pipeline"),("Your contact","One dedicated coordinator")],
 what_h="Everything involved in getting the right person in the seat",
 what=[("compass","Role and requirement discovery","We work with you to pin down duties, skills, working hours and the kind of person who will fit your team."),
  ("search","Candidate sourcing","We search through professional networks, job platforms and referrals for people who suit the role."),
  ("check","Screening and skills checks","Each candidate is reviewed against the role before you spend time on them."),
  ("clipboard","Shortlisting","You receive a small group of well-matched candidates with notes on each one."),
  ("calendar","Interview coordination","We schedule interviews, send reminders and gather your feedback."),
  ("handshake","Offer support","We help with offer details and keep both sides informed while terms are agreed."),
  ("briefcase","Temporary and contract staffing","Short-term professionals for leave, busy seasons or one-off projects."),
  ("users","Permanent recruitment","Longer searches for roles you want to fill for the long term."),
  ("refresh","Onboarding and replacement support","We check in around the start date and, if a placement is not working out, talk through next steps.")],
 how=[("Open roles stay open for weeks","Without a clear search plan, hiring drifts and the work piles up on everyone else.","A defined search with steady updates","You know who we have approached, who is in the pipeline and what happens next."),
  ("Interviews take over the calendar","Managers lose hours to unsuitable candidates and scheduling back-and-forth.","We screen first and schedule for you","You meet only the people worth meeting, at times that suit you."),
  ("A sudden resignation leaves a gap","Work stops while a permanent replacement is found.","Contract cover while you search","A temporary professional keeps things moving until the right permanent fit arrives."),
  ("The role itself is unclear","It is hard to hire well when the duties and requirements are vague.","A written role profile","We turn your needs into a clear profile that candidates and your team can both understand.")],
 extras=[("Roles we can help you fill","Examples of the kinds of roles businesses ask about. Do not see yours? Ask us.",
   ["Administrative and office support","Customer support","Finance and accounting","Bookkeeping and payroll","Medical and dental billing","Front desk and patient coordination","Software developers","QA and testing","Operations and project coordination","Human resources support","Data entry and records"])],
 steps=[("Brief","We agree the role, skills, timeline and budget with you."),("Search","We source candidates through the channels that suit the role."),("Screen","Candidates are reviewed for skills, experience and fit."),("Shortlist","You interview a focused group, with scheduling handled."),("Place and follow up","We support the offer and check in after the start date.")],
 pref_h="How we prefer to work",
 prefs=[("clipboard","A proper brief first","We would rather spend an hour understanding the role than send you a pile of unsuitable profiles."),
  ("target","Fewer, better candidates","A short, well-matched shortlist respects your time more than a long list."),
  ("calendar","Honest timelines","If a role is hard to fill, we say so early and explain why."),
  ("report","Written terms","Scope, fees and conditions are agreed in writing before work begins."),
  ("staffing","Respect for candidates","People are kept informed and treated courteously, which reflects on your business too."),
  ("refresh","Staying in touch","We check in after the start date, not just up to it.")],
 receive=["A written role profile","A shortlist with notes on each candidate","Interview scheduling handled for you","Regular pipeline updates","A check-in after the start date"],
 faq=[("What is the difference between recruitment and staffing?","Recruitment is finding people for roles you want to fill long term. Staffing supplies temporary or contract professionals for a set period. Many clients use both."),
  ("How long does it take to fill a role?","It depends on the role and the market. After we have your brief, we give you an honest estimate rather than a promise we cannot keep."),
  ("Can you supply temporary or contract staff?","Yes. We support temporary, contract and permanent placements, and you can choose the arrangement that fits the work."),
  ("What if the person we hire is not the right fit?","Tell us early. We discuss what went wrong and agree the next step, including replacement options. The terms are set out in writing before we start."),
  ("Can you fill several roles at once?","Yes. We can run searches in parallel and keep one coordinator across all of them."),
  ("What do you need from us to begin?","A short conversation about the role, the team and your timeline. We take it from there.")],
 cta="Tell us about the role and we will suggest a practical way to fill it.")

DETAIL["medical-dental-billing.html"] = dict(
 title="Medical & Dental Billing",
 lead="One billing partner for medical and dental practices: coverage checked first, clean claims and steady follow-up.",
 h2="Billing support that lets your team focus on patients",
 p=["Whether you run a medical clinic or a dental office, revenue depends on the same chain: confirm coverage, record the visit correctly, send a clean claim, post the payment and follow up on whatever is left. The details differ by practice type, which is why we run medical and dental billing as separate workflows under one team.",
    "Atrivio supports the whole chain, or any part of it. We work in the system you already use, keep claims moving and report in plain language, so you always know where your revenue stands."],
 hl=["Coverage and benefits checked before the visit wherever possible","Claims reviewed for errors before they go out","Steady follow-up on unpaid and denied claims","Clear reports on what is billed, paid and outstanding"],
 glance=[("Best for","Medical clinics, dental offices and multi-location practices"),("Engagement","Full revenue cycle, or selected tasks only"),("Reporting","Monthly billing and A/R summary, more often if you wish"),("Your contact","Dedicated billing coordinator")],
 what_h="Choose your practice type to see how we help",
 tabs=[
  ("Medical billing",
   [("clipboard","Registration and eligibility","Patient details and insurance coverage checked up front to prevent avoidable rejections."),
    ("search","Charge entry and coding review","Services recorded accurately and checked against the documentation you provide."),
    ("check","Claim scrubbing and submission","Claims reviewed for common errors, then submitted promptly to the right payer."),
    ("dollar","Payment posting and reconciliation","Payments and adjustments posted accurately and matched to deposits."),
    ("refresh","Denial management and appeals","Each denial is reviewed, corrected and resubmitted or appealed where appropriate."),
    ("calendar","Accounts receivable follow-up","Unpaid claims worked by age, so older balances do not get forgotten."),
    ("mail","Patient statements and balance queries","Clear statements and courteous follow-up on patient balances."),
    ("shield","Credentialing and enrolment support","Help with payer enrolment paperwork and keeping provider records current."),
    ("report","Practice analytics","Billing, collections and denial reports that show what is working and what is not.")],
   [("Practice types we can support","Billing rules differ between specialties. Tell us yours and we will explain how we would approach it.",
     ["Family medicine","Internal medicine","Pediatrics","Urgent care","Mental health","Physical therapy","Chiropractic","Podiatry","Dermatology","Cardiology","Orthopedics","OB/GYN","Ophthalmology","Laboratory billing","Home health"]),
    ("Billing and EHR systems practices commonly use","Examples only. Tell us which system you use and we will confirm how we would work in it.",
     ["eClinicalWorks","Tebra (Kareo)","AdvancedMD","athenahealth","NextGen","DrChrono"])]),
  ("Dental billing",
   [("search","Eligibility and benefits verification","We confirm coverage, limits and patient portions before the appointment, so surprises are caught early."),
    ("clipboard","Claim preparation and submission","Claims are coded with care and sent with the attachments the payer is likely to want."),
    ("calendar","Prior authorisation support","We prepare and track pre-authorisation requests so treatment is not delayed."),
    ("dollar","Payment posting","Payments from ERAs, EOBs and EFTs are posted accurately and matched to deposits."),
    ("refresh","Denial management and appeals","Denied and underpaid claims are reviewed, corrected and appealed where it makes sense."),
    ("phone","Insurance A/R follow-up","We chase unpaid claims so your team does not spend hours on hold with payers."),
    ("mail","Patient statements and balances","Clear statements and polite follow-up on what patients owe after insurance."),
    ("users","Patient calls and appointment confirmation","Friendly reminder calls that help fill the schedule and reduce no-shows."),
    ("report","Fee schedule and payer upkeep","We keep payer fee schedules current so billing and expectations stay accurate.")],
   [("Procedure categories we support","Dental procedures are grouped under the American Dental Association’s code set. We prepare claims across these categories:",
     ["Diagnostic","Preventive","Restorative","Endodontics","Periodontics","Prosthodontics, removable","Maxillofacial prosthetics","Implant services","Prosthodontics, fixed","Oral and maxillofacial surgery","Orthodontics","Adjunctive general services"]),
    ("Practice management software","Tell us what your office uses. These are examples of systems dental practices commonly run.",
     ["Dentrix","Eaglesoft","Open Dental","Curve Dental","Denticon","CareStack","Tab32"])])],
 how=[("Claims are rejected for small errors","Typing mistakes and missing details send claims back and slow payment.","Review before submission","Errors are caught early, and rejection reasons are tracked to find patterns."),
  ("Claims denied for inactive or limited coverage","Plans have frequency limits, waiting periods and annual maximums that are easy to miss.","Verification before the visit","We check benefits ahead of time and flag limits, so you and the patient know what to expect."),
  ("Denials sit unworked","With a busy front office, denied claims are easy to push aside until the deadline passes.","Every denial gets a decision","Each one is corrected, resubmitted or appealed, with the outcome recorded."),
  ("The front desk is buried in insurance calls","Hours go on hold with payers instead of with patients.","We take insurance follow-up off your team","Your staff keep their attention on the people in front of them."),
  ("Treatment waits for approval","Missing paperwork delays pre-authorisation and pushes appointments back.","Requests prepared and tracked","We gather what is needed, submit it and follow up until there is an answer."),
  ("You cannot see the numbers","Raw spreadsheets do not tell you what to fix.","Plain-language reporting","Short monthly summaries explain billed, paid, denied and outstanding amounts.")],
 steps=[("Onboard","We learn your workflow, payers and systems, and agree how we will work together."),("Verify","Eligibility and patient details are checked ahead of visits."),("Code and submit","Charges are reviewed and clean claims are sent to payers."),("Post and reconcile","Payments are posted and matched to your deposits."),("Follow up","Unpaid and denied claims are worked until resolved."),("Report","You receive a clear summary and we agree what to improve.")],
 pref_h="How we prefer to work",
 prefs=[("layers","Inside your system","We prefer to work in the billing software you already use, so there is no disruption to your records."),
  ("search","Verify before treatment","Finding out about a coverage limit before the visit is far better than after a denial."),
  ("clipboard","Written workflows","We document how your claims are handled, so the process stays consistent."),
  ("calendar","Frequent early check-ins","In the first weeks we speak often, then settle into a regular schedule."),
  ("report","Plain numbers","Reports focus on a few measures that help you make decisions."),
  ("lock","Need-to-know access","Patient information is handled in confidence and only by the people working on your account.")],
 receive=["A monthly billing summary","An accounts receivable aging report","Denial reasons and trends","Payment posting reconciliation","A clear list of anything we need from you"],
 faq=[("Do you handle both medical and dental billing?","Yes. We run them as separate workflows because the rules differ, but you have one team and one point of contact."),
  ("How is dental billing different from medical billing?","Dental plans have their own benefit structures, such as frequency limits and annual maximums, they use a different code set, and many procedures need pre-authorisation or supporting images and notes."),
  ("Which billing systems can you work in?","Tell us what you use, whether a medical billing system or a dental practice management system. We will confirm whether we can work in it before you commit."),
  ("How do you protect patient information?","Access is limited to the people working on your account and information is handled in confidence. We are happy to discuss the specific safeguards and agreements you require, including a business associate agreement."),
  ("Can you help with credentialing and prior authorisations?","Yes. We can support payer enrolment paperwork and prepare and track pre-authorisation requests."),
  ("How is pricing worked out?","It depends on your size and the scope of work. We agree the fees in writing before we start, so there are no surprises."),
  ("What do you need from us to start?","Secure access to your billing or practice management system, your payer list and fee schedules, and a current accounts receivable report. We guide you through the rest."),
  ("How quickly can we get started?","After an initial conversation and access to your system, onboarding can usually begin quickly. We give you a clear plan once we understand your setup.")],
 cta="Tell us about your practice and we will outline how we would support your billing.")

DETAIL["software-development.html"] = dict(
 title="Software Development",
 lead="Custom software, web and mobile applications built around the way your business actually works.",
 h2="Software that fits your business, not the other way round",
 p=["Off-the-shelf tools rarely match the way a business really operates. Teams end up working around them with spreadsheets, copy-and-paste and manual checks that cost time and invite mistakes.",
    "Atrivio designs and builds software to fit your process: web applications, mobile apps, internal tools and integrations. We start small, show working progress often and stay with you after launch."],
 hl=["A clear scope and written plan before we build","Working software shown to you early and often","Everything tested before it reaches your users","Support and improvements after launch"],
 glance=[("Best for","Businesses replacing spreadsheets and manual work, and startups building a first product"),("Engagement","Fixed-scope projects or an ongoing development team"),("Reporting","Regular demos and progress updates"),("Your contact","One project lead")],
 what_h="From the first idea to software your team relies on",
 what=[("code","Custom software development","Applications designed around your own workflow, not a generic template."),
  ("layers","Web applications","Fast, responsive web apps and portals for your customers or your staff."),
  ("phone","Mobile apps","iOS and Android apps, or a single app that works on both."),
  ("refresh","API development and integration","We connect your systems so data flows without re-typing."),
  ("clipboard","Internal tools and automation","Dashboards, workflows and tools that remove repetitive manual work."),
  ("trend","Legacy system modernisation","Ageing software upgraded step by step, without stopping the business."),
  ("compass","UI and UX design","Interfaces people can use without training, tested with real users."),
  ("check","Testing and quality assurance","Manual and automated testing before every release."),
  ("shield","Maintenance and support","Fixes, updates and improvements after launch, so the software keeps earning its place.")],
 how=[("Work runs on spreadsheets and copy-and-paste","Manual steps are slow, and every re-typed number is a chance for a mistake.","Software built around your process","We map how the work really happens, then build something that fits it."),
  ("Your systems do not talk to each other","Staff move the same data between tools by hand.","Integrations that move data automatically","Systems share information, and anything unusual is flagged for a person to review."),
  ("Old software is slow and risky to change","Nobody wants to touch it, so problems pile up.","Step-by-step modernisation","We improve it in small, safe steps, so the business keeps running throughout."),
  ("Projects drift in cost and time","Large builds delivered all at once often miss the mark.","Small releases and regular demos","You see working software early and can steer the project before money is wasted.")],
 extras=[("What we build","A few examples of the kinds of software our clients ask about.",
   ["Customer portals","Booking and scheduling tools","Billing and invoicing tools","Dashboards and reporting","Admin and back-office systems","Mobile apps","Websites and web apps","Data import and export tools"]),
  ("Technologies we work with","We choose tools to suit the project and your team. Examples of what we commonly work with:",
   ["Python","JavaScript","TypeScript","React","Next.js","Node.js","Java",".NET","PostgreSQL","MySQL","MongoDB","REST APIs","Docker","Git and CI/CD"])],
 steps=[("Discover","We learn your goals, users and current process, and agree what success looks like."),("Design","We sketch the screens and flows, and test them with you before building."),("Build","We develop in short cycles and show you working software regularly."),("Test","We test thoroughly, fix what we find and confirm it works as agreed."),("Launch","We release carefully, train your team and watch closely at the start."),("Support","We fix, maintain and improve the software as your needs change.")],
 pref_h="How we prefer to work",
 prefs=[("target","A small first release","Starting with the most valuable part gets real feedback early and keeps risk low."),
  ("clipboard","Plain-language specs","Requirements are written so everyone, technical or not, can understand them."),
  ("calendar","Regular demos","You see progress every few weeks, not only at the end."),
  ("check","Tests before launch","We prefer to find problems before your users do."),
  ("report","Clear documentation","Code and decisions are documented so you are never dependent on one person."),
  ("handshake","Your input throughout","Nobody knows your business better than you, so we keep you involved.")],
 receive=["A written scope and plan","Regular working demos","Tested, documented code","Release notes for each update","A handover guide for your team"],
 faq=[("How much will a project cost?","It depends on the scope. After a short discovery conversation we give you an estimate or a fixed price for a defined first stage, so you know what to expect."),
  ("How long does a project take?","Small tools can take a few weeks and larger systems a few months. We give you a timeline once we understand the scope, and we build in stages so you see results sooner."),
  ("Who owns the code?","This is agreed in writing before work begins. Most clients expect to own what they pay for, and we are happy to discuss it at the start."),
  ("Can you work with our existing software?","Yes. We can build on, connect to or gradually replace existing systems, depending on what makes sense for you."),
  ("Do you support the software after launch?","Yes. We offer maintenance and ongoing improvements, so the software keeps up with your business."),
  ("Can you build tools for medical or dental practices?","Yes, for example scheduling tools or dashboards. When a project involves patient information, we discuss security and compliance requirements before we start.")],
 cta="Tell us what you want to build or fix and we will suggest a practical first step.")

DETAIL["accounting.html"] = dict(
 title="Accounting & Bookkeeping",
 lead="Accurate books, on-time filings and monthly reports you can actually understand.",
 h2="Bookkeeping that keeps pace with your business",
 p=["Good decisions need good numbers. When receipts pile up, accounts go unreconciled and reports arrive late, owners end up guessing about profit, cash and tax.",
    "We keep your records current and organised, reconcile your accounts every month and explain the results in plain language, whether you want a regular monthly service or help with specific tasks."],
 hl=["Monthly reconciliations so books match the bank","Bills and invoices tracked on time","Financial statements with a short written summary","Support for payroll and filing deadlines"],
 glance=[("Best for","Small and mid-size businesses, startups and professional practices"),("Engagement","Monthly service, catch-up projects or specific tasks"),("Reporting","Monthly statements with commentary"),("Your contact","One dedicated coordinator")],
 what_h="Everything that keeps your records in order",
 what=[("calc","Day-to-day bookkeeping","Transactions recorded and categorised accurately, week by week."),
  ("check","Bank and card reconciliation","Every account reconciled each month, so your books match reality."),
  ("mail","Accounts payable","Bills entered, scheduled and paid on time, with a clear record of what is owed."),
  ("dollar","Accounts receivable and invoicing","Invoices sent promptly and overdue amounts followed up politely."),
  ("staffing","Payroll support","Help with payroll processing tasks and records, within the scope we agree."),
  ("report","Monthly financial statements","Profit and loss and balance sheet, with a short summary of what changed."),
  ("refresh","Catch-up and clean-up projects","We bring neglected books up to date and put a routine in place."),
  ("clipboard","Year-end preparation","Records organised so your tax professional can work quickly."),
  ("trend","Management reporting","Simple cash-flow and trend views to help with planning.")],
 how=[("The books are months behind","The longer records wait, the harder they are to reconstruct.","A catch-up project, then a monthly routine","We get you current and then keep you there."),
  ("Reports are hard to read","Raw statements do not tell you what they mean for your business.","Statements with a plain-language summary","You see what changed, why it matters and what to watch."),
  ("Bills and invoices slip through","Late payments cost money and late invoices delay cash.","Payable and receivable schedules","Everything has a due date and an owner."),
  ("Tax time is stressful","Gathering a year of records in a hurry leads to mistakes.","Records organised throughout the year","Your tax professional receives clean, complete information.")],
 extras=[("Accounting tools we can work in","Examples of systems businesses commonly use. We can work in yours.",
   ["QuickBooks Online","QuickBooks Desktop","Xero","Zoho Books","FreshBooks","Wave","Excel and Google Sheets","Gusto","ADP","Bill.com"])],
 steps=[("Review","We look at your current books, tools and what you need."),("Set up","We agree the chart of accounts, document sharing and schedule."),("Maintain","We record, categorise and reconcile on a regular rhythm."),("Report","You receive monthly statements with a short summary."),("Plan ahead","We flag deadlines and help you prepare for year end.")],
 pref_h="How we prefer to work",
 prefs=[("calendar","Monthly closes","Closing the books every month keeps small problems small."),
  ("layers","Your tools","We work in the accounting software you already use whenever we can."),
  ("mail","Questions early","If something looks odd, we ask straight away instead of guessing."),
  ("clipboard","Organised documents","A shared folder for receipts and statements saves time for everyone."),
  ("report","Plain language","We explain the numbers without jargon."),
  ("lock","Confidentiality","Your financial information is handled in confidence and shared only with the people who need it.")],
 receive=["A monthly profit and loss statement","A balance sheet","A reconciliation summary","Aged receivables and payables","Short commentary on what changed"],
 faq=[("Do you prepare and file tax returns?","Our focus is keeping your records accurate and organised so your tax professional can work quickly. If you need help beyond that, tell us and we will discuss what is possible."),
  ("Can you fix books that are months behind?","Yes. We run a catch-up project to bring records up to date, then move to a monthly routine."),
  ("Which accounting software can you use?","Tell us what you use. We can usually work in the common systems, and we will confirm before you commit."),
  ("How often will I receive reports?","Monthly as standard. If you want a view more often, we can agree that."),
  ("Do you handle payroll?","We can support payroll processing and records. We confirm the exact scope with you before we begin.")],
 cta="Tell us where your books stand today and we will suggest a clear plan.")

def _li(items): return "".join(f"<li>{x}</li>" for x in items)

def detail_page(file):
    d = DETAIL[file]; t = d["title"]
    sub = ('<div class="subnav" aria-label="On this page"><div class="wrap">'
           '<a href="#overview">Overview</a><a href="#what">What we do</a><a href="#how">How we help</a>'
           '<a href="#process">Process</a><a href="#approach">Our approach</a><a href="#faq">FAQ</a></div></div>')
    glance = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in d["glance"])
    def _cards(items): return "".join(f'<div class="card"><div class="ico">{ICON[i]}</div><h3>{a}</h3><p>{b}</p></div>' for i, a, b in items)
    if "tabs" in d:
        btns = '<div class="tabs" role="tablist" aria-label="Choose a practice type">' + "".join(
            f'<button type="button" role="tab" class="tabbtn" data-tab="{i}" aria-selected="{"true" if i == 0 else "false"}">{name}</button>'
            for i, (name, _, _) in enumerate(d["tabs"])) + '</div>'
        panels = "".join(
            f'<div class="tabpanel" role="tabpanel" data-panel="{i}"><h3 class="panelh">{name}</h3><div class="grid g3">{_cards(items)}</div>'
            f'<div class="xwrap">{"".join(_chips(*x) for x in extras)}</div></div>'
            for i, (name, items, extras) in enumerate(d["tabs"]))
        what_sec = (f'<section class="alt" id="what"><div class="wrap"><div class="head c"><span class="eyebrow">What we do</span><h2>{d["what_h"]}</h2></div>{btns}{panels}</div></section>')
        extras_sec = ""
    else:
        what_sec = (f'<section class="alt" id="what"><div class="wrap"><div class="head c"><span class="eyebrow">What we do</span><h2>{d["what_h"]}</h2></div><div class="grid g3">{_cards(d["what"])}</div></div></section>')
        extras_sec = '<section class="alt"><div class="wrap">' + "".join(_chips(*x) for x in d["extras"]) + '</div></section>'
    rows = "".join(f'<div class="psrow"><div class="bad"><h3>{a}</h3><p>{b}</p></div><div class="arr" aria-hidden="true">&#10140;</div><div class="good"><h3>{c}</h3><p>{e}</p></div></div>' for a, b, c, e in d["how"])
    n = len(d["steps"])
    flow = "".join(f'<li><span class="num">{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(d["steps"]))
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in d["faq"])
    others = "".join(f'<a class="card" href="{h}"><div class="ico">{i}</div><h3>{tt}</h3><p>{dd}</p><span class="more">Learn more</span></a>' for h, i, tt, dd in SERVICES if h != file)
    body = (sub +
     f'<section id="overview"><div class="wrap split"><div><span class="eyebrow">Overview</span><h2>{d["h2"]}</h2><p>{d["p"][0]}</p><p>{d["p"][1]}</p>'
     f'<ul class="ticks">{_li(d["hl"])}</ul><a class="btn" href="contact.html?service={quote(t)}">Talk to us about {t.lower()}</a></div>'
     f'<aside class="glance"><h3>At a glance</h3><dl>{glance}</dl></aside></div></section>'
     + what_sec +
     f'<section id="how"><div class="wrap"><div class="head c"><span class="eyebrow">How we help</span><h2>Common problems, and what we do about them</h2></div>'
     f'<div class="pshead" aria-hidden="true"><span>The challenge</span><span></span><span>How we help</span></div><div class="ps">{rows}</div></div></section>'
     + extras_sec +
     f'<section id="process"{"" if extras_sec else " class=alt"}><div class="wrap"><div class="head c"><span class="eyebrow">Our process</span><h2>How a typical engagement runs</h2></div><ol class="flow" style="--n:{n}">{flow}</ol></div></section>'
     f'<section id="approach"{" class=alt" if extras_sec else ""}><div class="wrap"><div class="head c"><span class="eyebrow">Our approach</span><h2>{d["pref_h"]}</h2></div><div class="grid g3">{_cards(d["prefs"])}</div>'
     f'<div class="receive"><div><h3>What you receive</h3><p>The things you can expect to see from us as the work goes on.</p></div><ul class="ticks two">{_li(d["receive"])}</ul></div></div></section>'
     f'<section id="faq"{"" if extras_sec else " class=alt"}><div class="wrap" style="max-width:820px"><div class="head c"><span class="eyebrow">FAQ</span><h2>Questions about {t.lower()}</h2></div>{faq}</div></section>'
     f'<section{" class=alt" if extras_sec else ""}><div class="wrap"><div class="head c"><h2>Our other services</h2></div><div class="grid g3">{others}</div></div></section>'
     + cta(d["cta"]))
    return (t, d["lead"], body, "svc")

for _f in DETAIL:
    pages[_f] = detail_page(_f)

_svc_cards = '<div class="grid g4">' + "".join(
    f'<a class="card top" href="{h}"><div class="ico">{i}</div><h3>{t}</h3><p>{d}</p><ul class="mini">{_li(DETAIL[h]["hl"][:3])}</ul><span class="more">View full details</span></a>'
    for h, i, t, d in SERVICES) + '</div>'
pages["services.html"] = ("Our Services","Recruitment and staffing, medical and dental billing, software development and accounting services from Atrivio Technologies.",
 '<section><div class="wrap"><div class="head c"><span class="eyebrow">What we offer</span><h2>Four services, each handled by people who know the work</h2>'
 '<p>Use one service or combine several. Open any card for the full picture: what we do, how we help, how we work and the questions clients ask most.</p></div>'
 + _svc_cards + '</div></section>'
 '<section class="alt"><div class="wrap"><div class="head c"><span class="eyebrow">How we work</span><h2>The same simple path for every service</h2></div><ol class="flow" style="--n:4">'
 '<li><span class="num">1</span><h3>Understand</h3><p>We learn your goals, tools and challenges.</p></li>'
 '<li><span class="num">2</span><h3>Plan</h3><p>We agree scope, responsibilities and timing in writing.</p></li>'
 '<li><span class="num">3</span><h3>Deliver</h3><p>Our team does the work and keeps you updated.</p></li>'
 '<li><span class="num">4</span><h3>Review</h3><p>We look at results together and improve.</p></li></ol></div></section>'
 + cta("Not sure which service you need? Tell us what is slowing you down."), "inner")

BLOG_POSTS = [
 ("billing","Medical & Dental Billing","5 min read",
  "Why Pre-Visit Eligibility Verification Cuts Denials Before Claims Leave the Clinic",
  "Avoidable payer rejections usually start at check-in. Checking coverage limits, waiting periods, and documentation rules before the appointment protects revenue and front-desk time.",
  "Confirming active benefits and ADA/CPT prerequisites up front reduces rework, shortens A/R aging days, and gives patients transparent expectations.",
  "medical-dental-billing.html","Explore Medical & Dental Billing"),
 ("staffing","Recruitment & Staffing","4 min read",
  "Structuring Hiring Pipelines for Fast-Growing Teams Without Sacrificing Fit",
  "Relying on keyword matching alone creates high early turnover. A clear scorecard, structured screening, and one coordinator keep candidates moving without draining managers.",
  "Pairing a written role brief with targeted shortlists and contract-to-hire options helps teams cover urgent gaps while protecting long-term quality.",
  "recruitment-staffing.html","Explore Recruitment & Staffing"),
 ("software","Software Development","6 min read",
  "Replacing Fragile Spreadsheets with Modular Web Tools in Stages",
  "Multi-tab spreadsheets break down once several teams edit pricing, statuses, or invoices at once. Incremental releases deliver real workflow relief without a risky big-bang cutover.",
  "Start with a focused core workflow, automate high-error handoffs via APIs, and document interfaces so staff adopt the system quickly.",
  "software-development.html","Explore Software Development"),
 ("accounting","Accounting & Bookkeeping","5 min read",
  "Building a Monthly Close Checklist That Keeps Cash Flow Audit-Ready",
  "Waiting until quarter-end or tax season to reconcile accounts hides margin drift and overdue receivables. A disciplined monthly close turns raw transactions into decisions.",
  "Consistent bank and card reconciliations, clear A/R/A/P aging reviews, and plain-language commentary give leadership reliable numbers every month.",
  "accounting.html","Explore Accounting & Bookkeeping"),
]
_bfilters = [("all","All articles"),("billing","Medical Billing"),("staffing","Recruitment & Staffing"),("software","Software Development"),("accounting","Accounting & Bookkeeping")]
_bbar = '<div class="filters" role="group" aria-label="Filter articles by topic">' + "".join(
    f'<button type="button" class="fbtn bbtn" data-bf="{k}" aria-pressed="{"true" if k=="all" else "false"}">{v}</button>' for k, v in _bfilters) + '</div>'
_bcards = "".join(
    f'<article class="card top bcard" data-bcat="{cat}"><div class="bmeta"><span class="ptag">{tag}</span><span class="bread">{read}</span></div>'
    f'<h3>{title}</h3><p>{summary}</p><p class="btake"><b>Key takeaway:</b> {takeaway}</p>'
    f'<a class="more" href="{href}">{cta_lbl}</a></article>'
    for cat, tag, read, title, summary, takeaway, href, cta_lbl in BLOG_POSTS)
_bscript = '''<script>
(function(){var btns=document.querySelectorAll('.bbtn'),cards=document.querySelectorAll('.bcard');
btns.forEach(function(btn){btn.addEventListener('click',function(){
btns.forEach(function(x){x.setAttribute('aria-pressed',x===btn?'true':'false');});
cards.forEach(function(c){c.hidden=!(btn.dataset.bf==='all'||c.dataset.bcat===btn.dataset.bf);});});});})();
</script>'''
pages["blog.html"] = ("Blog","Practical guides on medical billing, recruitment & staffing, software development, and accounting & bookkeeping.",
 '<section><div class="wrap"><div class="head c"><span class="eyebrow">Insights & Guides</span><h2>Practical perspectives for modern operations</h2>'
 '<p>Concise playbooks across healthcare revenue cycles, talent acquisition, custom engineering, and financial reporting.</p></div>'
 + _bbar + '<div class="grid g2 bgrid">' + _bcards + '</div></div></section>'
 + cta("Want tailored guidance for your team? Share your goals and we will respond within one business day.") + _bscript, "inner")

PROJECTS = [
 ("staffing","Recruitment & Staffing","Building a project team in weeks, not months","A growing company needs several skilled people at once and cannot pause delivery to run long hiring cycles.","We confirm the roles and skills needed, screen candidates against them, present a focused shortlist and support the start date.","The right people in place sooner, with fewer interview rounds for your own team."),
 ("staffing","Recruitment & Staffing","Covering a skills gap on a contract basis","A team loses a key specialist mid-project, or needs expertise for a fixed period only.","We match a contract professional to the task, agree the term in writing and arrange simple extension or exit terms.","Work keeps moving without the cost of a permanent hire."),
 ("billing","Medical Billing","Cleaning up claim submissions for a practice","Claims are rejected for avoidable errors, which delays payment and creates extra work for the front office.","We review the submission process, tighten charge entry and checks before claims go out, and track rejections to find patterns.","Cleaner claims and fewer resubmissions."),
 ("billing","Medical Billing","Following up on delayed and denied payments","Unpaid claims sit in the system because no one has time to chase them.","We work through outstanding accounts, follow up with payers, appeal where appropriate and report on what is still open.","Better visibility of money owed and faster recovery."),
 ("billing","Dental Billing","Reducing insurance denials for a dental office","Claims come back denied because coverage limits and missing attachments were not caught before treatment.","We verify benefits ahead of appointments, prepare claims with the documents payers expect and follow up on every denial.","Fewer avoidable denials and a clearer picture of what insurance will pay."),
 ("billing","Dental Billing","Taking insurance follow-up off a busy front desk","Staff spend hours on hold with payers instead of looking after patients.","We take over claim status calls, pre-authorisation tracking and payment posting, and report back on what is outstanding.","A calmer front desk and more consistent collections."),
 ("software","Software Development","Replacing spreadsheets with a simple business app","A team tracks jobs, customers and invoices across several spreadsheets, so data is duplicated and mistakes creep in.","We map the process, design a simple web app around it, build it in small releases and train the team to use it.","One source of truth, less re-typing and fewer errors."),
 ("software","Software Development","Connecting two systems that do not talk to each other","Staff copy data by hand between a booking system and an accounting tool every week.","We build an integration that moves the data automatically and flags anything that needs a person to decide.","Hours saved each week and fewer transcription errors."),
 ("accounting","Accounting","Catching up and organising the books","Records have fallen behind, receipts are scattered and filing deadlines feel risky.","We reconcile accounts, sort transactions into the right categories and set up a simple monthly routine.","Accurate records you can trust and deadlines you can meet."),
 ("accounting","Accounting","Monthly reporting for a growing business","Owners want to understand profit and cash position but receive only raw spreadsheets.","We prepare monthly statements with a short written summary that highlights what changed and why.","Clearer decisions, backed by numbers explained in plain language."),
]
def _pcard(c,tag,title,sit,how,gain):
    return (f'<article class="pcard" data-cat="{c}"><span class="ptag">{tag}</span><h3>{title}</h3><dl>'
            f'<dt>The situation</dt><dd>{sit}</dd><dt>Our approach</dt><dd>{how}</dd><dt>What you gain</dt><dd>{gain}</dd></dl></article>')
_filters=[("all","All work"),("staffing","Recruitment & staffing"),("billing","Medical & dental billing"),("software","Software development"),("accounting","Accounting")]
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
 + testimonials_section() +
 '<section><div class="wrap"><div class="head c"><span class="eyebrow">How we measure success</span><h2>What good work looks like</h2></div><div class="grid g4">'
 + "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t,d in _measure) + '</div></div></section>'
 + cta("Tell us about your project and we will suggest a practical way to start.") + _script, "inner")

qa=[("Which services do you offer?","Recruitment and staffing, medical and dental billing, software development, and accounting and bookkeeping."),
("Do you build custom software?","Yes. We design and build web applications, mobile apps, internal tools and integrations, and we support them after launch."),
("Can I use only one service?","Yes. Many clients start with one service and add others later."),
("How quickly will I hear back after contacting you?","We aim to reply within one working day."),
("Do you offer short-term engagements?","Yes. We offer short-term, long-term and project-based options."),
("How do you protect my data?","Access is limited to the people assigned to your work, and everything is handled under confidentiality.")]
pages["faq.html"] = ("FAQ","Answers to common questions about working with Atrivio Technologies.",
 '<section><div class="wrap" style="max-width:780px">'+"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in qa)+f'</div></section>{cta("Still have a question? Send it to us.")}',"inner")

_e = html.escape
opts = "".join(f'<option value="{_e(t)}">{_e(t)}</option>' for _,_,t,_ in SERVICES) + '<option value="Job Seeker">Job Seeker</option><option value="Others">Others</option>'
pages["contact.html"] = ("Contact Us","Tell us what you need and we will get back to you within one working day.", f'''
<section><div class="wrap split" style="align-items:start"><div class="info"><h2>Let's talk about your business</h2>
<p style="margin-bottom:24px">Send us your details and tell us which service you are interested in. We reply within one working day.</p>
<p><b>Phone</b><a href="tel:{CONTACT["tel"]}">{CONTACT["phone"]}</a></p><p><b>Email</b><a href="mailto:{CONTACT["email"]}">{CONTACT["email"]}</a></p><p><b>Address</b><a href="{MAP_URL}" target="_blank" rel="noopener">{CONTACT["address"]}</a></p>
<h3 style="margin:30px 0 12px;font-size:1.1rem">What happens next</h3>
<ol class="next"><li><span>1</span><div><b>We review your request</b><em>A team member reads your details and the service you chose.</em></div></li>
<li><span>2</span><div><b>We get in touch</b><em>Within one working day, by phone or email.</em></div></li>
<li><span>3</span><div><b>We agree a plan</b><em>A short conversation, then a clear written proposal.</em></div></li></ol></div>
<div class="card formcard"><form id="contact-form" novalidate data-endpoint="{_e(CONTACT["sheet_url"])}" autocomplete="on">
<div><label for="name">Full name <i>*</i></label><input id="name" name="name" autocomplete="name" required minlength="2" maxlength="80" placeholder="Your full name"><small class="ferr" id="e-name" role="alert"></small></div>
<div class="row2"><div><label for="phone">Phone number <i>*</i></label><input id="phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+1 555 000 0000"><small class="ferr" id="e-phone" role="alert"></small></div>
<div><label for="email">Email address <i>*</i></label><input id="email" name="email" type="email" autocomplete="email" required maxlength="120" placeholder="you@company.com"><small class="ferr" id="e-email" role="alert"></small></div></div>
<div><label for="service">Which service do you need help with? <i>*</i></label><select id="service" name="service" required><option value="" disabled selected>Select a service</option>{opts}</select><small class="ferr" id="e-service" role="alert"></small></div>
<div><label for="message">Anything you would like to add? <span class="opt">(optional)</span></label><textarea id="message" name="message" rows="4" maxlength="1500" placeholder="Tell us a little about your business or what you need"></textarea></div>
<div class="hp" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div>
<input type="hidden" name="source" value="">
<button class="btn" type="submit">Send my request</button>
<p class="consent">By sending this form you agree that Atrivio Technologies may contact you about your enquiry. We do not share your details.</p>
<div class="note" id="sent" role="status" aria-live="polite"></div></form>
<div class="success" id="success" hidden><svg viewBox="0 0 52 52" width="72" height="72" aria-hidden="true"><circle cx="26" cy="26" r="24" fill="none" stroke="var(--teal)" stroke-width="3"/><path d="M15 27l8 8 14-16" fill="none" stroke="var(--teal)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>
<h3>Thank you, we have your request</h3><p>A member of our team will contact you within one working day.</p><button type="button" class="btn" id="again">Send another request</button></div></div></div></section>''',"inner")

# ---------- Job Seeker resume upload (contact page) ----------
RESUME_CSS = r'''<style>
.resume-wrap{overflow:hidden;max-height:0;opacity:0;transform:translateY(-6px);transition:max-height .32s cubic-bezier(.22,.61,.36,1),opacity .26s ease,transform .32s cubic-bezier(.22,.61,.36,1),margin-top .32s cubic-bezier(.22,.61,.36,1);margin-top:0}
.resume-wrap.open{max-height:220px;opacity:1;transform:translateY(0);margin-top:4px}
.resume-drop{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 14px;border:1.5px dashed #b6c8dc;border-radius:10px;background:#f8fbff;cursor:pointer;transition:border-color .22s ease,background-color .22s ease,box-shadow .22s ease}
.resume-drop:hover,.resume-drop.dragover{border-color:var(--teal);background:var(--mint);box-shadow:0 0 0 3px rgba(29,95,168,.12)}
.resume-drop input[type="file"]{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}
.resume-meta{display:flex;flex-direction:column;gap:2px;min-width:0}
.resume-title{font-weight:700;font-size:.93rem;color:var(--navy)}
.resume-sub{font-size:.82rem;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.resume-btn{flex:none;padding:8px 14px;border-radius:7px;border:1.5px solid var(--teal);background:#fff;color:var(--teal-d);font-weight:700;font-size:.85rem;transition:background-color .2s ease,color .2s ease,transform .2s ease}
.resume-drop:hover .resume-btn{background:var(--teal);color:#fff}
.resume-clear{background:none;border:0;color:var(--mute);font:700 .82rem/1 inherit;cursor:pointer;padding:4px 6px;border-radius:6px;transition:color .2s ease,background-color .2s ease}
.resume-clear:hover{color:#b3261e;background:#fff8f7}
.resume-foot{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:6px}
</style>'''
RESUME_HTML = r'''<div class="resume-wrap" id="resume-wrap" aria-hidden="true">
  <label for="resume">Upload Resume <span class="opt">(PDF or Word: .pdf, .doc, .docx, max 5 MB)</span></label>
  <div class="resume-drop" id="resume-drop">
    <div class="resume-meta">
      <span class="resume-title" id="resume-label">Choose a resume file</span>
      <span class="resume-sub" id="resume-hint">Supported formats: PDF, DOC, DOCX</span>
    </div>
    <span class="resume-btn">Browse</span>
    <input id="resume" type="file" accept=".pdf,.doc,.docx,application/pdf,application/msword,application/vnd.openxmlformats-officedocument.wordprocessingml.document" disabled>
  </div>
  <input type="hidden" name="resumeBase64" id="resume-b64">
  <input type="hidden" name="resumeName" id="resume-name">
  <input type="hidden" name="resumeMimeType" id="resume-mime">
  <div class="resume-foot">
    <small class="ferr" id="e-resume" role="alert"></small>
    <button type="button" class="resume-clear" id="resume-clear" hidden>Remove file</button>
  </div>
</div>
'''
RESUME_JS = r'''<script>
(function(){
  var sel=document.getElementById('service');
  var wrap=document.getElementById('resume-wrap');
  var drop=document.getElementById('resume-drop');
  var input=document.getElementById('resume');
  var label=document.getElementById('resume-label');
  var hint=document.getElementById('resume-hint');
  var clearBtn=document.getElementById('resume-clear');
  var err=document.getElementById('e-resume');
  var form=document.getElementById('contact-form');
  var b64=document.getElementById('resume-b64');
  var rName=document.getElementById('resume-name');
  var rMime=document.getElementById('resume-mime');
  var allowed=['.pdf','.doc','.docx'];
  var MAX_MB=5;
  var reading=false,token=0;

  function clearResume(){
    token++;reading=false;
    input.value='';
    b64.value='';rName.value='';rMime.value='';
    label.textContent='Choose a resume file';
    hint.textContent='Supported formats: PDF, DOC, DOCX';
    clearBtn.hidden=true;
    err.textContent='';
    input.removeAttribute('aria-invalid');
  }

  function syncJobSeeker(){
    var isJobSeeker=sel && sel.value==='Job Seeker';
    wrap.classList.toggle('open',isJobSeeker);
    wrap.setAttribute('aria-hidden',isJobSeeker?'false':'true');
    input.disabled=!isJobSeeker;
    if(!isJobSeeker)clearResume();
  }

  function validateFile(file){
    if(!file)return true;
    var name=file.name.toLowerCase();
    var ok=allowed.some(function(ext){return name.endsWith(ext);});
    if(!ok){
      err.textContent='Please upload a PDF or Word document (.pdf, .doc, .docx).';
      input.setAttribute('aria-invalid','true');
      return false;
    }
    if(file.size>MAX_MB*1024*1024){
      err.textContent='Please choose a file smaller than '+MAX_MB+' MB.';
      input.setAttribute('aria-invalid','true');
      return false;
    }
    err.textContent='';
    input.removeAttribute('aria-invalid');
    return true;
  }

  /* reads the chosen file and stores it in hidden fields, so it is sent with the form */
  function readFile(file){
    var my=++token;reading=true;
    b64.value='';rName.value='';rMime.value='';
    var r=new FileReader();
    r.onload=function(){
      if(my!==token)return;
      var s=String(r.result||''),i=s.indexOf(',');
      b64.value=i>-1?s.slice(i+1):s;
      rName.value=file.name;
      rMime.value=file.type||'';
      reading=false;
      hint.textContent=(file.size/1024).toFixed(0)+' KB · Ready';
    };
    r.onerror=function(){
      if(my!==token)return;
      reading=false;
      clearResume();
      err.textContent='We could not read that file. Please try again.';
    };
    r.readAsDataURL(file);
  }

  function setFile(file){
    if(!file){clearResume();return;}
    if(!validateFile(file)){
      token++;reading=false;
      input.value='';b64.value='';rName.value='';rMime.value='';
      label.textContent='Choose a resume file';
      hint.textContent='Supported formats: PDF, DOC, DOCX';
      clearBtn.hidden=true;
      return;
    }
    label.textContent=file.name;
    hint.textContent='Reading file...';
    clearBtn.hidden=false;
    readFile(file);
  }

  if(sel){
    sel.addEventListener('change',syncJobSeeker);
    syncJobSeeker();
  }

  if(drop && input){
    drop.addEventListener('click',function(){
      if(!input.disabled)input.click();
    });
    input.addEventListener('change',function(){
      setFile(input.files && input.files[0]);
    });
    ['dragenter','dragover'].forEach(function(ev){
      drop.addEventListener(ev,function(e){
        if(input.disabled)return;
        e.preventDefault();
        drop.classList.add('dragover');
      });
    });
    ['dragleave','drop'].forEach(function(ev){
      drop.addEventListener(ev,function(e){
        e.preventDefault();
        drop.classList.remove('dragover');
      });
    });
    drop.addEventListener('drop',function(e){
      if(input.disabled)return;
      var files=e.dataTransfer && e.dataTransfer.files;
      if(files && files.length){
        input.files=files;
        setFile(files[0]);
      }
    });
  }

  if(clearBtn){
    clearBtn.addEventListener('click',clearResume);
  }

  if(form){
    /* "Send another request" resets the form: close the resume box again */
    form.addEventListener('reset',function(){setTimeout(syncJobSeeker,0);});
    form.addEventListener('submit',function(e){
      if(sel && sel.value==='Job Seeker' && input.files && input.files[0]){
        var f=input.files[0];
        if(!validateFile(f)){
          e.preventDefault();
          e.stopImmediatePropagation();
          input.focus();
          return;
        }
        if(reading || !b64.value){
          e.preventDefault();
          e.stopImmediatePropagation();
          err.textContent='Your resume is still loading. Please try again in a moment.';
        }
      }
    },true);
  }
})();
</script>
'''

for f,(t,d,body,*rest) in pages.items():
    hero=None
    if rest and rest[0]=="inner":
        hero=inner(f,t,d)
    elif rest and rest[0]=="svc":
        hero=inner(f,t,d,parent=("services.html","Services"))
    elif rest and not isinstance(rest[0],str): hero=rest[0]
    if f=="index.html": hero=rest[0]
    out=page(f,t,d,body,hero)
    if f=="contact.html":
        out=out.replace("</head>",RESUME_CSS+"</head>",1)
        out=out.replace('<div><label for="message">',RESUME_HTML+'<div><label for="message">',1)
        out=out.replace('<script src="assets/main.js">',RESUME_JS+'<script src="assets/main.js">',1)
    open(f,"w",encoding="utf-8").write(out)
print("built",list(pages))