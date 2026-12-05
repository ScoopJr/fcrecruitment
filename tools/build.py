"""Static site generator for fcrecruitment.com.au.
Run from the repo root:  python tools/build.py
Writes plain HTML pages (same URLs as the old WordPress site) plus sitemap.xml.
"""
import json, os, datetime, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://fcrecruitment.com.au"
NAME = "F1rst Contact Recruitment"
PHONE, PHONE_INTL = "0430 306 679", "+61430306679"
EMAIL = "ryan@fcrecruitment.com.au"
LINKEDIN = ""  # add Ryan's / the company's LinkedIn URL here, e.g. "https://www.linkedin.com/in/..."
FORM_ENDPOINT = ""  # optional JSON endpoint for the enquiry form; empty = opens an email to Ryan
TAGLINE = "F1rst in connecting the right talent to the right opportunity"
TODAY = datetime.date.today().isoformat()

# ---------------------------------------------------------------- icons
def ic(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
I = {
 "code": ic('<path d="M8 6l-6 6 6 6M16 6l6 6-6 6M14 4l-4 16"/>'),
 "phone_m": ic('<rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/>'),
 "chart": ic('<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>'),
 "cloud": ic('<path d="M7 18a5 5 0 1 1 .9-9.9A6 6 0 0 1 19 10a4 4 0 0 1-1 8H7z"/>'),
 "arch": ic('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="8.5" y="14" width="7" height="7" rx="1.5"/><path d="M6.5 10v2h11v-2M12 12v2"/>'),
 "db": ic('<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>'),
 "change": ic('<path d="M4 12a8 8 0 0 1 14-5.3L20 9M20 4v5h-5M20 12a8 8 0 0 1-14 5.3L4 15M4 20v-5h5"/>'),
 "infra": ic('<rect x="3" y="4" width="18" height="7" rx="2"/><rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 7.5h.01M7 16.5h.01"/>'),
 "ba": ic('<path d="M9 5H7a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2"/><rect x="9" y="3" width="6" height="4" rx="1"/><path d="M9 12h6M9 16h4"/>'),
 "lead": ic('<circle cx="12" cy="7" r="4"/><path d="M4 21v-1a6 6 0 0 1 6-6h4a6 6 0 0 1 6 6v1"/><path d="M12 14l-1.5 3L12 21l1.5-4z"/>'),
 "pm": ic('<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4M7 13h4M7 17h7"/>'),
 "test": ic('<path d="M9 3h6M10 3v6L5 19a1.5 1.5 0 0 0 1.3 2h11.4A1.5 1.5 0 0 0 19 19l-5-10V3"/><path d="M7.5 15h9"/>'),
 "arrow": ic('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 "tel": ic('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>'),
 "mail": ic('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>'),
 "pin": ic('<path d="M12 22s-8-6.5-8-12a8 8 0 0 1 16 0c0 5.5-8 12-8 12z"/><circle cx="12" cy="10" r="3"/>'),
 "in": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5A2.5 2.5 0 1 1 5 8.5a2.5 2.5 0 0 1-.02-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.4c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21H9z"/></svg>',
 "shield": ic('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>'),
 "users": ic('<circle cx="9" cy="8" r="4"/><path d="M2 21v-1a6 6 0 0 1 6-6h2a6 6 0 0 1 6 6v1M16 4a4 4 0 0 1 0 8M22 21v-1a6 6 0 0 0-4-5.7"/>'),
 "target": ic('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>'),
 "ear": ic('<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>'),
 "clock": ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
 "brief": ic('<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v2M2 13h20"/>'),
}

# ---------------------------------------------------------------- content
EXPERTISE = [
 ("software-engineers","Software Engineers","code","Engineers who design, build and ship the products your business runs on — across back end, front end and the pipelines that deploy them.",["Java","/.NET & C#","C++","DevOps","Front End"]),
 ("mobile-engineers","iPhone & Android Engineers","phone_m","Native and cross-platform mobile developers who build polished, reliable apps for iOS and Android.",["iOS / Swift","Android / Kotlin","Mobile leads"]),
 ("data-bi","Data Warehouse & BI Consultants","chart","Specialists who model, integrate and visualise your data so decision makers can trust the numbers in front of them.",["Data engineers","BI developers","Data warehouse consultants"]),
 ("cloud-engineers","Cloud Engineers","cloud","Engineers who design, migrate and run secure, cost-effective cloud platforms.",["AWS","Azure","GCP","Platform engineering"]),
 ("solutions-architects","Solutions Architects & Designers","arch","Technical and pre-sales architects who turn business problems into sound, scalable designs — and can explain them to the people signing off.",["Technical architects","Pre-sales architects","Solution designers"]),
 ("database-administrators","Database Administrators","db","DBAs who keep critical databases fast, secure, backed up and available.",["SQL Server","Oracle","PostgreSQL / MySQL"]),
 ("change-management","Change Management","change","Change professionals who bring people along when technology and ways of working shift.",["Change managers","Change analysts","Training leads"]),
 ("infrastructure-support","Infrastructure & Help Desk Support","infra","The people who keep networks, systems and end users running day to day.",["Infrastructure engineers","System administrators","Service desk"]),
 ("business-analysts","Business Analysts","ba","Analysts who bridge the business and delivery teams, capturing requirements that actually get built.",["Business analysts","Process analysts","Product owners"]),
 ("engineering-leaders","Engineering Managers & Tech Directors","lead","Technology leaders who build high-performing teams and set technical direction.",["Engineering managers","Heads of engineering","Technology directors"]),
 ("project-program-managers","Project & Program Managers","pm","Delivery leaders who keep complex technology projects and programs on scope, on time and on budget.",["Project managers","Program managers","Delivery leads"]),
 ("test-engineers","Test Engineers & Test Analysts","test","Quality specialists — manual and automation — who make sure software works before your customers find out it doesn't.",["Test analysts","Automation engineers","Test leads"]),
]
EXPERTISE = [(s,t,i,d,[x.lstrip('/') for x in tags]) for s,t,i,d,tags in EXPERTISE]

TESTIMONIALS = [
 ("Ryan's candidates were always stronger than other recruiter's. This is due to his expertise in the technologies he recruits for, and a careful and diligent screening processes.","Kelvin Chang","Managing Director, OZ Discus Pty Ltd"),
 ("I have worked with Ryan for many years and he has never failed to deliver high-quality candidates that match the brief… I can definitely recommend using his services.","James Malloch","Head of IT at SALMAT"),
 ("Ryan is one of those very rare recruitment consultants who understands both the candidate and the company's point of view… and will only send candidates that are a good match to the required role.","Brendan Ghumman","Software Development Manager, Infomedia"),
 ("Ryan is seasoned, enthusiastic and has a penchant for spotting opportunities. I am especially thankful for his empathy and the fact that he was among the very few recruiters who promptly responded.","Sandeep Pandey","Senior Consultant at Deloitte"),
 ("Due to his specialism in .NET developers, he easily understands what your strengths are technically as well as your weaknesses. I felt very comfortable working with him.","Bishoy Hanna","Solutions Architect"),
 ("I have worked with Ryan over the past year or so and highly regard his professionalism, friendliness and honesty. He takes the time to understand what I am after in order to provide me with the best possible resources for my teams.","Daniel Christos","Founder & Director, Cypha Interactive"),
]

FUNDAMENTALS = [
 ("ear","Hiring managers feel heard, and decision criteria are clear","We invest in understanding the brief, the business requirements and your company culture before we start searching."),
 ("users","The process is inclusive and broad","We generate candidates who respond to the full range of desired criteria — including a genuine focus on diversity."),
 ("target","Interviews are thorough","We interview in depth once we're confident we've considered several candidates who are clearly viable and suitable."),
]

FAQ_HOME = [
 ("What does F1rst Contact Recruitment specialise in?","We're a specialist IT recruitment agency. We recruit contract and permanent technology professionals — from software, cloud and data engineers through to architects, testers, project managers and technology leaders — for clients across all industries."),
 ("Do you recruit for contract or permanent roles?","Both. We place contractors for project work and short-term needs, and permanent staff for long-term hires. If you're not sure which suits your situation, we'll talk it through with you."),
 ("Where are you based and which locations do you cover?","We're located in Sydney and work with clients and candidates right across Australia."),
 ("Who will I deal with?","You'll deal directly with Ryan Graham, our Director and Principal Consultant, who has worked in recruitment since 2006 and founded F1rst Contact in 2013."),
 ("How do I get started?","Call Ryan on 0430 306 679, email ryan@fcrecruitment.com.au, or send an enquiry through our contact page — whether you're hiring or looking for your next role."),
]

# ---------------------------------------------------------------- layout
NAV = [
 ("About","/about/meet-the-team/",[("Meet the Team","/about/meet-the-team/"),("Testimonials","/about/testimonials/")]),
 ("Employers","/employers/",[]),
 ("Candidates","/candidates/",[]),
 ("Areas of Expertise","/area-of-expertise/",[]),
 ("Our Fundamentals","/our-recruitment-fundamentals/",[]),
 ("Diversity & Inclusion","/diversity-and-inclusions/",[]),
 ("Current Jobs","/current-jobs/",[]),
]

def rel(path, target):
    """Relative link from page `path` (e.g. /about/testimonials/) to `target`."""
    depth = path.strip("/").count("/") + (1 if path.strip("/") else 0)
    pre = "../" * depth
    t = target.lstrip("/")
    return (pre + t) if (pre + t) else "./"

def esc(s): return html.escape(s, quote=True)

def wordmark(): return 'F<span class="one">1</span>rst Contact'

def header(path):
    items = []
    for label, href, sub in NAV:
        cur = ' aria-current="page"' if (path == href or any(path == h for _, h in sub)) else ""
        if sub:
            subs = "".join(f'<li><a href="{rel(path,h)}"{" aria-current=page" if path==h else ""}>{l}</a></li>' for l, h in sub)
            items.append(f'<li class="has-sub"><a href="{rel(path,href)}"{cur}>{label}</a><ul class="sub">{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{rel(path,href)}"{cur}>{label}</a></li>')
    items.append(f'<li class="cta"><a href="{rel(path,"/contact-us/")}">Contact Us</a></li>')
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap nav">
<a class="brand" href="{rel(path,'/')}" aria-label="{NAME} home"><img src="{rel(path,'/assets/mark.svg')}" alt="" width="44" height="44"><span>{wordmark()}<small>Recruitment</small></span></a>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
<nav aria-label="Main"><ul class="menu">{"".join(items)}</ul></nav>
</div></header>'''

def footer(path):
    r = lambda h: rel(path, h)
    xp = "".join(f'<li><a href="{r("/area-of-expertise/")}#{s}">{t}</a></li>' for s, t, *_ in EXPERTISE[:6])
    li = f'<li><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li>' if LINKEDIN else ""
    return f'''<footer class="site-footer"><div class="wrap">
<div class="fgrid">
<div><a class="brand" href="{r('/')}"><img src="{r('/assets/mark.svg')}" alt="" width="44" height="44"><span>{wordmark()}<small>Recruitment</small></span></a>
<p class="tagline">{TAGLINE}.</p></div>
<div><h4>Company</h4><ul><li><a href="{r('/about/meet-the-team/')}">Meet the Team</a></li><li><a href="{r('/about/testimonials/')}">Testimonials</a></li><li><a href="{r('/our-recruitment-fundamentals/')}">Our Fundamentals</a></li><li><a href="{r('/diversity-and-inclusions/')}">Diversity &amp; Inclusion</a></li><li><a href="{r('/current-jobs/')}">Current Jobs</a></li></ul></div>
<div><h4>Expertise</h4><ul>{xp}<li><a href="{r('/area-of-expertise/')}">View all 12 &rarr;</a></li></ul></div>
<div><h4>Get in touch</h4><ul><li><a href="tel:{PHONE_INTL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Sydney &middot; working Australia-wide</li>{li}<li><a href="{r('/employers/')}">Hire IT talent</a></li><li><a href="{r('/candidates/')}">Find your next role</a></li></ul></div>
</div>
<div class="fbottom"><span>&copy; {datetime.date.today().year} {NAME}. All rights reserved.</span><span>Specialist IT recruitment &middot; Sydney, Australia</span></div>
</div></footer>
<div class="callbar"><a href="tel:{PHONE_INTL}">{I['tel']}Call Ryan</a><a href="{r('/contact-us/')}">{I['mail']}Enquire</a></div>'''

def org_schema():
    o = {
      "@context":"https://schema.org","@type":"EmploymentAgency","@id":SITE+"/#org",
      "name":NAME,"alternateName":"First Contact Recruitment","url":SITE+"/",
      "logo":SITE+"/assets/icon-512.png","image":SITE+"/assets/og-image.png",
      "description":"Specialist IT recruitment agency in Sydney placing contract and permanent technology professionals across Australia.",
      "telephone":PHONE_INTL,"email":EMAIL,"foundingDate":"2013",
      "address":{"@type":"PostalAddress","addressLocality":"Sydney","addressRegion":"NSW","addressCountry":"AU"},
      "areaServed":{"@type":"Country","name":"Australia"},
      "founder":{"@type":"Person","@id":SITE+"/#ryan","name":"Ryan Graham","jobTitle":"Director | Principal Consultant"},
      "knowsAbout":["IT recruitment","Technology recruitment","Contract recruitment","Permanent recruitment"]+[t for _,t,*_ in EXPERTISE],
      "slogan":TAGLINE,
    }
    if LINKEDIN: o["sameAs"]=[LINKEDIN]
    return o

def crumbs_schema(trail):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":n,"item":SITE+h} for i,(n,h) in enumerate(trail)]}

def crumbs_html(path, trail):
    parts = [f'<a href="{rel(path,h)}">{esc(n)}</a>' for n, h in trail[:-1]] + [esc(trail[-1][0])]
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "<span>/</span>".join(parts) + "</nav>"

PAGES = []
def page(path, title, desc, body, trail=None, schemas=(), priority="0.7"):
    PAGES.append((path, priority))
    r = lambda h: rel(path, h)
    sch = [org_schema()] + list(schemas)
    if trail: sch.append(crumbs_schema(trail))
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in sch)
    url = SITE + path
    doc = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#043066">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="en_AU">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r('/assets/favicon.svg')}" type="image/svg+xml">
<link rel="icon" href="{r('/assets/icon-32.png')}" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{r('/assets/apple-touch-icon.png')}">
<link rel="manifest" href="{r('/site.webmanifest')}">
<link rel="preload" href="{r('/assets/fonts/merriweather-latin-700-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r('/assets/fonts/inter-latin-400-normal.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r('/assets/site.css')}">
{ld}
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{footer(path)}
<script src="{r('/assets/site.js')}" defer></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404/" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)

def page_hero(path, trail, eyebrow, h1, lead):
    return f'''<section class="page-hero" style="padding:0"><div class="wrap">{crumbs_html(path, trail)}
<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p></div></section>'''

def cta_band(path, h="Let's make your next hire your best one.", p="Whether you're building a team or taking the next step in your career, the first conversation is with Ryan."):
    r = lambda x: rel(path, x)
    return f'''<section><div class="wrap"><div class="cta-band"><div><h2>{h}</h2><p>{p}</p></div>
<div class="btns"><a class="btn btn-light" href="{r('/contact-us/')}">Start a conversation {I['arrow']}</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}">{PHONE}</a></div></div></div></section>'''

def tgrid(items):
    return '<div class="tgrid">' + "".join(
        f'<figure class="tcard"><blockquote>{esc(q)}</blockquote><figcaption>{esc(n)}<small>{esc(t)}</small></figcaption></figure>'
        for q, n, t in items) + "</div>"

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items) + "</div>"

