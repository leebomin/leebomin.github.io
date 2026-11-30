#!/usr/bin/env python3
"""Build the site: python3 tools/build.py  (writes index.html and works/*.html next to tools/)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import content, content_en

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import hashlib
def V(rel):  # cache-busting version from file content
    return hashlib.md5(open(os.path.join(ROOT, rel), 'rb').read()).hexdigest()[:8]

ICON = {
 'gh': '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>',
 'velog': '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x=".5" y=".5" width="15" height="15" fill="none" stroke="currentColor"/><path d="M4.3 4.6l1.9-.3 1.1 5.6c.9-1.3 1.9-3.2 1.9-4.6 0-.5-.1-.8-.2-1l1.8-.4c.2.3.3.8.3 1.3 0 1.9-1.6 4.6-3.3 6.4H5.9z" fill="currentColor"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="14"/><path d="M3 6l9 7 9-7"/></svg>',
 'arrow': '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M3 9l6-6M4 3h5v5"/></svg>',
}

MONKEY = ('<span class="mk" aria-hidden="true"><svg viewBox="-5.4 2.2 42.8 28.6" xmlns="http://www.w3.org/2000/svg">'
  '<g fill="var(--paper)" stroke="var(--ink)" stroke-width="2.4">'
  '<ellipse cx="1.6" cy="17.6" rx="6" ry="6"/><ellipse cx="30.4" cy="17.6" rx="6" ry="6"/></g>'
  '<circle cx="16" cy="16.5" r="13.4" fill="var(--ink)"/>'
  '<path d="M16 16.1C15.1 14 13.7 13 11.8 13C9.4 13 7.6 14.4 7.4 17C7.2 20 8 22.6 9.8 24.6C11.4 26.4 13.6 27.2 16 27.2C18.4 27.2 20.6 26.4 22.2 24.6C24 22.6 24.8 20 24.6 17C24.4 14.4 22.6 13 20.2 13C18.3 13 16.9 14 16 16.1Z" fill="var(--paper)"/>'
  '<g class="ey" fill="var(--ink)"><circle cx="11.7" cy="18.2" r="2.1"/><circle cx="12.45" cy="17.45" r="0.62" fill="var(--paper)"/><circle cx="20.3" cy="18.2" r="2.1"/><circle cx="21.05" cy="17.45" r="0.62" fill="var(--paper)"/></g>'
  '<path class="cl" d="M10.4 18.4H13.2M18.8 18.4H21.6" fill="none" stroke="var(--ink)" stroke-width="1.9" stroke-linecap="round"/>'
  '<g class="bl" fill="none" stroke="#E8556B" stroke-width="1.1" stroke-linecap="round">'
  '<path d="M8.3 20.8l.85 .85M9.5 20.8l.85 .85M10.7 20.8l.85 .85M23.7 20.8l-.85 .85M22.5 20.8l-.85 .85M21.3 20.8l-.85 .85"/></g>'
  '<path d="M12.8 21.8C12.8 24.4 15.6 24.4 16 22.6C16.4 24.4 19.2 24.4 19.2 21.8" fill="none" stroke="var(--ink)" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>'
  '</svg></span>')

def head(title, desc, a, lang):
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="{a}assets/img/favicon.svg?v=monkey6" type="image/svg+xml">
<link rel="preload" href="{a}assets/fonts/PretendardVariable.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gothic+A1:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500&family=Inter+Tight:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{a}assets/css/style.css?v={V('assets/css/style.css')}">
</head>
<body>
<div id="ld" aria-hidden="true"><svg viewBox="-9 -16 56 52" xmlns="http://www.w3.org/2000/svg">
<g fill="none" stroke="var(--ink)" stroke-width="2.2">
<circle class="d" cx="27.5" cy="2.4" r="1.7" fill="var(--ink)" stroke="none"/>
<circle class="d d2" cx="32.6" cy="-3.4" r="2.4" fill="var(--paper)"/>
<ellipse class="d d3" cx="38" cy="-9.6" rx="5.8" ry="4.2" fill="var(--paper)"/>
</g>
<g fill="var(--paper)" stroke="var(--ink)" stroke-width="2.4">
<ellipse cx="1.6" cy="17.6" rx="6" ry="6"/><ellipse cx="30.4" cy="17.6" rx="6" ry="6"/>
</g>
<circle cx="16" cy="16.5" r="13.4" fill="var(--ink)"/>
<path d="M16 16.1C15.1 14 13.7 13 11.8 13C9.4 13 7.6 14.4 7.4 17C7.2 20 8 22.6 9.8 24.6C11.4 26.4 13.6 27.2 16 27.2C18.4 27.2 20.6 26.4 22.2 24.6C24 22.6 24.8 20 24.6 17C24.4 14.4 22.6 13 20.2 13C18.3 13 16.9 14 16 16.1Z" fill="var(--paper)"/>
<g fill="none" stroke="var(--ink)" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
<path d="M10.4 18.4H13.2M18.8 18.4H21.6"/><path d="M12.8 21.8C12.8 24.4 15.6 24.4 16 22.6C16.4 24.4 19.2 24.4 19.2 21.8"/>
</g></svg></div>
<script>document.fonts&&document.fonts.ready.then(function(){{var e=document.getElementById('ld');e&&e.remove()}})</script>
"""

