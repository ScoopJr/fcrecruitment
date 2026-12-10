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
LINKEDIN = "https://www.linkedin.com/company/f1rst-contact-recruitment/"
RYAN_LI = "https://www.linkedin.com/in/ryangraham1/"
ANEESHA_LI = "https://www.linkedin.com/in/aneeshagraham/"
FORM_ENDPOINT = "https://www.missedcalls.com.au/api/site-leads"  # shared site-leads backend
FORM_SLUG = "fc-recruitment"
LEGAL_NAME = "F1rst Contact Recruitment Pty Ltd"
ABN = "36 162 856 993"
TAGLINE = "F1rst in connecting the right talent to the right opportunity"
TODAY = datetime.date.today().isoformat()
import hashlib
def _v(f):
    try: return hashlib.md5(open(os.path.join(ROOT, "assets", f), "rb").read()).hexdigest()[:8]
    except OSError: return "1"
CSS_V, JS_V = _v("site.css"), _v("site.js")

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
# ---------------------------------------------------------------- content (wording from the original site)
# (slug, title, icon, sub-items, short line for homepage, longer text for Areas of Expertise page)
EXPERTISE = [
 ("software-engineers","Software Engineers","code",["Java",".NET","C#","DevOps","C++","Front End"],
  "Developers across a range of technologies and frameworks.",
  "We can provide software engineers across a range of technologies, including Java, .NET, C#, DevOps, C++ and Front End. Whether you need a contractor for a project or a permanent addition to your team, we match engineers to both the technology and the culture of your business."),
 ("iphone-android-engineers","iPhone and Android Engineers","phone_m",[],
  "Mobile engineers building apps for iPhone and Android.",
  "Engineers who design and build mobile applications for iPhone and Android devices. We find mobile talent with the right technical skills and experience for your project and your users."),
 ("data-warehouse-bi","Data Warehouse and BI Consultants","chart",[],
  "Consultants who turn your data into reporting and insight.",
  "Data warehouse and BI consultants who design, build and maintain the systems that turn your data into reporting and insight, so the business can make better decisions."),
 ("cloud-engineers","Cloud Engineers","cloud",[],
  "Engineers who build and support your cloud environments.",
  "Cloud engineers with the skills to design, migrate, build and support cloud environments, helping your business get the most out of the cloud."),
 ("solutions-architects","Solutions Architects and Designers","arch",["Technical","Pre-Sales"],
  "Technical and Pre-Sales architects and designers.",
  "Technical and Pre-Sales solutions architects and designers who understand both the technology and the business requirements, and design solutions that meet them."),
 ("database-administrators","Database Administrators","db",[],
  "Specialists who keep your databases secure and performing.",
  "Database administrators who install, maintain, secure and tune the databases your business relies on, keeping your data available and performing."),
 ("change-management","Change Management","change",[],
  "Professionals who guide people through change.",
  "Change management professionals who help your people and teams adopt new systems, processes and ways of working, so that change is successful and lasting."),
 ("infrastructure-help-desk","Infrastructure and Help Desk Support","infra",[],
  "Support for your systems, networks and users.",
  "Infrastructure and help desk professionals who support your systems, networks and users day to day, keeping the business running smoothly."),
 ("business-analysts","Business Analysts","ba",[],
  "Analysts who connect the business with technology.",
  "Business analysts who work with stakeholders to understand business requirements and objectives, and translate them clearly for technology teams."),
 ("engineering-managers","Engineering Managers and Tech Directors","lead",[],
  "Leaders for your engineering and technology teams.",
  "Engineering managers and tech directors who lead teams, set technical direction and deliver against the objectives of the business."),
 ("project-program-managers","Project and Program Managers","pm",[],
  "Managers who deliver IT projects and programs.",
  "Project and program managers who plan, manage and deliver IT projects and programs, keeping stakeholders informed along the way."),
 ("test-engineers","Test Engineers and Test Analysts","test",[],
  "Specialists who make sure your software works as it should.",
  "Test engineers and test analysts who plan and carry out testing, both manual and automated, to make sure your software is delivered to a high standard."),
]

