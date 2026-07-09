#!/usr/bin/env python3
# WeFight.AI site generator — shared scaffolding
import html

SITE = "https://wefight.ai"
EMAIL = "team@wefight.ai"

import os as _os
_here = _os.path.dirname(_os.path.abspath(__file__))
with open(_os.path.join(_here, "assets", "style.css")) as _f:
    CSS = _f.read()
with open(_os.path.join(_here, "assets", "app.js")) as _f:
    APPJS = _f.read()

SOCIALS = [
    ("LinkedIn", "https://linkedin.com/company/wefightai/",
     '<path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM10 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.4c0-1.3 0-2.95-1.8-2.95s-2.08 1.4-2.08 2.86V21h-4z"/>'),
    ("X", "https://x.com/wefightai",
     '<path fill="currentColor" d="M17.5 3h3l-6.6 7.5L21.7 21h-5.9l-4.2-5.4L6.6 21H3.5l7-8L2.6 3h6l3.8 5zM16 19h1.6L8 5H6.3z"/>'),
    ("Instagram", "https://www.instagram.com/wefightai",
     '<path fill="currentColor" d="M12 7.4A4.6 4.6 0 1 0 12 16.6 4.6 4.6 0 0 0 12 7.4zm0 7.6a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm5.9-7.8a1.07 1.07 0 1 1-2.14 0 1.07 1.07 0 0 1 2.14 0zM21 8c-.05-1.45-.38-2.73-1.44-3.78C18.5 3.16 17.22 2.83 15.77 2.76 14.28 2.68 9.72 2.68 8.23 2.76 6.78 2.83 5.5 3.16 4.44 4.22 3.38 5.27 3.05 6.55 2.98 8c-.08 1.49-.08 6.05 0 7.54.07 1.45.4 2.73 1.46 3.78 1.06 1.06 2.34 1.39 3.79 1.46 1.49.08 6.05.08 7.54 0 1.45-.07 2.73-.4 3.79-1.46 1.06-1.05 1.39-2.33 1.44-3.78.08-1.49.08-6.05 0-7.54zm-1.94 9.14a3.04 3.04 0 0 1-1.71 1.71c-1.18.47-4 .36-5.31.36s-4.13.1-5.31-.36a3.04 3.04 0 0 1-1.71-1.71c-.47-1.18-.36-4-.36-5.31s-.1-4.13.36-5.31A3.04 3.04 0 0 1 6.69 4.5c1.18-.47 4-.36 5.31-.36s4.13-.1 5.31.36a3.04 3.04 0 0 1 1.71 1.71c.47 1.18.36 4 .36 5.31s.11 4.13-.36 5.31z"/>'),
    ("Facebook", "https://www.facebook.com/wefightai",
     '<path fill="currentColor" d="M22 12a10 10 0 1 0-11.56 9.88v-6.99H7.9V12h2.54V9.8c0-2.5 1.49-3.89 3.78-3.89 1.09 0 2.24.2 2.24.2v2.46h-1.26c-1.24 0-1.63.77-1.63 1.56V12h2.78l-.44 2.89h-2.34v6.99A10 10 0 0 0 22 12z"/>'),
    ("Threads", "https://www.threads.com/wefightai",
     '<path fill="currentColor" d="M16.5 11.3c-.09-.04-.18-.08-.27-.12-.16-2.9-1.75-4.56-4.42-4.58h-.04c-1.6 0-2.93.68-3.75 1.92l1.47 1.01c.61-.93 1.57-1.13 2.28-1.13h.03c.88.01 1.55.27 1.98.77.31.37.52.87.63 1.51-.82-.14-1.7-.18-2.65-.12-2.66.15-4.37 1.7-4.26 3.85.06 1.09.6 2.03 1.53 2.64.79.52 1.8.77 2.86.72 1.4-.08 2.5-.61 3.26-1.59.58-.74.95-1.7 1.11-2.9.68.41 1.18.95 1.46 1.6.47 1.1.5 2.9-.98 4.37-1.29 1.29-2.85 1.85-5.2 1.87-2.6-.02-4.57-.86-5.85-2.5C4.8 16.4 4.19 14.5 4.17 12c.02-2.5.63-4.4 1.83-5.92C7.28 4.44 9.25 3.6 11.85 3.58c2.62.02 4.62.86 5.95 2.51.65.81 1.14 1.83 1.46 3.02l1.72-.46c-.39-1.46-1.01-2.73-1.86-3.79C17.5 2.72 14.98 1.6 11.86 1.58h-.01C8.74 1.6 6.25 2.73 4.46 4.94 2.87 6.92 2.05 9.28 2.02 12v.01c.03 2.72.85 5.08 2.44 7.05 1.79 2.22 4.28 3.34 7.4 3.36h.01c2.77-.02 4.72-.74 6.33-2.35 2.11-2.1 2.04-4.74 1.35-6.35-.5-1.16-1.45-2.1-2.75-2.72zm-4.4 4.5c-1.17.07-2.39-.46-2.45-1.62-.05-.86.61-1.82 2.52-1.93.22-.01.43-.02.64-.02.69 0 1.34.07 1.93.2-.22 2.76-1.51 3.3-2.64 3.37z"/>'),
]

