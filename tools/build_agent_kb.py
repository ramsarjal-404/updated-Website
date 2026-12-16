# Builds the voice agent's knowledge pack from this site's own pages, so the agent only knows Lepide.
# Writes agent/knowledge/*.md, which you upload to the ElevenLabs agent's Knowledge Base.
# usage: <venv>/bin/python -I tools/build_agent_kb.py <site root>
import sys, re, pathlib
from bs4 import BeautifulSoup
root = pathlib.Path(sys.argv[1]); out = root / 'agent/knowledge'; out.mkdir(parents=True, exist_ok=True)

SKIP_PREFIX = ('live-', 'author-', 'topic-', 'portal-', 'preview-')
SKIP = {'404.html', 'search.html', 'index.backup-before-ai-era.html', 'partner-reset-password.html', 'lepide-pricing.html',
        'register-a-deal.html', 'partner-portal.html', 'customer-portal.html', 'blog.html', 'how-to.html', 'cyber-learning.html',
        'knowledgebase-library.html', 'live-sessions.html', 'whitepapers.html', 'ebooks.html', 'news.html', 'case-studies.html',
        'research.html', 'datasheets.html'}
GROUPS = [('lepide-blog.md', 'Lepide blog: expert articles on data security, identity and compliance', lambda f: f.startswith('blog-')),
          ('lepide-cyber-learning.md', 'Lepide Cyber Learning: plain-language explanations of security terms', lambda f: f.startswith('cyber-learning-')),
          ('lepide-research-whitepapers-ebooks.md', 'Lepide research, whitepapers and ebooks', lambda f: f.startswith(('whitepaper', 'ebook-', 'research-'))),
          ('lepide-knowledgebase.md', 'Lepide knowledgebase: product documentation', lambda f: f.startswith('kb-')),
          ('lepide-how-to-guides.md', 'Lepide how-to guides', lambda f: f.startswith('how-to-')),
          ('lepide-customers-and-news.md', 'Lepide customer stories and company news', lambda f: f.startswith(('case-study', 'news-'))),
          ('lepide-products-and-company.md', 'Lepide products, solutions, platforms, compliance and company', lambda f: True)]

def text_of(p):
    s = BeautifulSoup(p.read_text(encoding='utf-8', errors='ignore'), 'html.parser')
    title = (s.title.get_text(strip=True) if s.title else p.stem).split(' · ')[0].split(' – ')[0].split(' | ')[0]
    main = s.find('main') or s.body
    if not main: return title, ''
    for x in main.select('script,style,svg,noscript,form,button,nav.lib-crumb,[aria-hidden="true"],.mark-zone,.glyph-sonar,select,input'): x.decompose()
    lines = []
    for el in main.find_all(['h1', 'h2', 'h3', 'h4', 'p', 'li', 'tr', 'dt', 'dd', 'blockquote', 'pre', 'figcaption']):
        if el.find_parent('tr') or el.find_parent('table') and el.name != 'tr': continue   # table text comes from its rows
        if el.find(['p', 'li', 'h2', 'h3']) and el.name in ('li', 'dd'): continue   # parents of nested blocks: children carry the text
        if el.name == 'tr':   # one line per table row, cells separated, so values stay with their labels
            cells = [re.sub(r'\s+', ' ', c.get_text(' ', strip=True)) for c in el.find_all(['td', 'th'], recursive=False)]
            t = ' | '.join(c for c in cells if c)
        else:
            t = re.sub(r'\s+', ' ', el.get_text(' ', strip=True)).strip()
        if len(t) < 3: continue
        pre = {'h1': '# ', 'h2': '## ', 'h3': '### ', 'h4': '#### ', 'li': '- '}.get(el.name, '')
        lines.append(pre + t)
    seen, keep = set(), []
    for l in lines:
        if l in seen: continue
        seen.add(l); keep.append(l)
    return title, '\n'.join(keep)

buckets = {g[0]: [] for g in GROUPS}
for p in sorted(root.glob('*.html')):
    f = p.name
    if f in SKIP or f.startswith(SKIP_PREFIX): continue
    title, body = text_of(p)
    if len(body) < 200: continue
    for name, _, test in GROUPS:
        if test(f): buckets[name].append(f'\n\n---\n\nPAGE: {title}\nFILE: {f}\n\n{body}'); break