TESTIMONIALS = [
 ("I feel compelled to write a recommendation for Ryan as he is easily the best recruitment consultant I have had the pleasure of being a client of. His understanding of the role and the wider industry was exceptional…","Alasdair Humberston","Senior CRO & Experimentation Leader"),
 ("Ryan's candidates were always stronger than other recruiter's. This is due to his expertise in the technologies he recruits for, and a careful and diligent screening processes.","Kelvin Chang","Managing Director, OZ Discus Pty Ltd"),
 ("I have worked with Ryan for many years and he has never failed to deliver high-quality candidates that match the brief… I can definitely recommend using his services.","James Malloch","Head of IT at SALMAT"),
 ("Ryan is one of those very rare recruitment consultants who understands both the candidate and the company's point of view …and will only send candidates that are a good match to the required role.","Brendan Ghumman","Software Development Manager, Infomedia"),
 ("Ryan is seasoned, enthusiastic and has a penchant for spotting opportunities. I am especially thankful for his empathy and the fact that he was among the very few recruiters who promptly responded.","Sandeep Pandey","Senior Consultant at Deloitte"),
 ("I have worked with Ryan over the past year or so and highly regard his professionalism, friendliness and honesty. He takes the time to understand what I am after in order to provide me with the best possible resources for my teams.","Daniel Christos","Founder & Director, Cypha Interactive"),
 ("Due to his specialism in .NET developers, he easily understands what your strengths are technically as well as your weaknesses. I felt very comfortable working with him.","Bishoy Hanna","Solutions Architect"),
 ("Ryan definitely went above and beyond for me when I was looking for another role to move on to, he put heaps of effort into lining up opportunities for me, and ultimately, this led to me getting offer! Highly recommended!","David Carson","Principal Software Engineer, DesignCrowd"),
 ("Ryan provides great work, excellent communications and fantastic results. I have worked with him multiple times and look forward to doing so again in the future.","Bipro Das","Head of Engineering"),
 ("I have dealt with Ryan as a recruiter for myself and have found him very helpful, enthusiastic and just a very pleasing person to work with. He presents himself as someone who knows his stuff and does his best for both the employers and candidates he represents.","Gerard Pang","Software Architect, Indue Ltd"),
 ("Ryan is a very professional recruiter. His genuine intention to help candidates finding their dream job makes him stand out from the crowd. Very recommended IT recruiter.","Ingsen Tjoeng","Agile Delivery Lead"),
 ("Great consultant. Superior in negotiation skills. Friendly and very helpful.","Norm To","Digital Consultant"),
]

FUNDAMENTALS = [
 ("ear","Hiring managers feel their views have been heard and decision criteria are clear","We invest in understanding the brief, business requirements and company culture."),
 ("users","Process is inclusive and broad","We make sure we generate candidates who respond to the range of desired criteria, including a focus on diversity."),
 ("target","Thorough interview process","We conduct thorough candidate interviews once we are confident that we have considered several candidates who are clearly viable and suitable."),
]

ABOUT = [
 "F1rst Contact Recruitment specialises in placing contract and permanent Tech Talent across all industries within Australia, UK/Europe, USA, Singapore, South Africa and Asia.",
 "We believe that people are the most important part of any business and so we work hard to understand the needs and objectives of both clients and candidates, in order to connect the right talent to the right opportunity.",
 "With nearly 20 years experience in Tech Search, we are more than able to offer a comprehensive view of the industry to clients and candidates alike and create a tailored solution to meet your needs.",
]
REGIONS = ["Australia","UK & Europe","USA","Singapore","Vietnam","South Africa","Asia Pacific"]
LOCATION = "Based in Sydney, we work with clients globally"
QUOTE = "I genuinely enjoy helping clients and candidates achieve their organisational and career goals."

# ---------------------------------------------------------------- layout
NAV = [
 ("About","/",[("Meet the Team","/about/meet-the-team/"),("Testimonials","/about/testimonials/")]),
 ("Areas of Expertise","/area-of-expertise/",[]),
 ("International","/international-recruitment/",[]),
 ("Our Recruitment Fundamentals","/our-recruitment-fundamentals/",[]),
 ("Diversity and Inclusions","/diversity-and-inclusions/",[]),
 ("Current Jobs","/current-jobs/",[]),
]

def rel(path, target):
    """Relative link from page `path` (e.g. /about/testimonials/) to `target`."""
    depth = path.strip("/").count("/") + (1 if path.strip("/") else 0)
    pre = "../" * depth
    t = target.lstrip("/")
    return (pre + t) if (pre + t) else "./"

def esc(s): return html.escape(s, quote=True)

def wordmark(): return 'F1rst Contact Recruitment'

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
<a class="brand" href="{rel(path,'/')}" aria-label="{NAME} home"><img src="{rel(path,'/assets/mark.svg')}" alt="" width="44" height="44"><span>{wordmark()}</span></a>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
<nav aria-label="Main"><ul class="menu">{"".join(items)}</ul></nav>
</div></header>'''

def footer(path):
    r = lambda h: rel(path, h)
    xp = "".join(f'<li><a href="{r("/area-of-expertise/")}#{s}">{t}</a></li>' for s, t, *_ in EXPERTISE[:6])
    li = f'<li><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li>' if LINKEDIN else ""
    return f'''<footer class="site-footer"><div class="wrap">