def faq_schema(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}

def xp_cards(path, items, link=True):
    out = []
    for s, t, i, d, tags in items:
        tg = "".join(f"<span>{esc(x)}</span>" for x in tags)
        inner = f'<div class="icon">{I[i]}</div><h3>{esc(t)}</h3><p>{esc(d)}</p><div class="tags">{tg}</div>'
        out.append(f'<a class="card card-link" href="{rel(path,"/area-of-expertise/")}#{s}">{inner}</a>' if link else f'<div class="card">{inner}</div>')
    return "".join(out)

# ---------------------------------------------------------------- pages
def home():
    p = "/"
    r = lambda h: rel(p, h)
    marquee = "".join(f"<span>{esc(t)}</span>" for _, t, *_ in EXPERTISE) * 2
    body = f'''
<section class="hero" style="padding:0"><div class="wrap">
<div>
<span class="eyebrow">Specialist IT Recruitment &middot; Sydney</span>
<h1>Connecting the right <em>talent</em> to the right <em>opportunity.</em></h1>
<p class="lead">F1rst Contact Recruitment places contract and permanent IT professionals with businesses across every industry in Australia — with the care of a specialist who knows the technology.</p>
<div class="hero-ctas"><a class="btn btn-primary" href="{r('/employers/')}">I'm hiring {I['arrow']}</a><a class="btn btn-ghost" href="{r('/candidates/')}">I'm looking for a role</a></div>
<div class="hero-meta"><span>{I['brief']}Contract &amp; permanent</span><span>{I['pin']}Sydney, Australia-wide</span><span>{I['clock']}Since 2013</span></div>
</div>
<div class="hero-art" aria-hidden="true">
<div class="hero-bubble leaf"><div class="q">&ldquo;</div><p>I genuinely enjoy helping clients and candidates achieve their organisational and career goals.</p><cite>Ryan Graham<small>Director &amp; Principal Consultant</small></cite></div>
<img class="hero-mark" src="{r('/assets/mark.svg')}" alt="">
<div class="chip c1"><i></i>Java &amp; .NET</div><div class="chip c2"><i></i>Cloud Engineers</div><div class="chip c3"><i></i>Data &amp; BI</div><div class="chip c4"><i></i>Test Analysts</div>
</div>
</div></section>

<div class="stats"><div class="wrap"><div class="grid g4">
<div class="stat"><b>2006</b><span>Recruiting IT talent since</span></div>
<div class="stat"><b>2013</b><span>F1rst Contact founded</span></div>
<div class="stat"><b>12</b><span>IT specialisms</span></div>
<div class="stat"><b>1:1</b><span>Direct with the principal</span></div>
</div></div></div>

<section><div class="wrap split">
<div><span class="eyebrow">About us</span><h2>Specialists in IT recruitment.</h2>
<p class="lead">We believe people are the most important part of any business. So we work hard to understand the needs and objectives of both clients and candidates — in order to connect the right talent to the right opportunity.</p>
<p>With well over a decade in the Australian market, we offer a comprehensive view of the industry to clients and candidates alike, and create a tailored solution to meet your needs.</p>
<a class="btn btn-outline" href="{r('/about/meet-the-team/')}">Meet Ryan {I['arrow']}</a></div>
<div class="grid g2">
<div class="card"><div class="icon">{I['brief']}</div><h3>Contract</h3><p>Skilled contractors for projects, peaks and specialist needs — briefed properly and ready to contribute.</p></div>
<div class="card"><div class="icon">{I['users']}</div><h3>Permanent</h3><p>Long-term hires matched on skills, culture and where they want their career to go.</p></div>
<div class="card"><div class="icon">{I['shield']}</div><h3>Every industry</h3><p>Technology roles for organisations of all kinds, from start-ups to large enterprises.</p></div>
<div class="card"><div class="icon">{I['target']}</div><h3>Tailored</h3><p>No one-size-fits-all process. Every search is built around your brief.</p></div>
</div>
</div></section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee}</div></div>

<section class="section-sky"><div class="wrap">
<div class="section-head"><span class="eyebrow">Areas of expertise</span><h2>The technology talent we recruit.</h2><p class="lead">Twelve specialist areas, from the engineers writing the code to the leaders setting the direction.</p></div>
<div class="grid g3">{xp_cards(p, EXPERTISE[:6])}</div>
<p style="margin-top:34px"><a class="btn btn-primary" href="{r('/area-of-expertise/')}">See all 12 areas {I['arrow']}</a></p>
</div></section>

<section><div class="wrap">
<div class="section-head center"><span class="eyebrow">Our recruitment fundamentals</span><h2>How we make sure it goes smoothly.</h2></div>
<div class="steps">{"".join(f'<div class="step"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for _, t, d in FUNDAMENTALS)}</div>
</div></section>

<section class="section-sky"><div class="wrap">
<div class="section-head center"><span class="eyebrow">Testimonials</span><h2>What clients and candidates say.</h2></div>
{tgrid(TESTIMONIALS)}
</div></section>

<section><div class="wrap duo">
<div class="panel dark"><span class="eyebrow" style="color:var(--sky)">For employers</span><h3>Build the team your roadmap needs.</h3><p>Share the brief and we'll do the hard work: understanding the role, searching broadly and only putting forward candidates who genuinely fit.</p><a class="btn btn-light" href="{r('/employers/')}">Hire IT talent {I['arrow']}</a></div>
<div class="panel light"><span class="eyebrow" style="color:var(--navy)">For candidates</span><h3>Find a role that fits you.</h3><p>Talk to a recruiter who understands your tech stack, respects your time and only sends you to roles that make sense.</p><a class="btn btn-primary" href="{r('/candidates/')}">Find your next role {I['arrow']}</a></div>
</div></section>

<section class="section-sky"><div class="wrap">
<div class="section-head center"><span class="eyebrow">FAQ</span><h2>Common questions.</h2></div>
{faq_html(FAQ_HOME)}
</div></section>
{cta_band(p)}'''
    page(p, "IT Recruitment Agency Sydney | F1rst Contact Recruitment",
         "Specialist IT recruitment agency in Sydney placing contract and permanent technology professionals across Australia — software, cloud, data, testing, BA, PM and IT leadership.",
         body, schemas=[faq_schema(FAQ_HOME), {"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":SITE+"/"}], priority="1.0")

