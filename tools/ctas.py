# One set of call-to-action labels everywhere.
#   Book a demo        -> lepide-demo.html      (a call with an engineer)
#   Try the live demo  -> in-browser-demo.html  (the product in the browser, no install)
#   Get pricing        -> lepide-pricing.html
# Lepide no longer offers a free trial (review, 30 Nov 2026): normalize() removes every link to the old trial page,
# so pages rebuilt by any builder come out without it, whatever that builder's own templates still say.
# normalize() rewrites a whole page. The builders call it on every page they write, and
# `python3 -I tools/ctas.py <site root>` applies it to every page once. Links inside article text keep their wording.
import re, sys, pathlib

DEMO = {'Book a Live Demo', 'Book a live demo', 'Request a demo', 'Get a personalized demo', 'See the unified platform in action.',
        'Book your live demo', 'Request a personalized demo'}
LIVE = {'Launch online demo', 'Launch in-browser demo', 'Launch interactive demo', 'Launch In-Browser Demo', 'Guided walkthrough'}
CHIPS_OLD = ('<div class="nv-chips"><a href="in-browser-demo.html">Guided walkthrough</a><a href="lepide-demo.html">Request a personalized demo</a>'
             '<a href="lepide-pricing.html">Get a custom quote</a>')
CHIPS_NEW = ('<div class="nv-chips"><a href="lepide-demo.html">Book a demo</a><a href="in-browser-demo.html">Try the live demo</a>'
             '<a href="lepide-pricing.html">Get pricing</a>')
CTA_BOX_OLD = '<div class="btns"><a class="btn btn-primary" href="lepide-demo.html">Book a demo</a><a class="btn btn-outline" href="in-browser-demo.html">Launch online demo</a></div>'
CTA_BOX_NEW = '<div class="btns"><a class="btn btn-primary" href="lepide-demo.html">Book a demo</a><a class="btn btn-outline" href="in-browser-demo.html">Try the live demo</a></div>'
TRIAL_LINK = re.compile(r'[ \t]*<a\s[^>]*href="free-trial\.html[^"]*"[^>]*>.*?</a>[ \t]*(\r?\n)?', re.S)

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIVE_MAP = {  # live paths (and folders) with a local page
    'customerportal/': 'customer-portal.html', 'customerportal/index.php': 'portal-sign-in.html',
    'customerportal/requestaccess.php': 'portal-request-access.html', 'customerportal/reset-password.php': 'portal-reset-password.html',
    'partnersportal/': 'partner-portal.html', 'partnersportal/reset-password.php': 'partner-reset-password.html',
    'demorequest.html': 'lepide-demo.html', 'active-directory-self-service/demorequest.html': 'lepide-demo.html',
    'quoterequest.html': 'lepide-pricing.html', 'download.html': 'lepide-demo.html', 'lepideauditor/download.html': 'lepide-demo.html',
    'lepideauditor/': 'lepide-auditor.html', 'data-security-platform/': 'lepide-platform.html', 'lepide-ai/': 'lepide-ai.html',
    'lepide-trust/': 'lepide-trust.html', 'lepide-protect/': 'lepide-protect.html', 'lepide-identify/': 'lepide-identify.html',
    'lepide-detect/': 'lepide-detect.html', 'use-cases/': 'use-cases.html', 'partners/': 'partners.html', 'careers/': 'careers.html',
    '': 'index.html', 'casestudy/': 'case-studies.html', 'knowledgebase/': 'knowledgebase.html', 'freeware/': 'freeware.html',
}
_LOCAL = None
def _local(m):
    global _LOCAL
    if _LOCAL is None: _LOCAL = {p.name for p in ROOT.glob('*.html')}
    path, rest = m.group(1), m.group(2)
    if path == 'knowledgebase/':   # a knowledgebase article imported as kb-<slug>.html
        sm = re.search(r'slug=([a-z0-9-]+)', rest)
        if sm and f'kb-{sm.group(1)}.html' in _LOCAL: return f'href="kb-{sm.group(1)}.html"'
    if path in LIVE_MAP and LIVE_MAP[path] in _LOCAL and not rest.startswith('?'): return f'href="{LIVE_MAP[path]}"'   # a ?query is a specific article: keep it
    if path.startswith('casestudy/'): return 'href="case-studies.html"'
    base = path.rstrip('/').split('/')[-1]
    if base.endswith('.html') and base in _LOCAL and not rest: return f'href="{base}"'
    return m.group(0)   # PDFs, knowledgebase articles and anything without a local page stay on lepide.com

def _label(m):
    attrs, text = m.group(1), m.group(2)
    href = re.search(r'href="([^"#]+)', attrs)
    if not href: return m.group(0)
    h = href.group(1)
    if h == 'lepide-demo.html' and text in DEMO: text = 'Book a demo'
    elif h == 'lepide-demo.html' and text == 'Prefer a person? Book a live demo': text = 'Prefer a person? Book a demo'
    elif h == 'in-browser-demo.html' and text in LIVE: text = 'Try the live demo'
    elif h == 'in-browser-demo.html' and text == 'While you wait, launch the online demo': text = 'While you wait, try the live demo'
    return f'<a {attrs}>{text}</a>'

def normalize(doc, fname=''):
    doc = doc.replace(CHIPS_OLD, CHIPS_NEW)
    # links still pointing at lepide.com open this site's own pages where there is one
    doc = re.sub(r'href="https://www\.lepide\.com/([^"#?]*)([^"]*)"', _local, doc)
    doc = doc.replace(CTA_BOX_OLD, CTA_BOX_NEW).replace(CTA_BOX_OLD.replace('Launch online demo', 'Try the live demo'), CTA_BOX_NEW)
    # buttons (class btn) to the demo pages
    doc = re.sub(r'<a ((?:[^>]*\s)?class="[^"]*\bbtn\b[^"]*"[^>]*)>([^<]+)</a>', _label, doc)
    # contact page shortcut rows
    doc = doc.replace('<small>See it live</small><b>Book a personalized demo</b>', '<small>See it live</small><b>Book a demo</b>')
    doc = doc.replace('<small>Pricing</small><b>Get a custom quote</b><em>Quote</em>', '<small>Pricing</small><b>Get pricing</b><em>Pricing</em>')
    # the demo comes first wherever a page had them the other way round
    doc = re.sub(r'<a class="btn btn-primary" href="in-browser-demo\.html">Try the live demo</a>(\s*)<a class="btn btn-outline" href="lepide-demo\.html">Book a demo</a>',
                 r'<a class="btn btn-primary" href="lepide-demo.html">Book a demo</a>\1<a class="btn btn-outline" href="in-browser-demo.html">Try the live demo</a>', doc)
    # no free trial: a link whose text offers one, or that points at the old trial page, is removed
    doc = re.sub(r'<a ([^>]*?)href="[^"]*"([^>]*)>((?:Download |download |Start |start |Take |take |a )?(?:a )?(?:20-Day |20-day )?[Ff]ree [Tt]rial)(?=<)',
                 r'<a \1href="free-trial.html"\2>\3', doc)
    doc = TRIAL_LINK.sub('', doc)
    return doc

if __name__ == '__main__':
    root = pathlib.Path(sys.argv[1]); n = 0
    for p in sorted(root.glob('*.html')):
        if p.name == 'index.backup-before-ai-era.html': continue
        s = p.read_text(encoding='utf-8'); t = normalize(s, p.name)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    print('pages updated', n)