<div class="fgrid">
<div><a class="brand" href="{r('/')}"><img src="{r('/assets/mark.svg')}" alt="" width="44" height="44"><span>{wordmark()}</span></a>
<p class="tagline">{TAGLINE}</p></div>
<div><h4>About</h4><ul><li><a href="{r('/')}">About</a></li><li><a href="{r('/about/meet-the-team/')}">Meet the Team</a></li><li><a href="{r('/about/testimonials/')}">Testimonials</a></li><li><a href="{r('/international-recruitment/')}">International Recruitment</a></li><li><a href="{r('/our-recruitment-fundamentals/')}">Our Recruitment Fundamentals</a></li><li><a href="{r('/diversity-and-inclusions/')}">Diversity and Inclusions</a></li><li><a href="{r('/current-jobs/')}">Current Jobs</a></li></ul></div>
<div><h4>Areas of Expertise</h4><ul>{xp}<li><a href="{r('/area-of-expertise/')}">View all &rarr;</a></li></ul></div>
<div><h4>Contact Us</h4><ul><li><a href="tel:{PHONE_INTL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{LOCATION}</li>{li}</ul></div>
</div>
<div class="fbottom"><span>&copy; {datetime.date.today().year} {LEGAL_NAME} &middot; <span style="white-space:nowrap">ABN {ABN}</span></span><span><a href="{r('/privacy-policy/')}">Privacy Policy</a></span><span class="credit">Built by <a href="https://missedcalls.com.au" target="_blank" rel="noopener">MissedCalls.com.au</a></span></div>
</div></footer>
<div class="callbar"><a href="tel:{PHONE_INTL}">{I['tel']}Call Ryan</a><a href="mailto:{EMAIL}">{I['mail']}Email</a></div>'''

def org_schema():
    o = {
      "@context":"https://schema.org","@type":"EmploymentAgency","@id":SITE+"/#org",
      "name":NAME,"alternateName":"First Contact Recruitment","url":SITE+"/",
      "logo":SITE+"/assets/icon-512.png","image":SITE+"/assets/og-image.png",
      "description":ABOUT[0],
      "telephone":PHONE_INTL,"email":EMAIL,"foundingDate":"2013",
      "address":{"@type":"PostalAddress","addressLocality":"Sydney","addressRegion":"NSW","addressCountry":"AU"},
      "areaServed":[{"@type":"Place","name":x} for x in REGIONS],
      "founder":{"@type":"Person","@id":SITE+"/#ryan","name":"Ryan Graham","jobTitle":"Director | Principal Consultant"},
      "knowsAbout":["IT recruitment","Contract recruitment","Permanent recruitment"]+[t for _,t,*_ in EXPERTISE],
      "slogan":TAGLINE,
      "legalName":LEGAL_NAME,
      "taxID":ABN.replace(" ", ""),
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
<link rel="stylesheet" href="{r('/assets/site.css')}?v={CSS_V}">
{ld}
</head>
<body>
{header(path)}
<main id="main">
{body}
</main>
{footer(path)}
<script src="{r('/assets/site.js')}?v={JS_V}" defer></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/404/" else os.path.join(ROOT, "404.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(doc)

def page_hero(path, trail, eyebrow, h1, lead=""):
    lp = f'<p class="lead">{lead}</p>' if lead else ""
    return f'''<section class="page-hero" style="padding:0"><div class="wrap">{crumbs_html(path, trail)}
<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1>{lp}</div></section>'''

def cta_band(path):
    r = lambda x: rel(path, x)
    return f'''<section><div class="wrap"><div class="cta-band"><div><h2>Contact Us</h2><p>For all enquiries please call Ryan Graham. {LOCATION}.</p></div>
<div class="btns"><a class="btn btn-light" href="tel:{PHONE_INTL}">{I['tel']} {PHONE}</a><a class="btn btn-ghost" href="mailto:{EMAIL}">{EMAIL}</a></div></div></div></section>'''

def tgrid(items, car=True):
    return f'<div class="tgrid{" mcar" if car else ""}">' + "".join(
        f'<figure class="tcard"><blockquote>{esc(q)}</blockquote><figcaption>{esc(n)}<small>{esc(t)}</small></figcaption></figure>'
        for q, n, t in items) + "</div>"

def xp_cards(path, items, link=True):
    out = []
    for s, t, i, tags, short, _ in items:
        tg = '<div class="tags">' + "".join(f"<span>{esc(x)}</span>" for x in tags) + "</div>" if tags else ""
        inner = f'<div class="icon">{I[i]}</div><h3>{esc(t)}</h3><p>{esc(short)}</p>{tg}'
        if link:
            out.append(f'<a class="card card-link" href="{rel(path,"/area-of-expertise/")}#{s}">{inner}</a>')
        else:
            out.append(f'<div class="card" id="{s}">{inner}</div>')
    return "".join(out)

def fundamentals_block(eyebrow, heading, intro=""):
    items = "".join(f'<li class="fstep"><span class="fnum">0{n+1}</span><div class="icon">{I[i]}</div><div><h3>{esc(t)}</h3><p>{esc(d)}</p></div></li>' for n, (i, t, d) in enumerate(FUNDAMENTALS))
    ip = f'<p class="lead">{intro}</p>' if intro else ""
    return f'''<section class="fund"><div class="wrap fund-grid">
