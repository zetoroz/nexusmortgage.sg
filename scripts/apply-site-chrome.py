#!/usr/bin/env python3
"""Put the Dec 2026 site chrome (new header, footer, site.css, site.js) on every page.

Idempotent: pages already carrying the NX-CHROME markers are refreshed in place.
Skips the homepage (it has its own copy), /lp/ ad landing pages, /login/, /namecard/,
redirect stubs and .claude worktrees. Page content, head tags, JSON-LD, analytics and
robots/noindex metas are never touched.

    python3 scripts/apply-site-chrome.py            # all pages
    python3 scripts/apply-site-chrome.py blog/x/index.html ...
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_chrome_parts import NAV, FOOTER, DEFAULT_DISC

SKIP_DIRS = ('.git', '.claude', 'node_modules', 'lp', 'login', 'namecard', 'scripts', 'seo-audit')
CSS = '<link rel="stylesheet" href="/site.css"><!-- NX-CHROME:CSS -->'
JS = '<script src="/site.js" defer></script><!-- NX-CHROME:JS -->'

def find_element(s, start_pat, tag):
    """Return (start, end) of the element opening at regex start_pat, matching nested same tags."""
    m = re.search(start_pat, s)
    if not m: return None
    i, depth = m.start(), 0
    for t in re.finditer(r'<(/?)%s\b[^>]*>' % tag, s[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return i, i + t.end()
    return None

def cut(s, start_pat, tag):
    r = find_element(s, start_pat, tag)
    return (s[:r[0]] + s[r[1]:], r[0]) if r else (s, None)

KEYS = ('indicative', 'estimate', 'subject to', 'not constitute', 'mas rules', 'credit assessment', 'not financial advice', 'for reference')

def old_disclaimer(html):
    """The page-specific disclaimer paragraph from an old footer, as inline HTML, or None."""
    best = None
    for m in re.finditer(r'<p\b[^>]*>(.*?)</p>', html, re.S):
        inner = m.group(1).strip()
        text = re.sub(r'<[^>]+>', '', inner).lower()
        if any(k in text for k in KEYS) and (best is None or len(inner) > len(best)):
            best = inner
    if best:
        best = re.sub(r'\s+', ' ', re.sub(r'<(?!/?(a|strong|b|em)\b)[^>]+>', '', best)).strip()
        best = best.replace(' — ', ', ').replace('—', ', ')
    return best

def footer(disc):
    return FOOTER.replace('{DISC}', disc or DEFAULT_DISC)

def apply(path):
    s = open(path, encoding='utf-8').read()
    if re.search(r'http-equiv=["\']refresh', s, re.I) or '<body' not in s:
        return 'skip (redirect/fragment)'
    o = s
    if '<!-- NX-CHROME:NAV -->' in s:
        # already converted: refresh the blocks in place
        s = re.sub(r'<!-- NX-CHROME:NAV -->.*?<!-- /NX-CHROME:NAV -->', lambda m: NAV, s, flags=re.S)
        s = re.sub(r'<!-- NX-CHROME:FOOTER -->.*?<!-- /NX-CHROME:FOOTER -->', lambda m: footer(re.search(r'<div class="nx-fbase"><p>(.*?)</p>', m.group(0), re.S).group(1)), s, flags=re.S)
        if CSS not in s:
            i = s.index('</head>'); s = s[:i] + CSS + '\n' + s[i:]
        if JS not in s:
            i = s.rindex('</body>'); s = s[:i] + JS + '\n' + s[i:]
        if s != o:
            open(path, 'w', encoding='utf-8').write(s); return 'refreshed'
        return 'unchanged'
    # old headers
    s, _ = cut(s, r'<nav id="navbar"', 'nav')
    s, _ = cut(s, r'<nav id="site-navbar"', 'nav')
    s = re.sub(r'<style>@media \(min-width: 1024px\) \{ #nav-cta-desktop \{[^<]*</style>\n?', '', s)
    # old footer: the first top-level <footer> in the body
    body_at = s.index('<body')
    foot = find_element(s[body_at:], r'<footer\b', 'footer')
    foot_at, disc = None, None
    if foot:
        disc = old_disclaimer(s[body_at + foot[0]: body_at + foot[1]])
        a, b = foot[0] + body_at, foot[1] + body_at
        s, foot_at = s[:a] + s[b:], a
    # new header straight after <body ...>
    m = re.search(r'<body\b[^>]*>', s)
    s = s[:m.end()] + '\n' + NAV + '\n' + s[m.end():]
    # new footer where the old one was, else after </main>, else before the WhatsApp bubble, else before </body>
    if foot_at is not None:
        foot_at += len(NAV) + 1
        s = s[:foot_at] + footer(disc) + s[foot_at:]
    elif '</main>' in s:
        i = s.rindex('</main>') + len('</main>'); s = s[:i] + '\n' + footer(disc) + s[i:]
    elif '<a id="wa-float"' in s:
        i = s.index('<a id="wa-float"'); s = s[:i] + footer(disc) + '\n' + s[i:]
    else:
        i = s.rindex('</body>'); s = s[:i] + footer(disc) + '\n' + s[i:]
    i = s.index('</head>'); s = s[:i] + CSS + '\n' + s[i:]
    i = s.rindex('</body>'); s = s[:i] + JS + '\n' + s[i:]
    if s != o:
        open(path, 'w', encoding='utf-8').write(s)
        return 'updated'
    return 'unchanged'

def targets():
    for d, dirs, files in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        top = rel.split(os.sep)[0]
        if top in SKIP_DIRS or ' ' in rel:
            dirs[:] = []; continue
        for f in files:
            if f.endswith('.html'):
                p = os.path.join(d, f)
                if os.path.relpath(p, ROOT) == 'index.html': continue
                yield p

if __name__ == '__main__':
    paths = sys.argv[1:] or sorted(targets())
    for p in paths:
        print(apply(p), os.path.relpath(p, ROOT))