# a short core-facts file the agent always has in mind (attached in "prompt" mode), so it never misses the basics
CORE = [('lepide-platform.html', 2600), ('platforms.html', 1600), ('use-cases.html', 2400), ('lepide-auditor.html', 900),
        ('lepide-trust.html', 900), ('lepide-detect.html', 900), ('lepide-identify.html', 900), ('lepide-protect.html', 900),
        ('lepide-ai.html', 1100), ('active-directory-self-service.html', 900), ('compliance.html', 1200), ('freeware.html', 1200),
        ('free-trial.html', 900), ('lepide-demo.html', 600), ('in-browser-demo.html', 600), ('support.html', 900), ('about-us.html', 1400)]
core = ['# Lepide core facts', 'Always true, taken from the Lepide website. Use the other knowledge files for details.']
for f, cap in CORE:
    q = root / f
    if not q.exists(): continue
    title, body = text_of(q)
    body = '\n'.join(l for l in body.split('\n') if not l.startswith('## Ready to') and 'matches “' not in l)
    core.append(f'\n## {title} ({f})\n' + body[:cap].rsplit('\n', 1)[0])
def card(f):
    q = root / f
    if not q.exists(): return ''
    s2 = BeautifulSoup(q.read_text(encoding='utf-8', errors='ignore'), 'html.parser'); m = s2.find('main') or s2
    h1 = m.find('h1'); lede = h1.find_next('p') if h1 else None
    t = re.sub(r'\s+', ' ', h1.get_text(' ', strip=True)) if h1 else f
    d = re.sub(r'\s+', ' ', lede.get_text(' ', strip=True)) if lede else ''
    return f'- {t} ({f}): {d[:260]}'
def grouped_links(page):
    s2 = BeautifulSoup((root / page).read_text(encoding='utf-8', errors='ignore'), 'html.parser'); m = s2.find('main') or s2
    out, head = {}, None
    for el in m.find_all(['h2', 'a']):
        if el.name == 'h2': head = el.get_text(' ', strip=True); continue
        h = (el.get('href') or '').split('#')[0]
        if head and h.endswith('.html') and '/' not in h and (root / h).exists() and h != page:
            out.setdefault(head, [])
            if h not in out[head]: out[head].append(h)
    return out
# the leadership team (Meet the Team page): names and roles, always in mind
q = root / 'meet-the-team.html'
if q.exists():
    s3 = BeautifulSoup(q.read_text(encoding='utf-8', errors='ignore'), 'html.parser'); m3 = s3.find('main') or s3
    rows, area = [], ''
    for el in m3.find_all(['h2', 'h3']):
        if el.name == 'h2': area = el.get_text(' ', strip=True); continue
        role = el.find_next(['p', 'span', 'small', 'div'])
        role_t = re.sub(r'\s+', ' ', role.get_text(' ', strip=True))[:80] if role else ''
        rows.append(f'- {el.get_text(" ", strip=True)}: {role_t} ({area})')
    if rows: core.append('\n## Lepide leadership team (meet-the-team.html; a selection of the management team, not the whole staff)\n' + '\n'.join(rows))
# network ports (knowledgebase: Ports Required to be Open for LDSP), always in mind: firewall questions need exact numbers
q = root / 'kb-ports-required-to-be-open-for-ldsp.html'
if q.exists():
    _, ports_body = text_of(q)
    rows = [l for l in ports_body.split('\n') if ' | ' in l and not l.startswith('Component Name')]
    if rows: core.append('\n## Network ports Lepide needs open (kb-ports-required-to-be-open-for-ldsp.html). Rows: component | port | protocol | direction | source | destination | purpose; a row starting with a port number belongs to the component above it\n' + '\n'.join('- ' + r for r in rows))
core.append('\n# Fact cards: one line per page, what each Lepide product, platform, solution and compliance page is about')
seen_cards = set()
for page in ('use-cases.html', 'platforms.html', 'freeware.html'):
    if not (root / page).exists(): continue
    for head, links in grouped_links(page).items():
        if head.startswith('Ready to'): continue
        lines = [card(h) for h in links if h not in seen_cards]
        seen_cards.update(links); lines = [l for l in lines if l]
        if lines: core.append(f'\n## {head}\n' + '\n'.join(lines))