<div class="fund-head"><span class="eyebrow">{eyebrow}</span><h2>{heading}</h2>{ip}</div>
<div class="fund-rail"><div class="fund-fill"></div><ol class="fund-list">{items}</ol></div>
</div></section>'''

# ---------------------------------------------------------------- pages
def home():
    p = "/"
    r = lambda h: rel(p, h)
    marquee = "".join(f"<span>{esc(t)}</span>" for _, t, *_ in EXPERTISE) * 2
    body = f'''
<section class="hero" style="padding:0"><div class="wrap">
<div>
<span class="eyebrow">Specialists in IT Recruitment</span>
<h1>F1rst in connecting the right <em>talent</em> to the right <em>opportunity</em></h1>
<p class="lead">{ABOUT[0]}</p>
<div class="hero-ctas"><a class="btn btn-primary" href="{r('/contact-us/')}">Contact Us {I['arrow']}</a><a class="btn btn-ghost" href="{r('/area-of-expertise/')}">Areas of Expertise</a></div>
<div class="hero-meta"><span>{I['brief']}Contract and permanent</span><span>{I['pin']}{LOCATION}</span></div>
</div>
<div class="hero-art" aria-hidden="true">
<div class="hero-bubble leaf"><div class="q">&ldquo;</div><p>{QUOTE}</p><cite>Ryan Graham<small>Director | Principal Consultant</small></cite></div>
<img class="hero-mark" src="{r('/assets/mark.svg')}" alt="">
<div class="chip c1"><i></i>Software Engineers</div><div class="chip c2"><i></i>Cloud Engineers</div><div class="chip c3"><i></i>Business Analysts</div><div class="chip c4"><i></i>Test Engineers</div>
</div>
</div></section>

<div class="stats"><div class="wrap"><div class="grid g4">
<div class="stat"><b data-count="20" data-suffix="+">20+</b><span>Years experience in Tech Search</span></div>
<div class="stat"><b data-count="2006">2006</b><span>Recruiting tech talent since</span></div>
<div class="stat"><b data-count="2013">2013</b><span>F1rst Contact Recruitment established</span></div>
<div class="stat"><b>Global</b><span>Contract and permanent, across all industries</span></div>
</div></div></div>

<section><div class="wrap split">
<div><span class="eyebrow">About</span><h2>About F1rst Contact Recruitment</h2>
<p class="lead">{ABOUT[1]}</p>
<p>{ABOUT[2]}</p>
<a class="btn btn-outline" href="{r('/about/meet-the-team/')}">Meet the Team {I['arrow']}</a></div>
<div class="founder-art" style="justify-self:center"><div class="leaf"><img src="{r('/assets/mark.svg')}" alt="" style="width:38%;margin-bottom:6px"><p>{TAGLINE}</p></div></div>
</div></section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee}</div></div>

<section class="section-sky"><div class="wrap">
<div class="section-head"><span class="eyebrow">Areas of Expertise</span><h2>We can provide IT professionals in different categories</h2></div>
<div class="grid g4 mcar">{xp_cards(p, EXPERTISE)}</div>
</div></section>

<section class="world"><div class="wrap split">
<div><span class="eyebrow">International Recruitment</span><h2>Based in Sydney, placing Tech Talent globally</h2>
<p class="lead">We work with clients and candidates in Australia, UK/Europe, USA, Singapore, Vietnam, South Africa and across Asia Pacific.</p>
<a class="btn btn-light" href="{r('/international-recruitment/')}">International Recruitment {I['arrow']}</a></div>
<div>{region_tiles()}</div>
</div></section>

{fundamentals_block("Our Recruitment Fundamentals", "To ensure a smooth process, we implement the following performance criteria")}

<section class="section-sky"><div class="wrap">
<div class="section-head center"><span class="eyebrow">Testimonials</span><h2>Testimonials</h2></div>
{tgrid(TESTIMONIALS[:6])}
<p style="text-align:center;margin-top:34px"><a class="btn btn-outline" href="{r('/about/testimonials/')}">Read more testimonials {I['arrow']}</a></p>
</div></section>