def team():
    p = "/about/meet-the-team/"
    trail = [("Home","/"),("About","/about/meet-the-team/"),("Meet the Team","/about/meet-the-team/")]
    trail = [("Home","/"),("Meet the Team",p)]
    r = lambda h: rel(p, h)
    body = page_hero(p, trail, "About us", "Meet the <em>team.</em>", "Specialist IT recruitment, led by a principal who has been connecting technology talent with Australian businesses since 2006.") + f'''
<section><div class="wrap founder">
<div class="founder-art"><div class="leaf"><div class="mono">RG</div><p>Ryan Graham<br><small style="font-family:var(--sans);color:var(--sky);font-size:.85rem;letter-spacing:.08em;text-transform:uppercase">Founder &middot; Since 2013</small></p></div>
<div class="badge"><b>Since 2006</b>in recruitment</div></div>
<div><span class="eyebrow">Director | Principal Consultant</span><h2>Ryan Graham</h2>
<blockquote style="margin:0 0 22px;font-family:var(--serif);font-style:italic;font-size:1.2rem;color:var(--navy);border-left:3px solid var(--sky);padding-left:18px">&ldquo;I genuinely enjoy helping clients and candidates achieve their organisational and career goals.&rdquo;</blockquote>
<p class="lead">Ryan began his recruitment career in 2006, working for one of Australia's leading recruitment agencies.</p>
<p>After being a driving force behind a Sydney-based start-up and considerably growing the size of the company, Ryan moved on to establish his own specialist IT recruitment business in 2013 — F1rst Contact Recruitment.</p>
<p>He now partners with clients across various industries to provide customised solutions for their recruitment needs. When you work with F1rst Contact, you work with Ryan directly — from the first briefing call to the day your new team member starts.</p>
<ul class="checks"><li>Specialist focus on IT, contract and permanent</li><li>Clients across every industry</li><li>Based in Sydney, working right across Australia</li></ul>
<div class="sig">Ryan Graham<small>{PHONE} &middot; {EMAIL}</small></div>
<p style="margin-top:26px"><a class="btn btn-primary" href="{r('/contact-us/')}">Talk to Ryan {I['arrow']}</a></p></div>
</div></section>
<section class="section-sky"><div class="wrap"><div class="section-head center"><span class="eyebrow">In their words</span><h2>Why people work with Ryan.</h2></div>{tgrid(TESTIMONIALS[:3])}
<p style="text-align:center;margin-top:34px"><a class="btn btn-outline" href="{r('/about/testimonials/')}">Read all testimonials {I['arrow']}</a></p></div></section>
{cta_band(p)}'''
    person = {"@context":"https://schema.org","@type":"Person","@id":SITE+"/#ryan","name":"Ryan Graham","jobTitle":"Director | Principal Consultant","worksFor":{"@id":SITE+"/#org"},"email":EMAIL,"telephone":PHONE_INTL,"address":{"@type":"PostalAddress","addressLocality":"Sydney","addressCountry":"AU"}}
    if LINKEDIN: person["sameAs"]=[LINKEDIN]
    page(p, "Meet Ryan Graham, Principal IT Recruiter | F1rst Contact Recruitment",
         "Meet Ryan Graham, Director and Principal Consultant at F1rst Contact Recruitment — in IT recruitment since 2006 and founder of the Sydney specialist agency in 2013.",
         body, trail, [person], "0.8")