def head(title, desc, path, illo_summary, page_topic, faq=None):
    """Return <head> with full AI-SEO + structured data tuned per page."""
    url = SITE + path
    faq_json = ""
    if faq:
        items = ",".join([
            '{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' %
            (jsonstr(q), jsonstr(a)) for q, a in faq
        ])
        faq_json = ',{"@type":"FAQPage","mainEntity":[%s]}' % items
    org = ('{"@type":"Organization","name":"WeFight.AI","url":"%s","email":"%s",'
           '"description":"WeFight.AI builds AI, Physical AI, and Robotics for Defense and Healthcare — sensing, awareness, and helpful machines, never weapons and never medicine.",'
           '"sameAs":["https://linkedin.com/company/wefightai/","https://x.com/wefightai","https://www.instagram.com/wefightai","https://www.facebook.com/wefightai","https://www.threads.com/wefightai"]}'
           ) % (SITE, EMAIL)
    webpage = ('{"@type":"WebPage","name":%s,"url":"%s","description":%s,"about":%s,'
               '"isPartOf":{"@type":"WebSite","name":"WeFight.AI","url":"%s"}}'
               ) % (jsonstr(title), jsonstr(url), jsonstr(desc), jsonstr(page_topic), SITE)
    ld = '<script type="application/ld+json">{"@context":"https://schema.org","@graph":[%s,%s%s]}</script>' % (org, webpage, faq_json)
    # AI-answer summary block: plain, machine-readable, one place, per page
    ai = (
        '<meta name="ai-summary" content="%s">'
        '<meta name="description" content="%s">'
    ) % (html.escape(illo_summary, quote=True), html.escape(desc, quote=True))
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
{ai}
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="WeFight.AI">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@wefightai">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="theme-color" content="#000000">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>__CSS__</style>
{ld}
</head>
<body>""".replace("__CSS__", CSS)

def jsonstr(s):
    return '"' + s.replace('\\','\\\\').replace('"','\\"').replace('\n',' ') + '"'

def nav(active):
    items = [("Home","index.html"),("AI","ai.html"),("Physical AI","physical-ai.html"),
             ("Robotics","robotics.html"),("Defense","defense.html"),("Healthcare","healthcare.html"),
             ("CEPHAI","cephai.html"),("Research","research.html"),("About","about.html")]
    links = "".join(
        f'<a href="{href}" class="{"active" if href==active else ""}">{name}</a>'
        for name,href in items
    )
    return f"""<nav class="nav">
  <a class="brand" href="index.html"><span class="sig">Σ</span><b class="lw">WeFight</b><span class="lg">.ai</span></a>
  <button class="burger" aria-label="Menu"><span></span><span></span><span></span></button>
  <div class="menu">
    {links}
    <a href="contact.html" class="cta {"active" if active=="contact.html" else ""}">Contact</a>
  </div>
</nav>"""

def footer():
    socs = "".join(
        f'<a href="{url}" aria-label="{name}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24">{svg}</svg></a>'
        for name,url,svg in SOCIALS
    )
    return f"""<footer class="foot"><div class="wrap">
    <div class="foot-top">
      <div class="foot-col">
        <a class="brand" href="index.html"><span class="sig">Σ</span><b class="lw">WeFight</b><span class="lg">.ai</span></a>
        <p class="foot-blurb">The intelligence layer for Defense and Healthcare. AI, Physical AI, and Robotics that sense, decide, and act — built to win the fight and built to serve the people who care.</p>
        <div class="socials">{socs}</div>
      </div>
      <div class="foot-col">
        <h4>Capability</h4>
        <a href="ai.html">AI</a><a href="physical-ai.html">Physical AI</a><a href="robotics.html">Robotics</a><a href="research.html">Research</a>
      </div>
      <div class="foot-col">
        <h4>Platforms</h4>
        <a href="cephai.html">CEPHAI</a><a href="aeon.html">AEON</a><a href="vektr.html">VEKTR</a>
      </div>
      <div class="foot-col">
        <h4>Industries</h4>
        <a href="defense.html">Defense</a><a href="healthcare.html">Healthcare</a>
        <a href="ai-defense.html">AI · Defense</a><a href="ai-healthcare.html">AI · Healthcare</a>
      </div>
      <div class="foot-col">
        <h4>Company</h4>
        <a href="about.html">About</a><a href="join.html">Join &amp; partner</a><a href="contact.html">Contact</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
    <div class="foot-bot">
      <span>© 2026 WeFight.AI · A small company with a large intent.</span>
      <span>Built now — not promised for later.</span>
    </div>
  </div></footer>
  <script>__APPJS__</script>
</body></html>""".replace("__APPJS__", APPJS)

def greekbar():
    letters = [("Σ","the whole"),("Α","AI"),("Φ","Physical AI"),("Ρ","Robotics"),
               ("Μ","Making"),("Δ","Teaching"),("Ω","Caring"),("Ο","awareness"),
               ("Θ","deterrence"),("Π","the line")]
    run = "".join(f"<span><b>{g}</b>{name}</span>" for g,name in letters)
    return f'<div class="greekbar"><div class="track">{run}{run}</div></div>'