<section><div class="wrap duo">
<div class="panel dark"><span class="eyebrow" style="color:var(--sky)">Diversity and Inclusions</span><h3>Inclusion as a Business Imperative</h3><p>We always look to offer a diverse candidate pool to our clients.</p><a class="btn btn-light" href="{r('/diversity-and-inclusions/')}">Read more {I['arrow']}</a></div>
<div class="panel light"><span class="eyebrow" style="color:var(--navy)">Current Jobs</span><h3>Current Jobs</h3><p>For all enquiries please call Ryan Graham on {PHONE}.</p><a class="btn btn-primary" href="{r('/current-jobs/')}">Current Jobs {I['arrow']}</a></div>
</div></section>
{contact_block(p, "Get in touch")}'''
    page(p, "F1rst Contact Recruitment | Specialists in IT Recruitment, Sydney",
         "F1rst Contact Recruitment specialises in the contract and permanent recruitment of IT professionals across all industries in Australia and globally.",
         body, schemas=[{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":SITE+"/"}], priority="1.0")

def team():
    p = "/about/meet-the-team/"
    trail = [("About","/"),("Meet the Team",p)]
    r = lambda h: rel(p, h)
    def li_btn(url, name):
        return f'<a class="btn btn-outline" href="{url}" target="_blank" rel="noopener">{I["in"]} {name} on LinkedIn</a>'
    body = page_hero(p, trail, "About", "Meet the <em>Team</em>") + f'''
<section><div class="wrap founder">
<div class="founder-art"><div class="leaf"><div class="mono">RG</div><p>Ryan Graham<br><small style="font-family:var(--sans);color:var(--sky);font-size:.85rem;letter-spacing:.08em;text-transform:uppercase">Director | Principal Consultant</small></p></div>
<div class="badge"><b>Since 2006</b>in recruitment</div></div>
<div><span class="eyebrow">Director | Principal Consultant</span><h2>Ryan Graham</h2>
<blockquote style="margin:0 0 22px;font-family:var(--serif);font-style:italic;font-size:1.2rem;color:var(--navy);border-left:3px solid var(--sky);padding-left:18px">&ldquo;{QUOTE}&rdquo;</blockquote>
<p class="lead">Ryan began his recruitment career in 2006 working for one of Australia's leading recruitment agencies.</p>
<p>Then, after being a driving force behind a Sydney based start-up and considerably growing the size of the company, Ryan moved on to establish his own specialist IT recruitment business in 2013 – F1rst Contact Recruitment.</p>
<p>He now partners with clients across various industries to provide customised solutions for their recruitment needs.</p>
<div class="sig">Ryan Graham<small>{PHONE} &middot; {EMAIL}</small></div>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:26px"><a class="btn btn-primary" href="{r('/contact-us/')}">Contact Us {I['arrow']}</a>{li_btn(RYAN_LI, "Ryan")}</div></div>
</div></section>
<section class="section-sky"><div class="wrap founder founder-rev">
<div><span class="eyebrow">Principal Consultant | Executive and Tech Search</span><h2>Aneesha Graham</h2>
<p class="lead">Aneesha joined F1rst Contact Recruitment in 2025 as Principal Consultant, focusing on Executive and Tech Search.</p>
<p>Like Ryan, she works hard to understand the needs and objectives of both clients and candidates, in order to connect the right talent to the right opportunity.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:26px">{li_btn(ANEESHA_LI, "Aneesha")}</div></div>
<div class="founder-art"><div class="leaf" style="background:var(--blue)"><div class="mono" style="color:#fff">AG</div><p>Aneesha Graham<br><small style="font-family:var(--sans);color:var(--sky-2);font-size:.85rem;letter-spacing:.08em;text-transform:uppercase">Principal Consultant</small></p></div>
<div class="badge"><b>Since 2025</b>at F1rst Contact</div></div>
</div></section>
<section><div class="wrap"><div class="section-head center"><span class="eyebrow">Testimonials</span><h2>Testimonials</h2></div>{tgrid(TESTIMONIALS[:3])}
<p style="text-align:center;margin-top:34px"><a class="btn btn-outline" href="{r('/about/testimonials/')}">Read more testimonials {I['arrow']}</a></p></div></section>
{cta_band(p)}'''
    ryan = {"@context":"https://schema.org","@type":"Person","@id":SITE+"/#ryan","name":"Ryan Graham","jobTitle":"Director | Principal Consultant","worksFor":{"@id":SITE+"/#org"},"email":EMAIL,"telephone":PHONE_INTL,"sameAs":[RYAN_LI],"address":{"@type":"PostalAddress","addressLocality":"Sydney","addressCountry":"AU"}}
    aneesha = {"@context":"https://schema.org","@type":"Person","@id":SITE+"/#aneesha","name":"Aneesha Graham","jobTitle":"Principal Consultant | Executive and Tech Search","worksFor":{"@id":SITE+"/#org"},"sameAs":[ANEESHA_LI],"address":{"@type":"PostalAddress","addressLocality":"Sydney","addressCountry":"AU"}}
    page(p, "Meet the Team – Ryan & Aneesha Graham | F1rst Contact Recruitment",
         "Meet Ryan Graham, Director and Principal Consultant, in recruitment since 2006, and Aneesha Graham, Principal Consultant for Executive and Tech Search, at F1rst Contact Recruitment.",
         body, trail, [ryan, aneesha], "0.8")

def testimonials():
    p = "/about/testimonials/"
    trail = [("About","/"),("Testimonials",p)]
    body = page_hero(p, trail, "About", "Testimonials") + f'''
