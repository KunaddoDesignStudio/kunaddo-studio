import html, json, os, re, shutil, urllib.parse, datetime
from data import PROJECTS, SERVICES, IMG, FAQ, CONCEPT, PACKAGES, ADDONS, REDESIGN_FROM, WHATSAPP

SITE = "https://kunaddo-studio.pages.dev"
CAL = "https://calendly.com/contact-kunaddotech/30min"
UPWORK = "https://www.upwork.com/freelancers/~018074065a6fd9776b"
EMAIL = "contact.kunaddotech@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/jeremiah-alagbe-1a8b45210"
TODAY = datetime.date.today().isoformat()
import hashlib
BUILD = hashlib.md5((open("site/assets/style.css","rb").read()+open("site/assets/main.js","rb").read())).hexdigest()[:8]
OUT = "dist"
SELF_FONTS = os.path.exists("site/assets/fonts/space-grotesk.woff2") and os.path.exists("site/assets/fonts/manrope.woff2")
FONT_LINKS = ('<link rel="preload" href="/assets/fonts/space-grotesk.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>'
              if SELF_FONTS else '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">')
e = html.escape

MARK = '''<svg viewBox="0 0 40 40" aria-hidden="true"><path class="mk-a" d="M3 4 L13 9 L13 15 L8.5 18 L8.5 22 L13 25 L13 31 L3 36 Z" fill="#8a7d4c"/><path class="mk-b" d="M37 3 L37 11.5 L24.5 20 L37 28.5 L37 37 L16 22.6 L16 17.4 Z" fill="#4B5320"/></svg>'''
LOGO_SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="24" fill="#303821"/><path d="M18 20 L42 32 L42 44 L32 50 L32 54 L42 60 L42 72 L18 84 Z" fill="#b3a46c"/><path d="M84 16 L84 34 L58 52 L84 70 L84 88 L48 58 L48 46 Z" fill="#d9e5b8"/></svg>'''

ICONS = {
 "layout": '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 9h18M9 9v11"/>',
 "workflow": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h4a3 3 0 0 1 3 3V14"/>',
 "cart": '<circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2.5 3.5h2.6l2.4 11.2a1.6 1.6 0 0 0 1.6 1.3h8.6a1.6 1.6 0 0 0 1.6-1.2l1.7-6.8H6.2"/>',
 "chart": '<path d="M3 20h18"/><path d="M6 16l4.5-5 3.5 3 5.5-7"/><path d="M15 7h4.5v4.5"/>',
 "chat": '<path d="M20 14.5a2.5 2.5 0 0 1-2.5 2.5H9l-5 4V6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5z"/><path d="M8 9.5h8M8 13h5"/>',
 "pen": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
 "check-phone": '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M9.5 12l2 2 3.5-4"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 6.5l8.5 6.5 8.5-6.5"/>',
 "calendar": '<rect x="3" y="4.5" width="18" height="16" rx="2.5"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/><path d="M8 13.5h2M14 13.5h2M8 17h2"/>',
 "linkedin": '<rect x="3" y="3" width="18" height="18" rx="3.5"/><path d="M8 10.5V17M8 7.2v.1M12 17v-3.6a2.4 2.4 0 0 1 4.8 0V17M12 10.5V17"/>',
 "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8.5 7V5.5A1.5 1.5 0 0 1 10 4h4a1.5 1.5 0 0 1 1.5 1.5V7M3 12.5h18"/>',
 "tag": '<path d="M3 12V4.5A1.5 1.5 0 0 1 4.5 3H12l9 9-9 9z"/><circle cx="7.8" cy="7.8" r="1.3"/>',
 "layers": '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
 "monitor": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8.5 20h7M12 16v4"/>',
 "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.8 1.8-1.7 0-1.3-1-1.6-1-2.6 0-.9.8-1.5 1.8-1.5H17a4 4 0 0 0 4-4C21 6.6 17 3 12 3z"/><circle cx="7.5" cy="11" r="1.1"/><circle cx="10" cy="7" r="1.1"/><circle cx="15" cy="7.5" r="1.1"/>',
 "search": '<circle cx="11" cy="11" r="7"/><path d="M20.5 20.5L16 16"/>',
 "zap": '<path d="M13 2.5L4 14h7l-1 7.5L19 10h-7z"/>',
 "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
 "plug": '<path d="M9 2.5v5M15 2.5v5M6.5 7.5h11V11a5.5 5.5 0 0 1-11 0z"/><path d="M12 16.5v5"/>',
 "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.3l2.6 2.6L16 9.5"/>',
 "award": '<circle cx="12" cy="9" r="6"/><path d="M8.5 13.8L7 21.5l5-2.7 5 2.7-1.5-7.7"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.8 3.8 5.8 3.8 9S14.6 18.2 12 21c-2.6-2.8-3.8-5.8-3.8-9S9.4 5.8 12 3z"/>',
 "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "sparkle": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
 "whatsapp": '<path d="M4 20l1.3-3.9A8 8 0 1 1 8 18.7z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1.2-1.4-1.9-1-1 .9c-1-.4-1.9-1.3-2.3-2.3l.9-1-1-1.9z"/>',
 "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 "lightbulb": '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.7.5 1 1.2 1 2.1h5c0-.9.3-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 "tool": '<path d="M14.5 6.5a4 4 0 0 0-5.3 5.3L4 17l3 3 5.2-5.2a4 4 0 0 0 5.3-5.3l-2.4 2.4-2.6-.6-.6-2.6z"/>',
 "up": '<path d="M12 19V5M6 11l6-6 6 6"/>',
 "external": '<path d="M14 4h6v6M20 4l-9 9"/><path d="M18 14v4.5A1.5 1.5 0 0 1 16.5 20h-11A1.5 1.5 0 0 1 4 18.5v-11A1.5 1.5 0 0 1 5.5 6H10"/>',
}
def ic(name, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

def wa(msg="Hi Jeremiah, I would like to talk about a website project."):
    return "https://wa.me/" + WHATSAPP + "?text=" + urllib.parse.quote(msg) if WHATSAPP else ""

HEADSHOT = "/assets/jeremiah-headshot.webp"
PORTRAIT = "/assets/jeremiah-portrait.webp"

def brand(sub="Design Studio"):
    return f'<span class="brand">{MARK}<span class="wm"><b>kunaddo</b><small>{sub}</small></span></span>'

def shot(url):
    return "https://s0.wp.com/mshots/v1/" + urllib.parse.quote(url, safe="") + "?vpw=1600&vph=1000&w=1600&h=1000"

def thumb(p, cls="", eager=False):
    alt = e(p["title"]) + " website design by Kunaddo Design Studio"
    lz = ' fetchpriority="high"' if eager else ' loading="lazy"'
    if p.get("live"):
        s = shot(p["live"])
        return f'<img src="{s}" data-shot="{s}" data-accent="{p["accent"]}" alt="{alt}" width="1600" height="1000"{lz} decoding="async" class="shot {cls}">'
    if p.get("img"):
        return f'<span class="pageview" style="--c:{p["accent"]}"><span class="device"><img src="{p["img"]}" alt="{alt}"{lz} decoding="async"></span></span>'
    return f'<span class="ph" style="--c:{p["accent"]}">{e(p["title"])}</span>'

def trim(s, n=158):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n-1].rsplit(" ", 1)[0].rstrip(",.;:") + "."

def url(path):
    return SITE + "/" + path

# ---------- structured data ----------
KNOWS = ["Squarespace website design", "Squarespace 7.1", "Web design", "Front-end development", "Responsive web design", "UI/UX design", "Website redesign", "Landing pages", "Ecommerce website design", "Search engine optimization", "Answer Engine Optimization", "Generative Engine Optimization", "Business process automation", "Make", "Zapier", "n8n", "Acuity Scheduling"]
PERSON_ID = url("about/#jeremiah")
STUDIO_ID = url("#studio")
PERSON = {"@type": "Person", "@id": PERSON_ID, "name": "Jeremiah Alagbe", "jobTitle": "Founder & Digital Growth Strategist",
          "description": "Web designer, front-end developer and digital growth strategist based in Lagos, Nigeria, and founder of Kunaddo Design Studio.",
          "worksFor": {"@id": STUDIO_ID}, "url": url("about/"), "image": url("assets/jeremiah-headshot.jpg"),
          "address": {"@type": "PostalAddress", "addressLocality": "Lagos", "addressCountry": "NG"},
          "sameAs": [LINKEDIN, UPWORK], "knowsAbout": KNOWS}
STUDIO = {"@type": ["ProfessionalService", "Organization"], "@id": STUDIO_ID, "name": "Kunaddo Design Studio", "alternateName": "KUNADDO Design Studio",
          "url": url(""), "logo": url("assets/logo.svg"), "image": url("assets/og.png"),
          "description": "Kunaddo Design Studio designs Squarespace websites, landing pages, redesigns and ecommerce experiences, and connects them to business tools with Make, Zapier and n8n.",
          "founder": {"@id": PERSON_ID}, "email": EMAIL, "areaServed": "Worldwide",
          "address": {"@type": "PostalAddress", "addressLocality": "Lagos", "addressCountry": "NG"},
          "sameAs": [LINKEDIN, UPWORK], "knowsAbout": KNOWS,
          "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "description": d}} for n, d in [
              ("Squarespace website design", "Squarespace websites, landing pages and redesigns shaped around your brand and offer."),
              ("Business automation", "Make, Zapier and n8n workflows connecting forms, bookings and customer records."),
              ("Ecommerce website design", "Collections, product pages and purchase journeys that are easy to browse."),
              ("SEO and website maintenance", "On-page SEO, AEO and GEO foundations, mobile fixes and ongoing maintenance.")]]}
WEBSITE = {"@type": "WebSite", "@id": url("#website"), "url": url(""), "name": "Kunaddo Design Studio", "publisher": {"@id": STUDIO_ID}, "inLanguage": "en"}

def ld(*nodes):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(nodes)}, ensure_ascii=False) + '</script>'

def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

# ---------- page chrome ----------
def head(title, desc, path, image=None, graph="", ogtype="website", noindex=False):
    image = image or url("assets/og.png")
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    return f'''<!doctype html><html lang="en" class="no-js"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{url(path)}"><meta name="author" content="Jeremiah Alagbe">
<meta property="og:site_name" content="Kunaddo Design Studio"><meta property="og:locale" content="en_US"><meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url(path)}"><meta property="og:image" content="{e(image)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(image)}">
<meta name="theme-color" content="#ffffff"><meta name="geo.region" content="NG-LA"><meta name="geo.placename" content="Lagos, Nigeria">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/og.png">
{FONT_LINKS}
<link rel="preconnect" href="https://images.unsplash.com"><link rel="preconnect" href="https://s0.wp.com">
<link rel="stylesheet" href="/assets/style.css?v={BUILD}">
<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM summary">
<script>document.documentElement.classList.replace('no-js','js');try{{var t=localStorage.getItem('kds-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{graph}
</head>'''

NAV = [("work", "Work"), ("services", "Services"), ("pricing", "Pricing"), ("/about/", "About"), ("faq", "FAQ"), ("contact", "Contact")]

def nav(home=True, current=None):
    pre = "#" if home else "/#"
    def href(k): return k if k.startswith("/") else pre + k
    cur = ' aria-current="page"'
    li = "".join(f'<li><a href="{href(k)}"{cur if current == k else ""}>{t}</a></li>' for k, t in NAV)
    mm = "".join(f'<li><a href="{href(k)}"><small>0{i+1}</small>{t}</a></li>' for i, (k, t) in enumerate(NAV))
    logo = "#top" if home else "/"
    book = pre + "book"
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><span class="scroll-prog" aria-hidden="true"></span><div class="wrap">
<a href="{logo}" class="brand-link" aria-label="Kunaddo Design Studio home">{brand()}</a>
<nav class="main-nav" aria-label="Main"><ul>{li}</ul></nav>
<div class="header-tools">
<button class="theme-switch" id="themeBtn" type="button" role="switch" aria-checked="false" aria-label="Green mode" title="Switch between white and green"></button>
<a class="btn btn-sm" href="{book}">{ic("calendar")}Book a call</a>
<button class="burger" id="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobileMenu"><span></span></button>
</div></div></header>
<div class="mobile-menu" id="mobileMenu" role="dialog" aria-modal="true" aria-label="Site menu">
<nav aria-label="Mobile"><ul>{mm}</ul></nav>
<div class="mm-foot"><a class="btn btn-light btn-block" href="{book}">{ic("calendar")}Book a discovery call</a>
<div class="mm-links">{(f'<a href="{wa()}" target="_blank" rel="noopener">{ic("whatsapp")}WhatsApp' + "</a>") if WHATSAPP else ""}<a href="mailto:{EMAIL}">{ic("mail")}{EMAIL}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">{ic("linkedin")}LinkedIn</a></div></div>
</div>'''

def footer(home=True):
    pre = "#" if home else "/#"
    return f'''<footer class="site-footer"><div class="wrap">
<div class="f-cta"><h2>Let’s build something <em>meaningful.</em></h2>
<div class="btn-row stack-sm"><a class="btn btn-light" href="{CAL}" target="_blank" rel="noopener">{ic("calendar")}Book a discovery call</a><a class="btn btn-outline-light" href="mailto:{EMAIL}">{ic("mail")}Email me</a>{(f'<a class="btn btn-outline-light" href="{wa()}" target="_blank" rel="noopener">{ic("whatsapp")}WhatsApp' + "</a>") if WHATSAPP else ""}</div></div>
<div class="f-cols">
<div class="about-f">{brand()}<p>Squarespace websites with personality, and the systems behind them. Founded by Jeremiah Alagbe in Lagos, Nigeria.</p></div>
<div><h3>Explore</h3><ul><li><a href="{pre}work">Work</a></li><li><a href="{pre}services">Services</a></li><li><a href="/about/">About</a></li><li><a href="{pre}process">Process</a></li><li><a href="{pre}faq">FAQ</a></li></ul></div>
<div><h3>Connect</h3><ul>{(f'<li><a href="{wa()}" target="_blank" rel="noopener">{ic("whatsapp")}WhatsApp</a></li>') if WHATSAPP else ""}<li><a href="{LINKEDIN}" target="_blank" rel="noopener">{ic("linkedin")}LinkedIn</a></li><li><a href="{UPWORK}" target="_blank" rel="noopener">{ic("briefcase")}Upwork</a></li><li><a href="mailto:{EMAIL}">{ic("mail")}Email</a></li><li><a href="{CAL}" target="_blank" rel="noopener">{ic("calendar")}Book a call</a></li></ul></div>
<div><h3>Studio</h3><ul><li><a href="{pre}contact">Start a project</a></li><li><a href="{pre}book">Booking calendar</a></li><li><a href="/privacy/">Privacy</a></li></ul></div>
</div>
<div class="f-word" aria-hidden="true"><span>kunaddo</span></div>
<div class="f-legal"><span>© <span data-year>2026</span> Kunaddo Design Studio · Jeremiah Alagbe · Lagos, Nigeria</span><span>Portfolio projects are concepts created for client briefs, not commissioned work.</span></div>
</div></footer>
<div class="action-bar" id="actionBar" aria-label="Quick actions"><a class="btn" href="{pre}book">{ic("calendar")}Book a call</a>{(f'<a class="wa-sm" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic("whatsapp")}' + "</a>") if WHATSAPP else ""}<button class="totop-sm" type="button" data-top aria-label="Back to top">{ic("up")}</button></div>
{(f'<a class="wa-float" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic("whatsapp")}<span>Chat on WhatsApp</span>' + "</a>") if WHATSAPP else ""}<button class="totop" type="button" data-top aria-label="Back to top"><svg class="ring" viewBox="0 0 56 56" aria-hidden="true"><circle class="tr" cx="28" cy="28" r="25"/><circle class="bar" cx="28" cy="28" r="25"/></svg>{ic("up")}</button>
<div class="cursor-bubble" aria-hidden="true">View case study</div><div class="cur-dot" aria-hidden="true"></div><div class="cur-ring" aria-hidden="true"></div>
<script src="/assets/main.js?v={BUILD}" defer></script></body></html>'''

def card(p, i=None, eager=False):
    low = lambda s: e(s.lower())
    live = '<span class="live"><i></i>Live</span>' if p["live"] else ""
    return f'''<a class="pcard" href="/work/{p["slug"]}/" data-ind="{e(p["industry"])}" data-indl="{low(p["industry"])}" data-title="{low(p["title"])}" data-svc="{low(p["services"])}" data-sum="{low(p["summary"])}">
<div class="media"><span class="tag">{e(p["industry"])}</span>{live}{thumb(p, eager=eager)}</div>
<div class="meta"><h3>{e(p["title"])}</h3><p>{e(p["summary"])}</p><span class="go">View case study</span></div></a>'''

# ---------- related work algorithm ----------
def words(s):
    return set(w for w in re.findall(r"[a-z]+", s.lower()) if len(w) > 3)
def related(p, k=3):
    base_tags, base_svc, base_words = set(p.get("tags", [])), words(p["services"]), words(p["title"] + " " + p["summary"])
    scored = []
    for q in PROJECTS:
        if q is p: continue
        s = 0.0
        if q["industry"] == p["industry"]: s += 4
        s += 1.5 * len(base_tags & set(q.get("tags", [])))
        s += 1.0 * len(base_svc & words(q["services"]))
        s += 0.5 * len(base_words & words(q["title"] + " " + q["summary"]))
        if q.get("live"): s += 0.5
        scored.append((s, q))
    scored.sort(key=lambda t: -t[0])
    return [q for _, q in scored[:k]]

def frame(p, eager=False, label=None):
    shown = (p["live"] or "design concept").replace("https://", "").rstrip("/")
    return f'<div class="frame"><div class="frame-bar" aria-hidden="true"><i></i><i></i><i></i><span>{e(label or shown)}</span></div><div class="frame-view">{thumb(p, eager=eager)}</div></div>'


def studio(steps):
    btns = "".join(f'<button class="st-step" type="button" role="tab" id="st-t{i}" aria-controls="st-p{i}" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}"><span class="st-n">0{i+1}</span><span class="st-tx"><b>{t}</b><span class="st-d">{d}</span></span><span class="st-bar"><i></i></span></button>' for i, (t, d, _, _) in enumerate(steps))
    p0 = """<div class="brief"><div class="brief-h"><span class="dotx"></span><span class="dotx"></span><span class="dotx"></span><b>Project brief</b></div>
<p class="bub them">We get visitors, but not enough booking enquiries.</p>
<p class="bub me">Who are your best customers, and what do they ask first?</p>
<p class="bub them">Busy parents. Price and availability, always.</p>
<p class="bub me">Then the homepage leads with both, and booking is one tap away.</p>
<span class="goal">Goal · a clearer path to booking</span></div>"""
    p1 = """<svg class="wire" viewBox="0 0 400 260" role="img" aria-label="Wireframe of a homepage being sketched">
<rect class="d" x="10" y="10" width="380" height="240" rx="12"/>
<rect class="d" x="26" y="24" width="60" height="12" rx="6"/><rect class="d" x="250" y="24" width="40" height="12" rx="6"/><rect class="d" x="298" y="24" width="40" height="12" rx="6"/><rect class="d f" x="346" y="22" width="30" height="16" rx="8"/>
<rect class="d" x="26" y="58" width="200" height="22" rx="6"/><rect class="d" x="26" y="86" width="160" height="22" rx="6"/>
<rect class="d" x="26" y="118" width="190" height="8" rx="4"/><rect class="d" x="26" y="132" width="150" height="8" rx="4"/>
<rect class="d f" x="26" y="152" width="84" height="22" rx="11"/>
<rect class="d img" x="240" y="56" width="136" height="118" rx="10"/><path class="d" d="M250 160 L290 118 L318 146 L338 128 L366 160"/><circle class="d" cx="270" cy="84" r="9"/>
<rect class="d" x="26" y="190" width="108" height="48" rx="8"/><rect class="d" x="146" y="190" width="108" height="48" rx="8"/><rect class="d" x="266" y="190" width="110" height="48" rx="8"/>
</svg>
<div class="swatches"><span style="--c:#4B5320"></span><span style="--c:#303821"></span><span style="--c:#657037"></span><span style="--c:#E2E8D3"></span><span style="--c:#FFFFFF"></span><em>Space Grotesk · Manrope</em></div>"""
    lines = [('<span class="tg">&lt;section</span> <span class="at">class</span>=<span class="st">"hero"</span><span class="tg">&gt;</span>', 0),
             ('<span class="tg">&lt;h1&gt;</span>Book your visit<span class="tg">&lt;/h1&gt;</span>', 1),
             ('<span class="tg">&lt;a</span> <span class="at">class</span>=<span class="st">"btn"</span> <span class="at">href</span>=<span class="st">"#book"</span><span class="tg">&gt;</span>Book<span class="tg">&lt;/a&gt;</span>', 1),
             ('<span class="tg">&lt;/section&gt;</span>', 0),
             ('<span class="se">.hero</span> { <span class="pr">display</span>: grid; <span class="pr">gap</span>: 24px; }', 0),
             ('<span class="se">.btn</span> { <span class="pr">background</span>: <span class="st">#4B5320</span>; }', 0)]
    code = "".join(f'<span class="ln" style="--n:{i};--ind:{ind}"><em>{i+1}</em><span class="tx">{l}</span></span>' for i, (l, ind) in enumerate(lines))
    p2 = f"""<div class="editor"><div class="ed-bar"><span class="dotx"></span><span class="dotx"></span><span class="dotx"></span><b>index.html</b></div><pre class="code">{code}<span class="caret"></span></pre></div>
<div class="pipes"><span class="pp">Form</span><span class="wire-dot"></span><span class="pp">Make</span><span class="wire-dot"></span><span class="pp">CRM</span><span class="wire-dot"></span><span class="pp">Inbox</span></div>"""
    p3 = """<div class="devices"><div class="dev phone"><span class="scr"></span><span class="ok">360px</span></div><div class="dev tablet"><span class="scr"></span><span class="ok">768px</span></div><div class="dev laptop"><span class="scr"></span><span class="ok">1440px</span></div></div>
<ul class="checks"><li>Layouts hold on phone, tablet and desktop</li><li>Forms and bookings tested end to end</li><li>A short guide so you can edit with confidence</li></ul>"""
    panes = "".join(f'<div class="st-pane{" on" if i == 0 else ""}" role="tabpanel" id="st-p{i}" aria-labelledby="st-t{i}" data-i="{i}">{p}</div>' for i, p in enumerate([p0, p1, p2, p3]))
    return f'<div class="studio" id="studio"><div class="st-steps" role="tablist" aria-label="How a project runs">{btns}</div><div class="st-stage"><div class="st-glow" aria-hidden="true"></div>{panes}</div></div>'


def start_section():
    cards = [("compass", "You already have a brand", "Logo, colours, maybe photos. I build the website around what you already have, so it feels like you from day one."),
             ("lightbulb", "You have a few ideas", "A couple of sites you like, a rough list of pages, some notes. We shape them into a clear direction together."),
             ("sparkle", "You are starting from zero", "No problem at all. I suggest a direction, the pages you actually need and a simple plan to launch.")]
    c = "".join(f'<article class="st-card" data-reveal><span class="ico">{ic(i)}</span><h3>{t}</h3><p>{d}</p></article>' for i, t, d in cards)
    return f"""<section class="section" id="start" aria-labelledby="start-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">04</span>Starting point</span><h2 class="h2" data-split id="start-h" style="margin-top:14px">Not sure exactly what you want? That’s fine.</h2></div>
<p>Most good projects start with a half-formed idea. Wherever you are, there is a sensible first step, and I will help you choose which pages are worth building.</p></div>
<div class="st-cards">{c}</div>
<div class="st-cta" data-reveal><p><b>Tell me where you are.</b> I will reply with a suggested direction and a clear quote, no pressure.</p><a class="btn" href="#contact">{ic("chat")}Start the conversation</a></div>
</div></section>"""

def pricing_section():
    pk = ""
    for p in PACKAGES:
        pop = p.get("popular")
        items = "".join(f'<li>{ic("check")}<span>{e(x)}</span></li>' for x in p["items"])
        pk += f"""<label class="pkg{' pop' if pop else ''}" data-reveal><input type="radio" name="pkg" value="{p['key']}" data-price="{p['price']}" data-name="{e(p['name'])} ({e(p['pages'])})"{' checked' if pop else ''}>
<span class="pkg-in">{'<span class="pkg-badge">Most chosen</span>' if pop else ''}<span class="pkg-top"><b class="pkg-name">{e(p['name'])}</b><span class="pkg-pages">{e(p['pages'])}</span></span>
<span class="pkg-price"><small>from</small><b>${p['price']}</b></span><span class="pkg-best">{e(p['best'])}</span><ul class="pkg-list">{items}</ul>
<span class="pkg-pick"><i></i><span class="t-off">Choose {e(p['name'])}</span><span class="t-on">Selected</span></span></span></label>"""
    ad = "".join(f"""<label class="addon"><input type="checkbox" name="addon" value="{k}" data-price="{pr}" data-unit="{u}" data-name="{e(n)}"><span class="ad-in"><span class="ad-box">{ic("check")}</span><span class="ad-tx"><b>{e(n)}</b><small>{e(d)}</small></span><span class="ad-pr">${pr}<em>{e(u)}</em></span></span></label>""" for k, n, pr, u, d in ADDONS)
    return f"""<section class="section soft" id="pricing" aria-labelledby="pricing-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">06</span>Investment</span><h2 class="h2" data-split id="pricing-h" style="margin-top:14px">Clear pricing. No surprises.</h2></div>
<p>Pick the package that fits, add what you need, and see your starting estimate straight away. Every project gets a written quote before any work begins.</p></div>
<div class="pkgs" role="radiogroup" aria-label="Website packages">{pk}</div>
<div class="redesign" data-reveal><span class="ico">{ic("pen")}</span><div><b>Already have a website?</b><p>Redesigns start from ${REDESIGN_FROM}. I keep what works, fix what doesn’t, and move your content across.</p></div><a class="btn btn-ghost" href="#contact" data-subject="Website redesign">Ask about a redesign</a></div>
<div class="est">
<div class="est-addons"><h3 class="est-h">Add what you need</h3><div class="addons">{ad}</div>
<ul class="incl"><li>{ic("check-phone")}Every package is mobile-first and responsive</li><li>{ic("search")}On-page SEO foundations included (rankings can’t be guaranteed by anyone)</li><li>{ic("layers")}Squarespace plan and domain fees are paid directly by you, so you own everything</li></ul></div>
<aside class="est-sum" aria-live="polite"><span class="eyebrow" style="color:var(--sage)">Your estimate</span>
<div class="est-total"><small>from</small><b id="estTotal">$500</b></div><p class="est-monthly" id="estMonthly" hidden></p>
<ul class="est-lines" id="estLines"></ul>
<div class="terms"><b>{ic("layers")}Milestone payments</b><p>Paid in 3 to 4 milestones agreed before we start: a deposit to begin, then payments tied to design approval, build and launch. You only pay as the work moves forward.</p></div>
<button class="btn btn-light btn-block" type="button" id="estSend">{ic("mail")}Get this quote</button>
<p class="est-note">Starting estimate in USD. Your final quote depends on content, features and integrations.</p></aside>
</div>
</div></section>"""

def why_section():
    v = [("chat", "Talk to the person building it", "No account managers or middlemen. You speak directly with me from the first call to launch day."),
         ("tool", "No technical headaches", "Domain, hosting, email records, forms and bookings. I handle the setup and explain it simply."),
         ("layout", "Built around your business", "No copy-paste templates. The structure follows your services, your customers and what you want them to do."),
         ("clock", "Quick, clear communication", "Replies within one working day, with progress you can see at every milestone."),
         ("heart", "Here after launch", "Edits, fixes and new pages when you need them, with an optional monthly care plan.")]
    c = "".join(f'<article class="why-card" data-reveal><span class="n">0{i+1}</span><span class="ico">{ic(icn)}</span><h3>{t}</h3><p>{d}</p></article>' for i, (icn, t, d) in enumerate(v))
    return f"""<section class="section dark grow why" aria-labelledby="why-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">07</span>Why work together</span><h2 class="h2" data-split id="why-h" style="margin-top:14px">One designer. Full attention.</h2></div>
<p>Small studio, big care. Here is what working with Kunaddo actually feels like.</p></div>
<div class="why-grid">{c}</div>
</div></section>"""

# ---------- home ----------
SHOWCASE = ["kunaddo-stays", "the-inheritance-files", "fieldspan", "rooted-nourish-holistic-nutrition"]
FEATURED = ["najd-family-partners", "maison-luxury-lifestyle", "automotive-dealership-website", "therapist-practice-referral-website"]
MOBILE_LIMIT = 9

def _home():
    by = {p["slug"]: p for p in PROJECTS}
    ordered = list(reversed(PROJECTS))  # newest first
    inds = {}
    for p in PROJECTS: inds[p["industry"]] = inds.get(p["industry"], 0) + 1
    chips = f'<button class="chip" type="button" data-ind="all" aria-pressed="true">All <sup>{len(PROJECTS)}</sup></button>' + "".join(
        f'<button class="chip" type="button" data-ind="{e(k)}" aria-pressed="false">{e(k)} <sup>{v}</sup></button>' for k, v in sorted(inds.items()))
    cards = "".join(card(p) for p in ordered)
    sc = [by[s] for s in SHOWCASE if s in by]
    slides = "".join(f'<div class="sc-slide{" on" if i == 0 else ""}" data-i="{i}" data-href="/work/{p["slug"]}/" data-title="{e(p["title"])}" data-ind="{e(p["industry"])}" data-url="{e((p["live"] or "").replace("https://", "").rstrip("/"))}">{thumb(p, eager=(i == 0))}</div>' for i, p in enumerate(sc))
    tabs = "".join(f'<button class="sc-tab" type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-i="{i}">{e(p["title"])}<span class="bar"></span></button>' for i, p in enumerate(sc))
    feat = "".join(card(by[s]) for s in FEATURED if s in by)
    svc_icons = ["layout", "workflow", "cart", "chart"]
    svcs = "".join(f'''<article class="svc" data-reveal><figure><img src="{img}" alt="{e(alt)}" loading="lazy" width="900" height="600"></figure>
<div class="body"><div class="top"><span class="n">0{i+1}</span>{ic(svc_icons[i])}</div><h3 class="h3">{e(t)}</h3><p>{e(d)}</p><span class="tools">{e(tag)}</span></div></article>''' for i, (t, d, tag, img, alt) in enumerate(SERVICES))
    steps = [("Understand", "We talk through your business, audience, goals and existing tools.", IMG["understand"], "chat"),
             ("Shape", "I map the structure and create a visual direction around your content.", IMG["shape"], "pen"),
             ("Build & connect", "The design becomes a responsive website with the agreed integrations.", IMG["build"], "code"),
             ("Test & hand over", "We check the experience on every device, refine the details and prepare you to manage it.", IMG["test"], "check-phone")]
    STUDIO_HTML = studio(steps)
    pc = "".join(f'<article class="step-card" data-reveal><figure><img src="{im[0]}" alt="{e(im[1])}" loading="lazy" width="1400" height="900"></figure><div class="body"><span class="n">{ic(icn)}Step 0{i+1}</span><h3>{t}</h3><p>{d}</p></div></article>' for i, (t, d, im, icn) in enumerate(steps))
    def wtile(p): return f'<a class="wt" href="/work/{p["slug"]}/" tabindex="-1"><span class="wt-im">{thumb(p)}</span><span class="wt-t">{e(p["title"])}</span></a>'
    half = (len(ordered) + 1) // 2
    WALL1 = "".join(wtile(p) for p in ordered[:half])
    WALL2 = "".join(wtile(p) for p in ordered[half:])
    WA_BTN = (f'<a class="btn btn-outline-light" href="{wa()}" target="_blank" rel="noopener">{ic("whatsapp")}WhatsApp me</a>' if WHATSAPP else "")
    WIN_SLIDES = "".join(f'<div class="mh-slide{" on" if i == 0 else ""}">{thumb(by[s])}</div>' for i, s in enumerate(["the-inheritance-files", "kunaddo-stays", "najd-family-partners", "fieldspan"]) if s in by)
    START_HTML = start_section()
    PRICING_HTML = pricing_section()
    WHY_HTML = why_section()
    TICK = "".join(f'<span>{t}</span><i></i>' for t in ["Squarespace 7.1", "UI/UX design", "HTML", "CSS", "JavaScript", "Responsive design", "Ecommerce", "SEO, AEO & GEO", "Make", "Zapier", "n8n", "Acuity Scheduling", "Booking journeys", "Landing pages"])
    faq = "".join(f'<details name="faq"><summary><span class="qn">{i+1:02d}</span><span class="t">{e(q)}</span><span class="pm" aria-hidden="true"></span></summary><div class="a">' + "".join(f"<p>{e(x)}</p>" for x in a.split("\n\n")) + '</div></details>' for i, (q, a) in enumerate(FAQ))
    faqld = {"@type": "FAQPage", "@id": url("#faq"), "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a.replace("\n\n", " ")}} for q, a in FAQ]}
    itemlist = {"@type": "ItemList", "name": "Kunaddo Design Studio portfolio", "itemListElement": [{"@type": "ListItem", "position": i+1, "url": url(f"work/{p['slug']}/"), "name": p["title"]} for i, p in enumerate(ordered)]}
    webpage = {"@type": "WebPage", "@id": url("#webpage"), "url": url(""), "name": "Kunaddo Design Studio | Squarespace Web Design & Automation in Lagos, Nigeria", "isPartOf": {"@id": url("#website")}, "about": {"@id": STUDIO_ID}, "primaryImageOfPage": url("assets/og.png"), "dateModified": TODAY}
    title = "Kunaddo Design Studio | Squarespace Web Design & Automation"
    desc = f"Kunaddo Design Studio by Jeremiah Alagbe designs Squarespace websites, landing pages and ecommerce, with SEO and Make, Zapier and n8n automation. Lagos, Nigeria. {len(PROJECTS)} projects."
    graph = ld(STUDIO, PERSON, WEBSITE, webpage, faqld, itemlist)
    helps = "".join(f'<label><input type="checkbox" name="help" value="{x}"><span>{x}</span></label>' for x in ["Website design", "Website redesign", "Ecommerce", "Automation", "SEO & maintenance", "Something else"])
    budgets = "".join(f'<label><input type="radio" name="budget" value="{x}" {"checked" if i == 0 else ""}><span>{x}</span></label>' for i, x in enumerate(["Let’s discuss", "Under $500", "$500 to $1,500", "$1,500 to $3,000", "$3,000+"]))
    return head(title, trim(desc), "", graph=graph) + f'''
<body>
<div class="intro" id="intro" aria-hidden="true"><div class="intro-in"><svg class="intro-mark" viewBox="0 0 40 40"><path d="M3 4 L13 9 L13 15 L8.5 18 L8.5 22 L13 25 L13 31 L3 36 Z"/><path d="M37 3 L37 11.5 L24.5 20 L37 28.5 L37 37 L16 22.6 L16 17.4 Z"/></svg>
<div class="intro-word">{"".join(f'<span style="--i:{i}">{ch}</span>' for i, ch in enumerate("kunaddo"))}</div><div class="intro-sub">Design Studio · Lagos</div><div class="intro-bar"><i></i></div></div></div>
{nav()}
<main id="main"><span id="top"></span>

<section class="mhero" id="mhero" aria-labelledby="mh-title">
<div class="mh-sticky">
<span class="status mh-status"><i></i>Available for new projects</span>
<h1 class="mh-title" id="mh-title"><span class="mh-pre">Good ideas deserve a</span> <span class="mh-mask" style="--mask:url('{IMG["build"][0]}')">Great</span> <span class="mh-post">website.</span></h1>
<div class="mh-meta" aria-hidden="true"><span>Squarespace design</span><i></i><span>Front-end development</span><i></i><span>Automation</span></div>
<div class="mh-cue" aria-hidden="true"><span>Scroll</span><i></i></div>
<div class="mh-win" id="mhWin">{WIN_SLIDES}<div class="mh-shade"></div>
<div class="mh-cap"><div><span class="eyebrow" style="color:var(--sage)">{len(PROJECTS)} websites · {len(inds)} industries</span><p>Squarespace websites with personality, and the systems behind them.</p></div>
<div class="btn-row stack-sm"><a class="btn btn-light" href="#work">{ic("layers")}See the work</a><a class="btn btn-outline-light" href="#book">{ic("calendar")}Book a call</a></div></div></div>
</div>
</section>

<section class="hero intro-sec"><span class="spot" aria-hidden="true"></span><div class="wrap hero-grid">
<div class="hero-copy">
<span class="eyebrow">Kunaddo Design Studio · Lagos, Nigeria</span>
<h2 class="display intro-h" data-split>Hi, I’m Jeremiah. I build websites that <em>work as hard</em> as you do.</h2>
<p class="roles" aria-label="Web designer, front-end developer, UX thinker and automation builder"><span class="r-pre">I’m a</span> <span class="typer" data-words="web designer|front-end developer|Squarespace specialist|UX thinker|automation builder" aria-hidden="true">web designer</span><span class="type-caret" aria-hidden="true"></span></p>
<p class="lead">I’m Jeremiah Alagbe, founder of Kunaddo Design Studio. I design Squarespace websites with personality and connect the systems behind them, so your business is easier to find, book and run.</p>
<div class="btn-row stack-sm"><a class="btn mag" href="#book">{ic("calendar")}Book a discovery call</a><a class="btn btn-ghost mag" href="#work">{ic("layers")}See the work</a></div>
</div>
<div class="showcase" id="showcase" aria-label="Featured website projects">
<div class="chip-float cf1" aria-hidden="true"><span class="dot"></span>Squarespace 7.1</div><div class="chip-float cf2" aria-hidden="true"><code>&lt;/&gt;</code>Custom code</div><div class="chip-float cf3" aria-hidden="true">{ic("check-phone")}Mobile first</div>
<div class="frame tilt"><span class="glare" aria-hidden="true"></span><div class="frame-bar" aria-hidden="true"><i></i><i></i><i></i><span id="scUrl">{e((sc[0]["live"] or "").replace("https://", "").rstrip("/"))}</span></div>
<a class="frame-view" id="scLink" href="/work/{sc[0]["slug"]}/" aria-label="Open the {e(sc[0]["title"])} case study">{slides}</a></div>
<div class="sc-caption"><div><b id="scTitle">{e(sc[0]["title"])}</b><div class="muted" id="scInd">{e(sc[0]["industry"])}</div></div><a class="tlink" id="scGo" href="/work/{sc[0]["slug"]}/">Case study</a></div>
<div class="sc-tabs" role="tablist" aria-label="Choose a project">{tabs}</div>
</div>
<div class="trust"><span>{ic("award")}Squarespace Circle Silver Partner</span><span>{ic("clock")}Replies within one working day</span><span>{ic("pin")}Lagos, Nigeria · working worldwide</span></div>
</div></section>

<div class="ticker" aria-hidden="true"><div class="ticker-track">{TICK}{TICK}</div></div>

<section class="section tight" id="featured" aria-labelledby="featured-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">01</span>Selected work</span><h2 class="h2" data-split id="featured-h" style="margin-top:14px">Different briefs. Distinct directions.</h2></div>
<p>Every project starts from a real client brief and ends as a website you can click through, with a case study covering the decisions behind it.</p></div>
<div class="featured">{feat}</div>
</div></section>

<section class="statement" aria-label="Studio statement"><div class="wrap">
<p class="stmt" data-words-light>I design websites that look the part, load fast on every phone, and quietly connect to the tools that run your business. <em>Every pixel has a job.</em></p>
<div class="stats"><div><b data-count="{len(PROJECTS)}">{len(PROJECTS)}</b><span>Concept projects built</span></div><div><b data-count="{len(inds)}">{len(inds)}</b><span>Industries explored</span></div><div><b data-count="3">3</b><span>Automation platforms</span></div><div><b data-count="4">4</b><span>Step process</span></div></div>
</div></section>

<section class="wall" aria-label="Wall of work"><div class="wall-row r1">{WALL1}{WALL1}</div><div class="wall-row r2">{WALL2}{WALL2}</div></section>

<section class="section soft" id="work" aria-labelledby="work-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">02</span>All projects</span><h2 class="h2" data-split id="work-h" style="margin-top:14px">The full collection.</h2></div>
<p>Filter by industry or search by service. Each case study covers the brief, design decisions, intended value and a live website link where one exists.</p></div>
<div class="toolbar"><div class="chips" role="group" aria-label="Filter by industry">{chips}</div>
<label class="search">{ic("search")}<span class="sr-only">Search projects</span><input id="q" type="search" placeholder="Search projects or services" autocomplete="off"></label></div>
<p class="count-line" aria-live="polite"><b id="cnt">{len(PROJECTS)}</b> projects across {len(inds)} industries · concept projects for client briefs, not commissioned work</p>
<div class="grid" id="grid" data-limit="{MOBILE_LIMIT}">{cards}</div>
<div class="empty" id="empty">No projects match that search. Try another word or industry.</div>
<div class="more-row"><button class="btn btn-ghost" type="button" id="showAll" hidden>Show all {len(PROJECTS)} projects</button></div>
</div></section>

<section class="section" id="services" aria-labelledby="services-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">03</span>What I do</span><h2 class="h2" data-split id="services-h" style="margin-top:14px">First impression to what happens next.</h2></div>
<p>Your website and your workflow should work together. Here is where I can help.</p></div>
<div class="svc-grid">{svcs}</div>
<div class="also" data-reveal><span class="also-h">Also handled for you</span><div class="also-list"><span>{ic("globe")}Domains & hosting</span><span>{ic("tool")}Monthly care plans</span><span>{ic("pin")}Google Business Profile</span><span>{ic("calendar")}Booking setup</span><span>{ic("workflow")}Automations</span></div></div>
</div></section>

{START_HTML}
<section class="section dark grow" aria-labelledby="flow-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">04</span>Behind the website</span><h2 class="h2" data-split id="flow-h" style="margin-top:14px">A better front door. A smarter back office.</h2></div>
<p>When a visitor gets in touch, the right tools pass the details along so nothing waits on manual copying.</p></div>
<div class="flow flow-anim"><span class="flow-line" aria-hidden="true"><span class="flow-dot"></span></span>
<div class="fstep" data-reveal><span class="step">01</span><div class="ico">{ic("chat")}</div><h3>A visitor gets in touch</h3><p>Your website collects the details that matter, in the order that makes sense.</p></div>
<div class="fstep" data-reveal><span class="step">02</span><div class="ico">{ic("plug")}</div><h3>The right tools connect</h3><p>Make, Zapier or n8n routes the details to your CRM, inbox or calendar.</p></div>
<div class="fstep" data-reveal><span class="step">03</span><div class="ico">{ic("bell")}</div><h3>You know what to do next</h3><p>A notification and follow-up task keep the conversation moving.</p></div>
</div>
<p class="flow-note">Illustrative workflow. Integrations are scoped and tested for each project.</p>
</div></section>

{PRICING_HTML}
{WHY_HTML}
<section class="section" id="about" aria-labelledby="about-h"><div class="wrap about">
<figure class="portrait" data-reveal><img src="{PORTRAIT}" alt="Jeremiah Alagbe, founder of Kunaddo Design Studio, smiling at his desk with a pen" loading="lazy" width="1024" height="1024">
<figcaption><span>{ic("pin")}Lagos, Nigeria</span><span>{ic("globe")}Working worldwide</span></figcaption></figure>
<div class="about-copy">
<span class="eyebrow"><span class="n">05</span>Founder & Digital Growth Strategist</span>
<h2 class="h2" data-split id="about-h">I’m Jeremiah. Your website partner.</h2>
<p>I’m a web designer, front-end developer and digital growth strategist based in Lekki, Lagos, Nigeria. I help entrepreneurs, startups and growing businesses create distinctive digital experiences that combine thoughtful design, practical functionality and business strategy.</p>
<p>Through KUNADDO Design Studio I specialise in Squarespace design and development, responsive UI/UX, redesigns, custom CSS, HTML and JavaScript, SEO, landing pages and ecommerce, and I use Make, Zapier and n8n to connect business systems.</p>
<div class="facts-row"><div class="fact"><b data-count="{len(PROJECTS)}">{len(PROJECTS)}</b><span>Concept projects</span></div><div class="fact"><b data-count="{len(inds)}">{len(inds)}</b><span>Industries explored</span></div><div class="fact"><b>4</b><span>Step process</span></div></div>
<div class="partner"><div class="badge">{ic("award")}</div><div><b>Squarespace Circle Silver Partner</b><small>Circle member · active since September 2026</small></div></div>
<div class="btn-row stack-sm"><a class="btn" href="/about/">{ic("user")}Read my full profile</a><a class="btn btn-ghost" href="{LINKEDIN}" target="_blank" rel="noopener">{ic("linkedin")}Connect on LinkedIn</a></div>
</div></div></section>

<section class="section sage" id="process" aria-labelledby="process-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">06</span>How we get there</span><h2 class="h2" data-split id="process-h" style="margin-top:14px">Clear steps. Room for good ideas.</h2></div>
<p>You will know what we are making, why it matters and what happens next.</p></div>
{STUDIO_HTML}
</div></section>

<section class="section" id="faq" aria-labelledby="faq-h"><div class="wrap faq-grid">
<div class="sec-head"><span class="eyebrow"><span class="n">07</span>A few things worth knowing</span><h2 class="h2" data-split id="faq-h">Before we get started.</h2>
<p>Every great website starts with a conversation. Here are answers to some common questions about my services, process, and what you can expect.</p></div>
<div><div class="faq">{faq}</div>
<div class="faq-cta"><div><b>Have a project in mind?</b><p>Let's talk about what you're building and how I can help bring it to life.</p></div><a class="btn" href="#book">{ic("calendar")}Book a discovery call</a></div></div>
</div></section>

<section class="section dark contact grow" id="contact" aria-labelledby="contact-h"><div class="mesh" aria-hidden="true"><i></i><i></i><i></i></div><div class="wrap contact-grid">
<div><span class="eyebrow"><span class="n">08</span>Your next chapter</span>
<h2 class="h2" data-split id="contact-h" style="margin-top:14px">Got an idea? Let’s make it happen.</h2>
<p class="lead" style="margin-top:18px">A new website. A better experience. One less thing to do manually. Tell me what you have in mind and I will reply within one working day.</p>
<span class="reply-badge"><i></i>Replies within one working day</span>
<a class="mail-link" href="mailto:{EMAIL}">{ic("mail")}{EMAIL}</a>
<div class="btn-row stack-sm"><a class="btn btn-light" href="#book">{ic("calendar")}Pick a time on the calendar</a>{WA_BTN}<a class="btn btn-outline-light" href="{LINKEDIN}" target="_blank" rel="noopener">{ic("linkedin")}LinkedIn</a></div></div>
<form class="form-card enq" name="enquiry" method="POST" novalidate>
<p hidden><label>Leave empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<div class="two"><div class="field"><label for="fn">Your name</label><input id="fn" name="name" required autocomplete="name"></div>
<div class="field"><label for="fe">Email address</label><input id="fe" name="email" type="email" required autocomplete="email" inputmode="email"></div></div>
<div class="two"><div class="field"><label for="fp">Phone or WhatsApp <span class="opt">(optional)</span></label><input id="fp" name="phone" type="tel" autocomplete="tel" inputmode="tel"></div>
<div class="field"><label for="fs">Subject</label><select id="fs" name="subject"><option>New website</option><option>Website redesign</option><option>Online store</option><option>Automation</option><option>Care plan or small fixes</option><option>Something else</option></select></div></div>
<fieldset class="fieldset"><legend>I need help with</legend><div class="pills">{helps}</div></fieldset>
<fieldset class="fieldset"><legend>Budget (USD)</legend><div class="pills">{budgets}</div></fieldset>
<div class="field"><label for="fm">A little about your project</label><textarea id="fm" name="message" required></textarea></div>
<div class="field"><label for="fw">Current website (optional)</label><input id="fw" name="website" type="url" inputmode="url" placeholder="https://"></div>
<label class="consent"><input type="checkbox" name="consent" required><span>I agree to be contacted about this enquiry. <a href="/privacy/">Privacy</a></span></label>
<button class="btn btn-block" type="submit">{ic("mail")}<span>Send my project enquiry</span></button>
<div class="formmsg" role="status" aria-live="polite"></div>
<div class="form-ok" hidden><div class="ok-ic">{ic("check")}</div><b>Message sent. Thank you!</b><p>Your enquiry is in. I will reply within one working day, usually sooner.</p><button class="btn btn-ghost" type="button" id="sendAnother">Send another message</button></div></form>
</div></section>

<section class="section" id="book" aria-labelledby="book-h"><div class="wrap">
<div class="sec-head split"><div><span class="eyebrow"><span class="n">09</span>Book a call</span><h2 class="h2" data-split id="book-h" style="margin-top:14px">Pick a day. Let’s talk.</h2></div>
<p>Choose a weekday to jump straight to that date, then pick a time that suits you. A free 30 minute discovery call about your website, workflow or idea. Times show in your own time zone.</p></div>
<div class="book-grid"><div class="mini" aria-label="Choose a date">
<div class="mini-head"><button class="icon-btn" type="button" id="calPrev" aria-label="Previous month">‹</button><b id="calMonth"></b><button class="icon-btn" type="button" id="calNext" aria-label="Next month">›</button></div>
<div class="mini-dow" aria-hidden="true"><span>Mo</span><span>Tu</span><span>We</span><span>Th</span><span>Fr</span><span>Sa</span><span>Su</span></div>
<div class="mini-days" id="calDays"></div>
<p class="mini-sel" id="calSel">Showing all available days</p>
<div class="btn-row"><a class="btn" href="{CAL}" target="_blank" rel="noopener" id="calOpen">{ic("calendar")}Open in Calendly</a></div></div>
<div class="cal" id="calEmbed" data-base="{CAL}"><div class="cal-ph">Loading the booking calendar…</div></div></div>
</div></section>
</main>
<script src="https://assets.calendly.com/assets/external/widget.js" async></script>
''' + footer()

def home():
    h = _home(); k = [0]
    def nx(m):
        k[0] += 1; return f'<span class="eyebrow"><span class="n">{k[0]:02d}</span>'
    return re.sub(r'<span class="eyebrow"><span class="n">\d+</span>', nx, h)

# ---------- case study page ----------
def case_page(i, p):
    nxt = PROJECTS[(i+1) % len(PROJECTS)]
    sl = p["slug"]
    path = f"work/{sl}/"
    secs = list(p["sections"]) + [("Call to Action", ["Looking for a website shaped around your business and audience? Kunaddo Design Studio can help define the structure, visual direction and integrations for your project. Book a free discovery call to talk it through."])]
    toc = "".join(f'<a href="#{sl}-c{j+1}">{j+1:02d} · {e(t)}</a>' for j, (t, _) in enumerate(secs))
    body = ""
    for j, (t, paras) in enumerate(secs):
        if paras and paras[0] == "__list__":
            inner = "<ul>" + "".join(f'<li>{ic("check")}<span>{e(x)}</span></li>' for x in paras[1:]) + "</ul>"
        else:
            inner = "".join(f"<p>{e(x)}</p>" for x in paras)
        body += f'<section class="chapter" id="{sl}-c{j+1}" data-reveal><span class="n">{j+1:02d}</span><h2>{e(t)}</h2>{inner}</section>'
    liveb = f'<a class="btn" href="{p["live"]}" target="_blank" rel="noopener">{ic("external")}Visit the live website</a>' if p["live"] else ''
    rel = related(p)
    relhtml = "".join(card(q) for q in rel)
    image = shot(p["live"]) if p["live"] else (p["img"] or url("assets/og.png"))
    title = f'{p["title"]} | {p["industry"]} Website Design'
    if len(title) > 62: title = f'{p["title"]} | Kunaddo Design Studio'
    if len(title) > 70: title = p["title"]
    desc = trim(p["summary"] + " Concept by Kunaddo Design Studio.")
    cw = {"@type": "CreativeWork", "@id": url(path + "#work"), "name": p["title"], "headline": p["title"], "description": p["summary"], "url": url(path),
          "image": image, "genre": p["industry"], "keywords": p["services"].replace(" · ", ", "), "creator": {"@id": PERSON_ID}, "publisher": {"@id": STUDIO_ID},
          "inLanguage": "en", "dateModified": TODAY, "isAccessibleForFree": True}
    if p["live"]: cw["sameAs"] = p["live"]
    page = {"@type": "WebPage", "@id": url(path), "url": url(path), "name": title, "description": desc, "isPartOf": {"@id": url("#website")}, "mainEntity": {"@id": url(path + "#work")}, "breadcrumb": {"@id": url(path + "#crumbs")}}
    bc = crumbs([("Home", url("")), ("Work", url("#work")), (p["title"], url(path))]); bc["@id"] = url(path + "#crumbs")
    graph = ld(STUDIO, PERSON, WEBSITE, page, cw, bc)
    shotwrap = (f'<a href="{p["live"]}" target="_blank" rel="noopener" aria-label="Open the live {e(p["title"])} website">' + frame(p, eager=True) + '</a>') if p["live"] else frame(p, eager=True)
    return head(title, desc, path, image=image, graph=graph, ogtype="article") + f'''
<body class="inner">
{nav(False)}
<main id="main"><article><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/#work">Work</a><span aria-hidden="true">/</span><span aria-current="page">{e(p["title"])}</span></nav>
<header class="page-hero">
<span class="eyebrow">{e(p["industry"])}</span>
<h1>{e(p["title"])}</h1><p class="lead">{e(p["summary"])}</p>
<div class="btn-row stack-sm">{liveb}<a class="btn btn-ghost" href="{CAL}" target="_blank" rel="noopener">{ic("calendar")}Book a discovery call</a></div>
<div class="facts"><div>{ic("briefcase")}<span>Project type</span><b>Concept for a client brief</b></div><div>{ic("tag")}<span>Industry</span><b>{e(p["industry"])}</b></div><div>{ic("code")}<span>Built with</span><b>{e(p["impl"])}</b></div><div>{ic("layers")}<span>Services</span><b>{e(p["services"])}</b></div></div>
</header>
<div class="case-shot">{shotwrap}</div>
<div class="case-body"><nav class="toc" aria-label="Case study sections">{toc}</nav><div>{body}
<p class="note">{CONCEPT}. Results, integrations and outcomes are described only where they are shown in the project.</p></div></div>
<section class="section tight" style="padding-top:0" aria-labelledby="rel-h"><div class="sec-head"><span class="eyebrow">Related work</span><h2 class="h2" data-split id="rel-h">More like this.</h2></div><div class="grid">{relhtml}</div></section>
</div>
<a class="next-proj" href="/work/{nxt["slug"]}/"><div class="wrap"><div><span class="eyebrow" style="color:var(--sage)">Next project</span><h2>{e(nxt["title"])}</h2><p style="opacity:.7;margin-top:10px">{e(nxt["industry"])}</p><span class="tlink">Open case study</span></div><div class="media">{thumb(nxt)}</div></div></a>
</article></main>
''' + footer(False)

# ---------- about page ----------
ABOUT_EXP = [
    ("Founder & Web Design Specialist", "KUNADDO Design Studio", "Lagos, Nigeria",
     "I lead website design, development, and digital experience projects for businesses across different industries.",
     ["Squarespace 7.1 website design, development, and customization.", "Responsive UI/UX design and mobile optimization.", "Custom CSS, HTML, and JavaScript development.", "Website redesign and landing page development.", "E-commerce website interfaces and customer journeys.", "On-page SEO, website structure, and performance improvements.", "Interactive website prototypes and design systems.", "Website maintenance and technical troubleshooting."],
     "My focus is on creating websites that balance visual creativity with ease of use, accessibility, and clear business objectives."),
    ("Website Design & Automation Specialist", "Pathfinder Automation Solutions", "Remote",
     "I combine website development with business automation to help organizations improve their digital operations.",
     ["Squarespace website development and customization.", "Website performance and technical optimization.", "Workflow automation using Make, Zapier, and n8n.", "Lead-capture and form integration workflows.", "Acuity Scheduling and online appointment systems.", "CRM integration planning and automation.", "Website maintenance and responsive design improvements."],
     "This work has strengthened my ability to approach digital projects from both a technical and business perspective."),
]
ABOUT_SKILLS = [
    ("Website Design & Development", "Squarespace 7.1, HTML5, CSS3, JavaScript, responsive web design, website redesign, landing pages, custom website functionality, front-end development, and website optimization."),
    ("UI/UX & Creative Design", "User interface design, user experience design, information architecture, mobile-first design, visual hierarchy, design systems, interactive components, and conversion-focused layouts."),
    ("SEO & Digital Visibility", "On-page SEO, technical SEO fundamentals, metadata optimization, search-friendly website architecture, Answer Engine Optimization (AEO), and Generative Engine Optimization (GEO)."),
    ("Automation & Integration", "Make, Zapier, n8n, Acuity Scheduling, lead-capture workflows, appointment automation, CRM integration planning, and business process automation."),
]
ABOUT_CERTS = ["Squarespace Website Design & Development", "Front-End Web Development", "Responsive Web Design", "UI/UX Design & Website Accessibility", "Search Engine Optimization (SEO)", "AI Search Visibility & AEO/GEO", "Business Workflow Automation", "E-commerce Website Design"]

def about_page():
    path = "about/"
    exp = "".join(f'''<article class="xp" data-reveal><div><span class="where">{ic("pin")}{e(where)}</span><h3>{e(role)}</h3><span class="org">{e(org)}</span></div>
<div class="body"><p>{e(intro)}</p><p class="label">Areas of responsibility</p><ul class="ticks">{"".join(f'<li>{ic("check")}<span>{e(x)}</span></li>' for x in items)}</ul><p>{e(outro)}</p></div></article>''' for (role, org, where, intro, items, outro) in ABOUT_EXP)
    skills = "".join(f'<article class="skill" data-reveal><span class="ico">{ic(["monitor","palette","search","workflow"][i])}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>' for i, (t, d) in enumerate(ABOUT_SKILLS))
    certs = "".join(f"<li>{ic('check')}<span>{e(c)}</span></li>" for c in ABOUT_CERTS)
    prof = {"@type": "ProfilePage", "@id": url(path), "url": url(path), "name": "About Jeremiah Alagbe", "mainEntity": {"@id": PERSON_ID}, "isPartOf": {"@id": url("#website")}, "dateModified": TODAY, "breadcrumb": {"@id": url(path + "#crumbs")}}
    bc = crumbs([("Home", url("")), ("About", url(path))]); bc["@id"] = url(path + "#crumbs")
    title = "About Jeremiah Alagbe | Founder, Kunaddo Design Studio"
    desc = "Jeremiah Alagbe is a web designer, front-end developer and digital growth strategist in Lagos, Nigeria, and founder of Kunaddo Design Studio. Squarespace, UI/UX, SEO, automation."
    return head(title, trim(desc), path, image=url("assets/jeremiah-headshot.jpg"), graph=ld(STUDIO, PERSON, WEBSITE, prof, bc), ogtype="profile") + f'''
<body class="inner">
{nav(False, "/about/")}
<main id="main"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">About</span></nav>
<section class="ab-hero">
<div><span class="eyebrow">Founder & Digital Growth Strategist</span>
<h1>About Jeremiah Alagbe.</h1>
<p class="lead" style="margin-top:18px">I’m Jeremiah Alagbe, a web designer, front-end developer, and digital growth strategist based in Lekki, Lagos, Nigeria.</p>
<div class="prose">
<p>I help entrepreneurs, startups, and growing businesses create distinctive digital experiences that combine thoughtful design, practical functionality, and business strategy.</p>
<p>As the founder of <b>KUNADDO Design Studio</b>, I specialize in Squarespace website design and development, responsive UI/UX, website redesign, custom CSS, HTML, JavaScript, search engine optimization (SEO), landing pages, e-commerce experiences, and website customization.</p>
<p>My work goes beyond visual design. I focus on how websites function, how visitors interact with them, and how well each experience supports the business behind it.</p>
<p>I also work with automation platforms such as Make, Zapier, and n8n to connect business systems, streamline repetitive processes, and improve digital workflows.</p>
<p>My approach begins with understanding the business, identifying what its audience needs, and designing a solution that brings both together.</p></div>
<div class="btn-row stack-sm" style="margin-top:28px"><a class="btn" href="{CAL}" target="_blank" rel="noopener">{ic("calendar")}Book a discovery call</a><a class="btn btn-ghost" href="/#work">{ic("layers")}See the work</a></div></div>
<figure class="portrait"><img src="{HEADSHOT}" alt="Professional headshot of Jeremiah Alagbe, founder of Kunaddo Design Studio" width="1024" height="1024" fetchpriority="high"><figcaption><span>{ic("pin")}Lagos, Nigeria</span><span>{ic("award")}Squarespace Circle Silver Partner</span></figcaption></figure>
</section>

<section class="section tight" style="padding-top:0" aria-labelledby="xp-h"><div class="sec-head split"><div><span class="eyebrow"><span class="n">01</span>Professional experience</span><h2 class="h2" data-split id="xp-h" style="margin-top:14px">Where the work happens.</h2></div><p>Two roles, one approach: design that looks right and systems that work behind it.</p></div><div class="xp-list">{exp}</div></section>

<section class="section tight" aria-labelledby="sk-h"><div class="sec-head split"><div><span class="eyebrow"><span class="n">02</span>Technical expertise</span><h2 class="h2" data-split id="sk-h" style="margin-top:14px">Skills I bring to every project.</h2></div><p>From the first wireframe to search visibility and automation.</p></div><div class="skills">{skills}</div></section>

<section class="section tight" aria-labelledby="ce-h"><div class="sec-head split"><div><span class="eyebrow"><span class="n">03</span>Certifications & professional development</span><h2 class="h2" data-split id="ce-h" style="margin-top:14px">Always learning.</h2></div><p>My professional development focuses on improving my technical capabilities and staying current with modern website design, development, and automation practices.</p></div>
<ul class="certs">{certs}</ul>
<p class="note" style="margin-top:18px">Verified professional certificates, issuing organizations, and credential links will be presented here when available.</p></section>
</div>

<section class="section dark" aria-labelledby="ph-h"><div class="wrap">
<span class="eyebrow"><span class="n">04</span>My design philosophy</span>
<h2 class="sr-only" id="ph-h">My design philosophy</h2>
<p class="quote">Good design captures attention. <em>Great experiences build lasting connections.</em></p>
<div class="philo" style="margin-top:28px">
<p>I believe every great website should have a purpose beyond looking attractive.</p>
<p>It should communicate clearly, feel intuitive, build trust, and make it easy for visitors to take the next step.</p>
<p>I approach every project with a balance of creativity, technical precision, and business understanding. From the first design concept to the final interaction, I care about the details that make a digital experience feel complete.</p>
<p>Through KUNADDO Design Studio, my goal is to help businesses establish a stronger digital presence with websites and systems designed around their actual needs.</p></div>
<div style="margin-top:36px"><h2 class="h2" style="max-width:none">Let’s build something meaningful.</h2>
<p class="lead" style="margin-top:16px">Whether you’re launching a new business, redesigning an existing website, or improving how your digital systems work together, I’m here to help bring your ideas to life.</p>
<p style="margin-top:12px;font-weight:700">Let’s create a website that looks distinctive, works beautifully, and supports your next stage of growth.</p>
<div class="btn-row stack-sm" style="margin-top:26px"><a class="btn btn-light" href="{CAL}" target="_blank" rel="noopener">{ic("calendar")}Book a discovery call</a><a class="btn btn-outline-light" href="mailto:{EMAIL}">{ic("mail")}Email me</a><a class="btn btn-outline-light" href="{LINKEDIN}" target="_blank" rel="noopener">{ic("linkedin")}LinkedIn</a></div></div>
</div></section>
</main>
''' + footer(False)

def privacy_page():
    path = "privacy/"
    return head("Privacy | Kunaddo Design Studio", "How Kunaddo Design Studio handles enquiry details, bookings and analytics.", path) + f'''
<body class="inner">
{nav(False)}
<main id="main"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">Privacy</span></nav>
<header class="page-hero"><span class="eyebrow">Your details</span><h1>Privacy</h1></header>
<div class="chapter" style="padding-bottom:96px"><p>When you send an enquiry, I receive your name, email, the services you are interested in, your budget range and your message. I use these only to reply to your enquiry and discuss your project. They are not sold or shared for marketing.</p>
<p>Form submissions are delivered by FormSubmit, bookings by Calendly, and anonymous visit statistics by Cloudflare Web Analytics, which does not use cookies or track you across sites. Images on this site come from Unsplash, and project previews are generated from each project’s live website.</p>
<p>To ask for your details to be deleted, email <a class="tlink" href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></div></main>
''' + footer(False)

def notfound_page():
    return head("Page not found | Kunaddo Design Studio", "This page could not be found.", "404", noindex=True) + f'''
<body class="inner">{nav(False)}<main id="main"><div class="wrap nf"><header class="page-hero"><span class="eyebrow">404</span><h1>This page took a different direction.</h1>
<p class="lead">The link may be old or mistyped. Here are the best places to go next.</p>
<div class="btn-row stack-sm"><a class="btn" href="/">Go to the homepage</a><a class="btn btn-ghost" href="/#work">See the work</a></div></header></div></main>
''' + footer(False)

# ---------- search & AI files ----------
def robots():
    bots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot", "DuckDuckBot"]
    return "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"User-agent: *\nAllow: /\n\nSitemap: {url('sitemap.xml')}\n"

def sitemap():
    urls = [("", "1.0", "weekly"), ("about/", "0.8", "monthly")] + [(f"work/{p['slug']}/", "0.7", "monthly") for p in PROJECTS] + [("privacy/", "0.2", "yearly")]
    body = "".join(f"<url><loc>{url(u)}</loc><lastmod>{TODAY}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>" for u, pr, c in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{body}</urlset>\n'

def llms():
    lines = ["# Kunaddo Design Studio", "",
             "> Kunaddo Design Studio is a website design and automation studio founded by Jeremiah Alagbe in Lagos, Nigeria. It designs Squarespace websites, landing pages, redesigns and ecommerce experiences, and connects them to business tools with Make, Zapier and n8n. It works with businesses worldwide.", "",
             "## Key facts",
             "- Founder: Jeremiah Alagbe, web designer, front-end developer and digital growth strategist",
             "- Location: Lagos, Nigeria (works remotely worldwide)",
             "- Specialisms: Squarespace 7.1, responsive UI/UX, website redesign, custom CSS/HTML/JavaScript, SEO, AEO and GEO, ecommerce UX, Make, Zapier, n8n, Acuity Scheduling",
             f"- Contact: {EMAIL}",
             f"- Book a call: {CAL}",
             f"- LinkedIn: {LINKEDIN}",
             "- Portfolio note: projects are concept projects created for real client briefs, not commissioned work", "",
             "## Pages",
             f"- [Home]({url('')}): services, portfolio, process, FAQ and booking",
             f"- [About Jeremiah Alagbe]({url('about/')}): experience, expertise and design philosophy", "",
             "## Portfolio case studies"]
    lines += [f"- [{p['title']}]({url('work/' + p['slug'] + '/')}): {p['industry']}. {p['summary']}" for p in PROJECTS]
    lines += ["", "## FAQ"] + [f"- {q} {a}" for q, a in FAQ]
    return "\n".join(lines) + "\n"

HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/assets/*
  Cache-Control: public, max-age=604800
"""

# ---------- write ----------
def write(path, text):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    open(full, "w").write(text)

if os.path.isdir(OUT): shutil.rmtree(OUT)
os.makedirs(OUT + "/assets")
shutil.copy("site/assets/style.css", OUT + "/assets/style.css")
shutil.copy("site/assets/main.js", OUT + "/assets/main.js")
if os.path.isdir("site/assets/fonts"): shutil.copytree("site/assets/fonts", OUT + "/assets/fonts")
write("assets/favicon.svg", LOGO_SVG)
write("assets/logo.svg", LOGO_SVG)
for f in ["jeremiah-headshot.webp","jeremiah-headshot.jpg","jeremiah-headshot-512.webp","jeremiah-portrait.webp","jeremiah-portrait.jpg","jeremiah-portrait-512.webp"]:
    if os.path.exists("site/assets/" + f): shutil.copy("site/assets/" + f, OUT + "/assets/" + f)
if os.path.exists("site/assets/og.png"): shutil.copy("site/assets/og.png", OUT + "/assets/og.png")
write("index.html", home())
for i, p in enumerate(PROJECTS):
    write(f"work/{p['slug']}/index.html", case_page(i, p))
write("about/index.html", about_page())
write("privacy/index.html", privacy_page())
write("404.html", notfound_page())
write("robots.txt", robots())
write("sitemap.xml", sitemap())
write("llms.txt", llms())
write("_headers", HEADERS)
n = sum(len(fs) for _, _, fs in os.walk(OUT))
print("built", n, "files")