core.append('''
## Next steps to offer
- See it: the Book a demo page (lepide-demo.html) or the live in-browser demo (in-browser-demo.html).
- Try it: a 20-day free trial on the free trial page (free-trial.html).
- Customers needing help: the Support page (support.html) and the knowledgebase (knowledgebase.html).
- Talk to a person: the Contact us page (contact-us.html).
- Pricing: no prices are published; quotes come from the sales team (lepide-pricing.html).''')
(out / 'lepide-core-facts.md').write_text('\n'.join(core) + '\n', encoding='utf-8')
print('lepide-core-facts.md:', len('\n'.join(core)) // 1024, 'KB')

# 6: every FAQ on the site (stored as page data the visible-text pass above cannot see), grouped by page
import json as _json
faq_out, seen_q = ['# Lepide frequently asked questions', 'Questions and answers from the FAQ sections of the Lepide website.'], set()
for q in sorted(root.glob('*.html')):
    if q.name in SKIP or q.name.startswith(SKIP_PREFIX + ('blog-', 'kb-', 'how-to-', 'cyber-learning-')): continue
    s4 = q.read_text(encoding='utf-8', errors='ignore'); pairs = []
    for m in re.finditer(r'<script type="application/json" id="[^"]+">(.*?)</script>', s4, re.S):
        try: d = _json.loads(m.group(1))
        except Exception: continue
        if isinstance(d, dict):
            for k, v in d.items():
                if 'faq' in k.lower() and isinstance(v, list):
                    pairs += [x for x in v if isinstance(x, list) and len(x) >= 2]
    pairs = [(qq, aa) for qq, aa in pairs if qq not in seen_q]
    if not pairs: continue
    seen_q.update(qq for qq, _ in pairs)
    title = (BeautifulSoup(s4, 'html.parser').title or BeautifulSoup('<title>' + q.stem + '</title>', 'html.parser').title).get_text(strip=True).split(' · ')[0].split(' | ')[0]
    faq_out.append(f'\n## {title} ({q.name})\n' + '\n'.join(f'Q: {re.sub("<[^>]+>", "", qq)}\nA: {re.sub("<[^>]+>", "", aa)}\n' for qq, aa in pairs))
(out / 'lepide-faq.md').write_text('\n'.join(faq_out) + '\n', encoding='utf-8')
print('lepide-faq.md:', len(seen_q), 'questions')

# 7: technical requirements: the knowledgebase articles on prerequisites, ports, compatibility, installation, licensing and upgrades
REQ = re.compile(r'(?i)pre-?requisite|requirement|ports? required|compatib|how to install|install(ing|ation)|licen[cs]e activation|upgrade|system|sizing|service account')
req_out = ['# Lepide technical requirements', 'Prerequisites, ports, compatibility, installation, licensing and upgrade articles from the Lepide knowledgebase.']
nreq = 0
for q in sorted(root.glob('kb-*.html')):
    title, body = text_of(q)
    if REQ.search(title) and len(body) > 200: req_out.append(f'\n\n---\n\nPAGE: {title}\nFILE: {q.name}\n\n{body}'); nreq += 1
(out / 'lepide-technical-requirements.md').write_text('\n'.join(req_out) + '\n', encoding='utf-8')
print('lepide-technical-requirements.md:', nreq, 'articles')

# 6, 9, 11: facts only Lepide can supply (agent/inputs/*.md). A file is used only once it has real content:
# lines still containing "[fill in" are dropped, and a file left with no answers is skipped.
for q in sorted((root / 'agent/inputs').glob('*.md')):
    raw = q.read_text(encoding='utf-8').split('\n')
    # a question whose answer is still blank goes too
    drop = {i for i, l in enumerate(raw) if l.startswith('Q:') and i + 1 < len(raw) and '[fill in' in raw[i + 1]}
    lines = [l for i, l in enumerate(raw) if i not in drop and '[fill in' not in l and not l.startswith('> ')]
    answers = [l for l in lines if l.strip() and not l.startswith('#') and not l.startswith('Q:')]
    target = out / ('lepide-input-' + q.name)
    if answers: target.write_text('\n'.join(lines).strip() + '\n', encoding='utf-8'); print(target.name + ':', len(answers), 'lines from Lepide')
    elif target.exists(): target.unlink()

for name, head, _ in GROUPS:
    doc = f'# {head}\n\nSource: the Lepide website. Each section below is one page.' + ''.join(buckets[name]) + '\n'
    (out / name).write_text(doc, encoding='utf-8')
    print(f'{name}: {len(buckets[name])} pages, {len(doc) // 1024} KB')