<section><div class="wrap">{tgrid(TESTIMONIALS, car=False)}</div></section>{cta_band(p)}'''
    page(p, "Testimonials | F1rst Contact Recruitment",
         "What clients and candidates say about working with Ryan Graham at F1rst Contact Recruitment, specialists in IT recruitment.", body, trail, priority="0.6")

def expertise():
    p = "/area-of-expertise/"
    trail = [("About","/"),("Areas of Expertise",p)]
    toc = "".join(f'<li><a href="#{s}">{esc(t)}</a></li>' for s, t, *_ in EXPERTISE)
    def row(s, t, i, tags, long):
        tg = ('<div class="tags">' + "".join(f"<span>{esc(x)}</span>" for x in tags) + "</div>") if tags else ""
        return f'<article class="xp" id="{s}"><div class="icon">{I[i]}</div><div><h2>{esc(t)}</h2><p>{esc(long)}</p>{tg}</div></article>'
    rows = "".join(row(s, t, i, tags, long) for s, t, i, tags, short, long in EXPERTISE)
    body = page_hero(p, trail, "Areas of Expertise", "Areas of <em>Expertise</em>", "We can provide IT professionals in different categories:") + f'''
<section><div class="wrap with-toc"><aside class="toc"><h3>Areas of Expertise</h3><ol>{toc}</ol></aside><div>{rows}</div></div></section>{cta_band(p)}'''
    svc = {"@context":"https://schema.org","@type":"ItemList","name":"Areas of Expertise","itemListElement":[
        {"@type":"ListItem","position":n+1,"item":{"@type":"Service","name":t,"serviceType":"IT recruitment","description":long,"provider":{"@id":SITE+"/#org"},"areaServed":"Australia","url":f"{SITE}{p}#{s}"}} for n,(s,t,i,tags,short,long) in enumerate(EXPERTISE)]}
    page(p, "Areas of Expertise – IT Recruitment | F1rst Contact Recruitment",
         "We can provide IT professionals in different categories: software engineers (Java, .NET, C#, DevOps, C++, Front End), cloud, data warehouse and BI, architects, DBAs, BAs, testers and more.",
         body, trail, [svc], "0.9")

def fundamentals():
    p = "/our-recruitment-fundamentals/"
    trail = [("About","/"),("Our Recruitment Fundamentals",p)]
    body = page_hero(p, trail, "Our Recruitment Fundamentals", "Our Recruitment <em>Fundamentals</em>", "To ensure a smooth process, we implement the following performance criteria:") + f'''
{fundamentals_block("Our Recruitment Fundamentals", "Performance criteria")}{cta_band(p)}'''
    page(p, "Our Recruitment Fundamentals | F1rst Contact Recruitment",
         "To ensure a smooth process we invest in understanding the brief, run an inclusive and broad process, and conduct thorough candidate interviews.", body, trail, priority="0.7")

def diversity():
    p = "/diversity-and-inclusions/"
    trail = [("About","/"),("Diversity and Inclusions",p)]
    body = page_hero(p, trail, "Diversity and Inclusions", "Inclusion as a <em>Business Imperative</em>", "We always look to offer a diverse candidate pool to our clients") + f'''
<section><div class="wrap split"><div class="prose">
<p class="lead">We are keen to understand our clients' diversity strategy and policies. We then bring this into the identification process and into the role description.</p>
<p>F1rst Contact Recruitment thinks laterally about diverse talent from various backgrounds. For us diversity includes, but is not limited to background, gender, ethnicity, religion and physical capabilities.</p>
<p>All our hiring decisions are based on merit, ensuring our clients always get to see the top talent for their open positions.</p>
<p>Future performance of our candidates is important – therefore we thoroughly assess skills and competencies during the recruitment process and offer support for integration, which may include discussion about team and culture.</p>
</div>
<div class="founder-art" style="justify-self:center"><div class="leaf" style="background:var(--sky);color:var(--navy)"><p style="color:var(--navy);font-size:1.3rem;margin:0">We try to break down barriers and help create equitable workplaces.</p></div></div>
</div></section>{cta_band(p)}'''
    page(p, "Diversity and Inclusions | F1rst Contact Recruitment",
         "Inclusion as a business imperative: we always look to offer a diverse candidate pool to our clients, with all hiring decisions based on merit.", body, trail, priority="0.6")

def jobs():
    p = "/current-jobs/"
    trail = [("About","/"),("Current Jobs",p)]
    body = page_hero(p, trail, "Current Jobs", "Current <em>Jobs</em>", "For all enquiries please call Ryan Graham") + f'''