def testimonials():
    p = "/about/testimonials/"
    trail = [("Home","/"),("Testimonials",p)]
    body = page_hero(p, trail, "Testimonials", "Trusted by hiring managers <em>and</em> candidates.", "Feedback from the technology leaders and professionals Ryan has worked with.") + f'''
<section><div class="wrap">{tgrid(TESTIMONIALS)}</div></section>{cta_band(p, "Want results like these?")}'''
    page(p, "Client & Candidate Testimonials | F1rst Contact Recruitment",
         "Read what IT leaders and technology professionals say about working with Ryan Graham and F1rst Contact Recruitment.", body, trail, priority="0.6")

def expertise():
    p = "/area-of-expertise/"
    trail = [("Home","/"),("Areas of Expertise",p)]
    toc = "".join(f'<li><a href="#{s}">{esc(t)}</a></li>' for s, t, *_ in EXPERTISE)
    rows = "".join(f'''<article class="xp" id="{s}"><div class="icon">{I[i]}</div><div><h2>{esc(t)}</h2><p>{esc(d)}</p><div class="tags">{"".join(f"<span>{esc(x)}</span>" for x in tags)}</div></div></article>''' for s, t, i, d, tags in EXPERTISE)
    body = page_hero(p, trail, "Areas of expertise", "IT talent, across the <em>whole</em> technology team.", "We recruit contract and permanent professionals in twelve specialist areas, for businesses across all industries.") + f'''
<section><div class="wrap with-toc"><aside class="toc"><h3>Specialisms</h3><ol>{toc}</ol></aside><div>{rows}</div></div></section>{cta_band(p, "Hiring in one of these areas?", "Send Ryan the brief and get a shortlist of candidates who genuinely fit.")}'''
    svc = {"@context":"https://schema.org","@type":"ItemList","name":"IT recruitment specialisms","itemListElement":[
        {"@type":"ListItem","position":n+1,"item":{"@type":"Service","name":f"{t} recruitment","serviceType":"IT recruitment","provider":{"@id":SITE+"/#org"},"areaServed":"Australia","description":d,"url":f"{SITE}{p}#{s}"}} for n,(s,t,i,d,_) in enumerate(EXPERTISE)]}
    page(p, "Areas of Expertise: IT Roles We Recruit | F1rst Contact Recruitment",
         "Software engineers (Java, .NET, C#, DevOps), mobile, cloud, data & BI, architects, DBAs, BAs, testers, project managers and IT leaders — recruited across Australia.",
         body, trail, [svc], "0.9")