def shell(pre, a, main, active, lang, rel):
    """pre: path to this language's root · a: path to the site root (assets) · rel: this page's path inside a language root"""
    en = lang == 'en'
    nav = [('About', 'index.html'), ('Projects', 'projects.html'), ('CV', 'cv.html')]
    navs = ''.join(f'<a href="{pre}{u}"{" class=on aria-current=page" if t == active else ""}>{t}</a>' for t, u in nav)
    ko_url, en_url = (a + rel, pre + rel) if en else (pre + rel, a + 'en/' + rel)
    langs = (f'<div class="lang"><a href="{ko_url}" lang="ko"{" class=on" if not en else ""}>한국어</a><span>/</span>'
             f'<a href="{en_url}" lang="en"{" class=on" if en else ""}>English</a></div>')
    name = 'Bomin Lee' if en else '이보민'
    sub = 'Data Scientist' if en else 'Bomin Lee · Data Scientist'
    alt = ('Photo of Bomin Lee. Hover to pixelate around the cursor; click to turn the whole photo into pixel art.' if en
           else '이보민 사진. 커서를 올리면 그 주변이, 누르면 사진 전체가 픽셀로 바뀝니다.')
    icons = (f'<a href="https://github.com/leebomin" target="_blank" rel="noopener" aria-label="GitHub" title="GitHub">{ICON["gh"]}</a>'
             f'<a href="https://velog.io/@leebomin" target="_blank" rel="noopener" aria-label="velog" title="velog">{ICON["velog"]}</a>'
             f'<a href="mailto:ibomin88@gmail.com" aria-label="Email" title="ibomin88@gmail.com">{ICON["mail"]}</a>')
    return f"""<header class="topbar"><a class="nm" href="{pre}index.html">{name}</a><nav>{navs}</nav>{langs}</header>
<div class="shell">
<aside class="side">
  <div>
    <a class="name" href="{pre}index.html">{name}<small>{sub}</small></a>
    <div class="photo" data-src="{a}assets/img/portrait.png" aria-label="{alt}"></div>
    <nav>{navs}</nav>
  </div>
  <div class="foot">{langs}<div class="icons">{icons}</div><p class="copy">© 2026 Bomin Lee</p></div>
</aside>
<main class="main">
{main}
</main>
</div>
"""

def tail(a, script=''):
    figs = f'<script src="{a}assets/js/figs.js?v={V('assets/js/figs.js')}"></script>\n' if script else ''
    s = f'<script>\n{script}\n</script>\n' if script else ''
    return f'<script src="{a}assets/js/main.js?v={V('assets/js/main.js')}"></script>\n{figs}{s}</body>\n</html>\n'

def fix(b, a):
    return b.replace('{GH}', ICON['gh']).replace('{AR}', ICON['arrow']).replace('{A}', a).replace('{MK}', MONKEY)

n = 0
for lang, C, sub in [('ko', content, ''), ('en', content_en, 'en')]:
    base = os.path.join(ROOT, sub)
    a0 = '../' if sub else ''
    suffix = ' · Bomin Lee' if lang == 'en' else ' · 이보민'
    for fn, P, act in [('index.html', C.INDEX, 'About'), ('projects.html', C.PROJECTS_PAGE, 'Projects'), ('cv.html', C.CV_PAGE, 'CV')]:
        os.makedirs(base, exist_ok=True)
        with open(os.path.join(base, fn), 'w') as f:
            f.write(head(P['title'], P['desc'], a0, lang) + shell('', a0, fix(P['body'], a0), act, lang, fn) + tail(a0)); n += 1
    os.makedirs(os.path.join(base, 'works'), exist_ok=True)
    a1 = a0 + '../'
    for name, p in C.PAGES.items():
        body = p['body'] + f"""
<nav class="pager">
  <a href="{p["prev"][0]}"><span class="label">← Prev</span><span class="t">{p["prev"][1]}</span></a>
  <a href="{p["next"][0]}"><span class="label">Next →</span><span class="t">{p["next"][1]}</span></a>
</nav>"""
        with open(os.path.join(base, 'works', name), 'w') as f:
            f.write(head(p['title'] + suffix, p['desc'], a1, lang) + shell('../', a1, fix(body, a1), 'Projects', lang, 'works/' + name) + tail(a1, p['script'])); n += 1
print('built', n, 'pages')