<section><div class="wrap split">
<div><h2>Contact Ryan Graham</h2>
<p class="lead">{LOCATION}.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:24px"><a class="btn btn-primary" href="tel:{PHONE_INTL}">{I['tel']} {PHONE}</a><a class="btn btn-outline" href="mailto:{EMAIL}">{I['mail']} {EMAIL}</a></div></div>
<div class="grid g2 mcar">{xp_cards(p, EXPERTISE[:4])}</div>
</div></section>'''
    page(p, "Current Jobs – IT Jobs | F1rst Contact Recruitment",
         "Current IT jobs with F1rst Contact Recruitment. For all enquiries please call Ryan Graham on 0430 306 679. Based in Sydney, we work with clients globally.", body, trail, priority="0.8")

def contact_block(path, heading=""):
    xp_opts = "".join(f"<option>{esc(t)}</option>" for _, t, *_ in EXPERTISE)
    head = f'<div class="section-head center"><span class="eyebrow">Contact Us</span><h2>{heading}</h2><p class="lead" style="margin:0 auto">For all enquiries please call Ryan Graham</p></div>' if heading else ""
    return f'''<section id="contact"><div class="wrap">{head}<div class="contact-grid">
<div class="cinfo"><h2>{LOCATION}</h2>
<div class="crow"><div class="icon">{I['tel']}</div><div><small>Phone</small><b><a href="tel:{PHONE_INTL}">{PHONE}</a></b></div></div>
<div class="crow"><div class="icon">{I['mail']}</div><div><small>Email</small><b><a href="mailto:{EMAIL}">{EMAIL}</a></b></div></div>
<div class="crow"><div class="icon">{I['pin']}</div><div><small>Web</small><b>www.fcrecruitment.com.au</b></div></div>
<div class="crow"><div class="icon">{I['in']}</div><div><small>Social Networks</small><b><a href="{LINKEDIN}" target="_blank" rel="noopener">F1rst Contact Recruitment</a></b><b><a href="{RYAN_LI}" target="_blank" rel="noopener">Ryan Graham</a></b></div></div>
</div>
<form class="enquiry" data-endpoint="{FORM_ENDPOINT}" data-slug="{FORM_SLUG}" novalidate>
<div style="position:absolute;left:-9999px" aria-hidden="true"><label for="f-website">Website</label><input id="f-website" name="website" tabindex="-1" autocomplete="off"></div>
<h2 style="font-size:1.5rem">Send an enquiry</h2>
<div class="fields">
<div class="full"><div class="toggle" role="radiogroup" aria-label="I am">
<input type="radio" name="type" value="employer" id="type-employer" checked><label for="type-employer">I'm hiring</label>
<input type="radio" name="type" value="candidate" id="type-candidate"><label for="type-candidate">I'm looking for a role</label></div></div>
<div><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div><label for="f-company">Company / current role</label><input id="f-company" name="company"></div>
<div class="full"><label for="f-area">Area</label><select id="f-area" name="area"><option value="">Choose an area (optional)</option>{xp_opts}</select></div>
<div class="full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="Tell us about the role you're hiring for, or the role you're looking for."></textarea></div>
</div>
<p style="margin:22px 0 0"><button class="btn btn-primary" type="submit">Send enquiry {I['arrow']}</button></p>
<p class="form-status" role="status" aria-live="polite"></p>
<p class="form-note">Prefer to talk? Call Ryan on <a href="tel:{PHONE_INTL}">{PHONE}</a>. We only use your details to respond to your enquiry &ndash; see our <a href="{rel(path,'/privacy-policy/')}">Privacy Policy</a>.</p>
</form>
</div></div></section>'''

def contact():
    p = "/contact-us/"
    trail = [("About","/"),("Contact Us",p)]
    body = page_hero(p, trail, "Contact Us", "Contact <em>Us</em>", "For all enquiries please call Ryan Graham") + contact_block(p)
    cp = {"@context":"https://schema.org","@type":"ContactPage","name":"Contact F1rst Contact Recruitment","url":SITE+p,"about":{"@id":SITE+"/#org"}}
    page(p, "Contact Us | F1rst Contact Recruitment",
         "For all enquiries please call Ryan Graham on 0430 306 679 or email ryan@fcrecruitment.com.au. Based in Sydney, we work with clients globally.", body, trail, [cp], "0.9")

def region_tiles():
    return '<div class="regions">' + "".join(f'<div class="region"><span class="rdot"></span>{esc(x)}</div>' for x in REGIONS) + "</div>"

def international():
    p = "/international-recruitment/"
    trail = [("About","/"),("International Recruitment",p)]
    r = lambda h: rel(p, h)
    body = page_hero(p, trail, "International Recruitment", "Tech Talent, <em>globally</em>",
        "F1rst Contact specialises in contract and permanent search and recruitment, focusing on the placement of professionals within the technology sector across all industries globally.") + f'''