def fundamentals():
    p = "/our-recruitment-fundamentals/"
    trail = [("Home","/"),("Our Recruitment Fundamentals",p)]
    r = lambda h: rel(p, h)
    steps = [
      ("Brief","We take the time to understand the role, the business requirements and your company culture — so decision criteria are clear from day one."),
      ("Search","We search broadly and inclusively, generating candidates who respond to the full range of your criteria, with a genuine focus on diversity."),
      ("Assess","We interview thoroughly and assess skills and competencies, and only once we're confident we've considered several clearly viable, suitable candidates."),
      ("Shortlist","You see candidates who match the brief — not a pile of CVs to sort through."),
      ("Hire & integrate","We support the offer and the transition, including discussion about team and culture so your new hire settles in well."),
    ]
    tl = "".join(f'<li><div class="dot">{n+1}</div><h3>{t}</h3><p>{d}</p></li>' for n,(t,d) in enumerate(steps))
    body = page_hero(p, trail, "Our recruitment fundamentals", "A smooth process, <em>by design.</em>", "To ensure a smooth process, we hold ourselves to three performance criteria on every assignment.") + f'''
<section><div class="wrap"><div class="steps">{"".join(f'<div class="step"><div class="icon">{I[i]}</div><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for i, t, d in FUNDAMENTALS)}</div></div></section>
<section class="section-sky"><div class="wrap split"><div><span class="eyebrow">How it works</span><h2>From brief to start date.</h2><p class="lead">A simple, transparent process — and one point of contact the whole way through.</p><a class="btn btn-primary" href="{r('/contact-us/')}">Brief us on a role {I['arrow']}</a></div><ol class="timeline">{tl}</ol></div></section>
{cta_band(p)}'''
    page(p, "Our Recruitment Fundamentals & Process | F1rst Contact Recruitment",
         "How F1rst Contact Recruitment runs every IT search: a clear brief, an inclusive and broad search, and thorough interviews before you see a shortlist.", body, trail, priority="0.7")

def diversity():
    p = "/diversity-and-inclusions/"
    trail = [("Home","/"),("Diversity & Inclusion",p)]
    body = page_hero(p, trail, "Diversity &amp; inclusion", "Inclusion as a <em>business imperative.</em>", "We always look to offer a diverse candidate pool to our clients.") + f'''
<section><div class="wrap split"><div class="prose">
<h2>Your strategy, built into the search.</h2>
<p>We are keen to understand our clients' diversity strategy and policies. We then bring this into the identification process and into the role description.</p>
<p>F1rst Contact Recruitment thinks laterally about diverse talent from various backgrounds. For us, diversity includes, but is not limited to, background, gender, ethnicity, religion and physical capabilities.</p>
<h2>Merit first, always.</h2>
<p>All our hiring decisions are based on merit, ensuring our clients always get to see the top talent for their open positions.</p>
<p>Future performance of our candidates is important — so we thoroughly assess skills and competencies during the recruitment process and offer support for integration, which may include discussion about team and culture.</p>
</div>
<div class="grid">
<div class="card"><div class="icon">{I['users']}</div><h3>Diverse candidate pools</h3><p>Broad, lateral searches that reach talent from many backgrounds.</p></div>
<div class="card"><div class="icon">{I['shield']}</div><h3>Merit-based decisions</h3><p>Every candidate is assessed on skills and competencies.</p></div>
<div class="card"><div class="icon">{I['target']}</div><h3>Equitable workplaces</h3><p>We try to break down barriers and help create equitable workplaces.</p></div>
</div></div></section>{cta_band(p)}'''
    page(p, "Diversity & Inclusion in IT Recruitment | F1rst Contact Recruitment",
         "We build diverse, merit-based IT candidate pools aligned to your diversity strategy, and support integration so new hires thrive.", body, trail, priority="0.6")