<section><div class="wrap split">
<div><span class="eyebrow">Where we work</span><h2>Based in Sydney, placing Tech Talent around the world</h2>
<p class="lead">We work with clients and candidates in Australia, UK/Europe, USA, Singapore, Vietnam, South Africa and across Asia Pacific.</p>
<p>{ABOUT[1]}</p>
<p>{ABOUT[2]}</p></div>
<div>{region_tiles()}</div>
</div></section>
<section class="section-sky"><div class="wrap">
<div class="section-head"><span class="eyebrow">Areas of Expertise</span><h2>We can provide IT professionals in different categories</h2></div>
<div class="grid g4 mcar">{xp_cards(p, EXPERTISE[:8])}</div>
<p style="margin-top:34px"><a class="btn btn-primary" href="{r('/area-of-expertise/')}">Areas of Expertise {I['arrow']}</a></p>
</div></section>
{contact_block(p, "Recruiting internationally?")}'''
    svc = {"@context":"https://schema.org","@type":"Service","name":"International Tech Recruitment","serviceType":"IT recruitment","provider":{"@id":SITE+"/#org"},"areaServed":[{"@type":"Place","name":x} for x in REGIONS],"url":SITE+p}
    page(p, "International Tech Recruitment | F1rst Contact Recruitment",
         "Contract and permanent tech recruitment from Sydney across Australia, UK/Europe, USA, Singapore, Vietnam, South Africa and Asia Pacific.",
         body, trail, [svc], "0.8")

def privacy():
    p = "/privacy-policy/"
    trail = [("About","/"),("Privacy Policy",p)]
    body = page_hero(p, trail, "Privacy Policy", "Privacy <em>Policy</em>", "How we handle your personal information.") + f'''
<section><div class="wrap"><div class="prose">
<p><b>{LEGAL_NAME}</b> (ABN {ABN}) (&ldquo;we&rdquo;, &ldquo;us&rdquo;) respects your privacy. This policy explains how we collect, use and look after personal information, including when you use this website. Last updated: December 2026.</p>

<h2>What we collect</h2>
<p>When you send an enquiry through this website, we collect the details you give us: your name, email address, phone number, company or current role, the area you&rsquo;re interested in, and your message.</p>
<p>As a recruitment business, we may also collect information you share with us directly, such as your CV, work history, skills, references and the roles you&rsquo;re interested in.</p>

<h2>How we use it</h2>
<ul class="checks">
<li>To respond to your enquiry</li>
<li>To match candidates with suitable roles, and clients with suitable candidates</li>
<li>To keep in touch about relevant opportunities, if you&rsquo;d like us to</li>
</ul>
<p>We will not share a candidate&rsquo;s details with a client without their agreement, and we never sell personal information.</p>

<h2>How enquiries are handled and stored</h2>
<p>Enquiries sent through this website are delivered to us by email through a secure form service, which also keeps a record of each enquiry. The providers that run this service and host this website may store or process information outside Australia, including in India and the United States. We only use providers that take reasonable steps to keep information secure.</p>

<h2>Cookies and tracking</h2>
<p>This website does not use advertising or tracking cookies, and does not run analytics. Like most websites, our hosting provider may keep basic technical logs (such as IP addresses) for security and to keep the site running.</p>

<h2>Keeping your information secure</h2>
<p>We take reasonable steps to protect personal information from misuse, loss and unauthorised access, and we keep it only as long as we need it.</p>

<h2>Accessing or correcting your information</h2>
<p>You can ask to see, correct or delete the personal information we hold about you at any time. Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call {PHONE}.</p>

<h2>Questions or complaints</h2>
<p>If you have a question or concern about how we have handled your information, please contact Ryan Graham at <a href="mailto:{EMAIL}">{EMAIL}</a> and we will respond as soon as we can. If you are not satisfied with our response, you can contact the Office of the Australian Information Commissioner at <a href="https://www.oaic.gov.au" target="_blank" rel="noopener">oaic.gov.au</a>.</p>
</div></div></section>'''
    page(p, "Privacy Policy | F1rst Contact Recruitment",
         "How F1rst Contact Recruitment collects, uses and protects personal information, including enquiries sent through this website.",
         body, trail, priority="0.3")

def notfound():
    p = "/404/"
    body = f'''<section class="page-hero" style="padding:0"><div class="wrap"><span class="eyebrow">404</span><h1>Page not found</h1>
<p style="margin-top:28px"><a class="btn btn-light" href="/">Home {I['arrow']}</a></p></div></section>'''
    global rel
    _rel = rel
    rel = lambda path, t: t
    page(p, "Page not found | F1rst Contact Recruitment", "This page could not be found.", body)
    rel = _rel
    PAGES.pop()

for fn in (home, team, testimonials, expertise, international, fundamentals, diversity, jobs, contact, privacy, notfound):
    fn()

sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES) + "</urlset>\n"
open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
print("built", len(PAGES), "pages")