def jobs():
    p = "/current-jobs/"
    trail = [("Home","/"),("Current Jobs",p)]
    r = lambda h: rel(p, h)
    li = f'<a class="btn btn-outline" href="{LINKEDIN}" target="_blank" rel="noopener">{I["in"]} Follow on LinkedIn</a>' if LINKEDIN else ""
    body = page_hero(p, trail, "Current jobs", "Your next IT role <em>starts here.</em>", "Many of our roles are filled before they're ever advertised. The best way to hear about them first is to get in touch.") + f'''
<section><div class="wrap split">
<div><span class="eyebrow">Register your interest</span><h2>Be first in line.</h2>
<p class="lead">Tell Ryan what you do and what you're looking for next — contract or permanent — and he'll let you know when a role that fits comes up.</p>
<ul class="checks"><li>Contract and permanent IT roles across Australia</li><li>Roles shared only when they genuinely match</li><li>A recruiter who understands your tech stack</li></ul>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-primary" href="{r('/contact-us/')}?type=candidate">Register interest {I['arrow']}</a>{li}</div></div>
<div class="grid g2">{xp_cards(p, EXPERTISE[:4])}</div>
</div></section>{cta_band(p, "Looking for your next role?", "Send your details through and Ryan will be in touch.")}'''
    page(p, "Current IT Jobs Sydney & Australia | F1rst Contact Recruitment",
         "Contract and permanent IT jobs in Sydney and across Australia. Register your interest with F1rst Contact Recruitment to hear about roles first.", body, trail, priority="0.8")

def employers():
    p = "/employers/"
    trail = [("Home","/"),("Employers",p)]
    r = lambda h: rel(p, h)
    faqs = [
      ("Should I hire a contractor or a permanent employee?","Contractors suit defined projects, peaks in workload and specialist skills you need quickly. Permanent hires suit ongoing roles and long-term capability. We recruit for both and can help you weigh it up."),
      ("What do you need from me to start?","A conversation about the role, the business requirements and your team culture. That brief shapes everything that follows."),
      ("Which IT roles can you help with?","Software, mobile, cloud and data engineers, architects, DBAs, change managers, infrastructure and support, business analysts, testers, project and program managers, and technology leaders."),
    ]
    body = page_hero(p, trail, "For employers", "Hire IT talent <em>that fits.</em>", "Contract and permanent technology professionals, recruited by a specialist who takes the time to understand your brief.") + f'''
<section><div class="wrap split">
<div><span class="eyebrow">Why F1rst Contact</span><h2>Fewer CVs. Better candidates.</h2>
<p class="lead">We invest in understanding the brief, the business requirements and your company culture — then only put forward people who clearly fit.</p>
<ul class="checks"><li>Specialist IT focus since 2013</li><li>Contract and permanent recruitment</li><li>Broad, inclusive searches aligned with your diversity policies</li><li>Thorough screening and interviews before you see a shortlist</li><li>One point of contact — Ryan — from brief to start date</li></ul>
<p style="margin-top:26px"><a class="btn btn-primary" href="{r('/contact-us/')}?type=employer">Brief us on a role {I['arrow']}</a></p></div>
<div>{tgrid([TESTIMONIALS[1]]).replace('class="tgrid"','class="tgrid" style="grid-template-columns:1fr;max-width:440px;margin-left:auto"')}</div>
</div></section>
<section class="section-sky"><div class="wrap"><div class="section-head"><span class="eyebrow">What we recruit</span><h2>Roles we place.</h2></div><div class="grid g3">{xp_cards(p, EXPERTISE)}</div></div></section>
<section><div class="wrap"><div class="section-head center"><span class="eyebrow">FAQ</span><h2>Questions from hiring managers.</h2></div>{faq_html(faqs)}</div></section>
{cta_band(p)}'''
    page(p, "Hire IT Talent: IT Recruitment for Employers | F1rst Contact Recruitment",
         "Hire contract and permanent IT professionals in Sydney and across Australia. Specialist recruitment for software, cloud, data, testing, BA, PM and technology leadership roles.",
         body, trail, [faq_schema(faqs)], "0.9")

def candidates():
    p = "/candidates/"
    trail = [("Home","/"),("Candidates",p)]
    r = lambda h: rel(p, h)
    faqs = [
      ("Do you charge candidates a fee?","No. Recruitment fees are paid by the hiring company."),
      ("Do you handle contract and permanent roles?","Yes — both, across all twelve of our specialist IT areas."),
      ("How do I register?","Send your details through our contact page or email Ryan directly at ryan@fcrecruitment.com.au."),
    ]
    body = page_hero(p, trail, "For candidates", "Work with a recruiter who <em>gets</em> your tech.", "Contract and permanent IT roles across Australia — with honest advice and roles that genuinely fit.") + f'''
<section><div class="wrap split">
<div><span class="eyebrow">Why candidates choose us</span><h2>Respect for your time and your career.</h2>
<p class="lead">We understand both the candidate's and the company's point of view, and only put you forward for roles that are a good match.</p>
<ul class="checks"><li>A recruiter who understands the technologies you work with</li><li>Honest feedback on your strengths</li><li>Prompt responses — no disappearing acts</li><li>Support through the offer and into your new team</li></ul>
<p style="margin-top:26px"><a class="btn btn-primary" href="{r('/contact-us/')}?type=candidate">Register with Ryan {I['arrow']}</a></p></div>
<div>{tgrid([TESTIMONIALS[3]]).replace('class="tgrid"','class="tgrid" style="grid-template-columns:1fr;max-width:440px;margin-left:auto"')}</div>
</div></section>
<section class="section-sky"><div class="wrap"><div class="section-head center"><span class="eyebrow">FAQ</span><h2>Questions from candidates.</h2></div>{faq_html(faqs)}</div></section>
{cta_band(p, "Ready for your next move?", "Tell Ryan what you're looking for and he'll be in touch.")}'''
    page(p, "IT Jobs & Careers: Register as a Candidate | F1rst Contact Recruitment",
         "Looking for a contract or permanent IT role in Sydney or across Australia? Register with specialist IT recruiter Ryan Graham at F1rst Contact Recruitment.",
         body, trail, [faq_schema(faqs)], "0.8")

def contact():
    p = "/contact-us/"
    trail = [("Home","/"),("Contact Us",p)]
    li = f'<div class="crow"><div class="icon">{I["in"]}</div><div><small>LinkedIn</small><b><a href="{LINKEDIN}" target="_blank" rel="noopener">Ryan Graham</a></b></div></div>' if LINKEDIN else ""
    xp_opts = "".join(f"<option>{esc(t)}</option>" for _, t, *_ in EXPERTISE)
    body = page_hero(p, trail, "Contact us", "Let's <em>talk.</em>", "For all enquiries, call Ryan Graham — or send a message and he'll get back to you.") + f'''
<section><div class="wrap contact-grid">
<div class="cinfo"><h2>Located in Sydney, working right across Australia.</h2>
<div class="crow"><div class="icon">{I['tel']}</div><div><small>Phone</small><b><a href="tel:{PHONE_INTL}">{PHONE}</a></b></div></div>
<div class="crow"><div class="icon">{I['mail']}</div><div><small>Email</small><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div></div>
<div class="crow"><div class="icon">{I['pin']}</div><div><small>Location</small><b>Sydney, NSW &middot; Australia-wide</b></div></div>
{li}
</div>
<form class="enquiry" data-endpoint="{FORM_ENDPOINT}" novalidate>
<h2 style="font-size:1.5rem">Send an enquiry</h2>
<div class="fields">
<div class="full"><div class="toggle" role="radiogroup" aria-label="I am">
<input type="radio" name="type" value="employer" id="type-employer" checked><label for="type-employer">I'm hiring</label>
<input type="radio" name="type" value="candidate" id="type-candidate"><label for="type-candidate">I'm looking for a role</label></div></div>
<div><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
<div><label for="f-company">Company / current role</label><input id="f-company" name="company"></div>
<div class="full"><label for="f-area">Area</label><select id="f-area" name="area"><option value="">Choose an area (optional)</option>{xp_opts}</select></div>
<div class="full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="Tell us about the role you're hiring for, or the role you're looking for."></textarea></div>
</div>
<p style="margin:22px 0 0"><button class="btn btn-primary" type="submit">Send enquiry {I['arrow']}</button></p>
<p class="form-status" role="status" aria-live="polite"></p>
<p class="form-note">Prefer to talk? Call Ryan on <a href="tel:{PHONE_INTL}">{PHONE}</a>.</p>
</form>
</div></section>'''
    cp = {"@context":"https://schema.org","@type":"ContactPage","name":"Contact F1rst Contact Recruitment","url":SITE+p,"about":{"@id":SITE+"/#org"}}
    page(p, "Contact Us | F1rst Contact Recruitment, Sydney",
         "Contact Ryan Graham at F1rst Contact Recruitment on 0430 306 679 or ryan@fcrecruitment.com.au. Specialist IT recruitment in Sydney, working Australia-wide.", body, trail, [cp], "0.9")

def notfound():
    p = "/404/"
    body = f'''<section class="page-hero" style="padding:0"><div class="wrap"><span class="eyebrow">404</span><h1>That page has <em>moved on.</em></h1>
<p class="lead">The page you're after isn't here — but the right opportunity might be.</p>
<p style="margin-top:28px"><a class="btn btn-light" href="/">Back to home {I['arrow']}</a></p></div></section>'''
    # 404 is served at any depth, so use absolute links
    global rel
    _rel = rel
    rel = lambda path, t: t
    page(p, "Page not found | F1rst Contact Recruitment", "This page could not be found.", body)
    rel = _rel
    PAGES.pop()

for fn in (home, team, testimonials, expertise, fundamentals, diversity, jobs, employers, candidates, contact, notfound):
    fn()

sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES) + "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
print("built", len(PAGES), "pages")
