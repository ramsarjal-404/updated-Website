"""Careers layout (run after tools/build_detail.py; safe to run again).
- careers.html: split view, roles on the left and the selected role on the right.
- careers-*.html: the job description in tabs (The role / Requirements / Life at Lepide)
  and a sticky panel with the facts, Apply now, Share and the other open roles.
Without JavaScript every panel stays visible and every role is a plain link."""
import re, sys, html, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
TABS = [('role', 'The role'), ('requirements', 'Requirements'), ('life', 'Life at Lepide')]
def kind(h):
    h = h.lower()
    if any(k in h for k in ('about us', 'company', 'statistically')): return 'life'
    if any(k in h for k in ('required', 'desired', 'profile', 'qualification', 'skills', 'experience')): return 'requirements'
    return 'role'
txt = lambda s: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s))).strip()
mark = re.search(r'<svg class="tk-mark".*?</svg>', (root / 'live-session-copilot-ai-agents-and-the-hidden-permissions-problem.html').read_text(), re.S).group(0)
mark = mark.replace('class="tk-mark"', 'class="cj-mark"')

def sections(article):
    """tab -> list of (heading, html) from either the original article or an already tabbed one."""
    out = {k: [] for k, _ in TABS}
    if 'cj-panel' in article:
        for k, body in re.findall(r'<section class="cj-panel" id="([a-z]+)"[^>]*>\s*<h2 class="cj-ph"[^>]*>.*?</h2>(.*?)</section>', article, re.S):
            out[k].append(('', body.strip()))
        return out
    article = re.sub(r'\s*<a href="#apply">Apply Now</a>\s*', '\n', article)
    parts = re.split(r'(<h2[^>]*>.*?</h2>)', article, flags=re.S)
    pre = parts[0].strip()
    if pre: out['life'].append(('', pre))
    for i in range(1, len(parts), 2):
        h = parts[i]; body = parts[i + 1].strip()
        out[kind(txt(h))].append((h.replace('<h2', '<h3', 1).replace('</h2>', '</h3>'), body))
    return out

ICON = {
  'role': '<svg viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7M3 12.5h18"/></svg>',
  'requirements': '<svg viewBox="0 0 24 24"><path d="M9 11l2.2 2.2L15.5 9"/><path d="M12 3l7 3v5.5c0 4.3-3 8-7 9.5-4-1.5-7-5.2-7-9.5V6z"/></svg>',
  'life': '<svg viewBox="0 0 24 24"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>'}
def polish(body, k):
    """Tidy one tab's HTML: no trailing colons in headings, a lead paragraph, check lists, perk tiles."""
    body = re.sub(r'(<h[34][^>]*>)(.*?)\s*:?\s*(</h[34]>)', lambda m: m.group(1) + m.group(2).rstrip(' :') + m.group(3), body, flags=re.S)
    body = re.sub(r'<ul(?: class="[^"]*")?>', '<ul class="cj-perks">' if k == 'life' else '<ul class="cj-checks">', body)
    body = re.sub(r'<p(?: class="cj-lead")?>', '<p>', body)
    if k == 'role':
        body = re.sub(r'\s*<h[34][^>]*>\s*About the Role\s*</h[34]>', '', body, flags=re.I)   # the tab already says it
        body = re.sub(r'<p>', '<p class="cj-lead">', body, count=1)
    return body

jobs = []
for p in sorted(root.glob('careers-*.html')):
    s = p.read_text()
    title = txt(re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1))
    facts = dict((txt(a), txt(b)) for a, b in re.findall(r'<dt>(.*?)</dt><dd[^>]*>(.*?)</dd>', s))
    tz = re.search(r'<dd data-tz="([^"]+)"><span class="t">[^<]*</span> in ([^<]+)</dd>', s)
    a0 = s.index('<article class="co-prose">') + len('<article class="co-prose">'); a1 = s.index('</article>', a0)
    sec = sections(s[a0:a1])
    jobs.append(dict(file=p.name, id=p.stem.replace('careers-', ''), title=title, team=facts.get('Team', ''), loc=facts.get('Location', ''),
                     pay=facts.get('Salary', ''), tz=tz.group(1), city=tz.group(2), sec=sec, src=s, a0=a0, a1=a1))

# ---------- job pages ----------
for j in jobs:
    s = j['src']
    if 'cj-tabs' not in s:
        tabs = '<div class="cj-tabs" role="tablist" aria-label="About this role" hidden>' + ''.join(
            f'<button type="button" role="tab" id="t-{k}" aria-controls="{k}" aria-selected="false" tabindex="-1">{l}</button>' for k, l in TABS if j['sec'][k]) + '</div>'
        panels = ''.join(
            f'\n<section class="cj-panel" id="{k}" role="tabpanel" aria-labelledby="t-{k}">\n<h2 class="cj-ph">{l}</h2>\n' +
            '\n'.join(h + '\n' + b for h, b in j['sec'][k]) + '\n</section>' for k, l in TABS if j['sec'][k])
        s = s[:j['a0']] + '\n' + tabs + panels + '\n      ' + s[j['a1']:]
        others = ''.join(f'<li><a href="{o["file"]}"><b>{html.escape(o["title"])}</b><span>{html.escape(o["loc"])}</span></a></li>' for o in jobs if o is not j)
        s = re.sub(r'(<aside class="dx-facts"[^>]*>.*?<a class="btn btn-primary" href="#apply">Apply now</a>)(</aside>)',
                   r'\1<button type="button" class="btn btn-outline cj-share" data-share>Share this role</button>'
                   r'<p class="cj-copied" role="status" aria-live="polite"></p>'
                   f'<div class="cj-others"><h2>Other open roles</h2><ul>{others}</ul></div>' + r'\2', s, count=1, flags=re.S)
        s = re.sub(r'\s*<section class="co-sec last" aria-labelledby="moreJobsT">.*?</section>', '', s, count=1, flags=re.S)
        s = s.replace('<section class="co-sec co-band" aria-labelledby="jobT">', '<section class="co-sec co-band last" aria-labelledby="jobT">')
    s = re.sub(r'(<section class="cj-panel" id="([a-z]+)"[^>]*>\s*<h2 class="cj-ph"[^>]*>.*?</h2>)(.*?)(</section>)',
               lambda m: m.group(1) + polish(m.group(3), m.group(2)) + m.group(4), s, flags=re.S)
    pathlib.Path(root / j['file']).write_text(s)

# ---------- careers.html ----------
c = (root / 'careers.html').read_text()
teams = sorted({j['team'] for j in jobs})
chips = f'<button type="button" aria-pressed="true" data-team="">All <small>{len(jobs)}</small></button>' + ''.join(
    f'<button type="button" aria-pressed="false" data-team="{t}">{t} <small>{sum(j["team"] == t for j in jobs)}</small></button>' for t in teams)
items = ''.join(
    f'<li data-team="{j["team"]}" data-q="{html.escape((j["title"] + " " + j["loc"] + " " + j["team"]).lower())}">'
    f'<a class="cj-i" href="{j["file"]}" data-role="{j["id"]}"><span class="cj-logo" aria-hidden="true">{mark}</span>'
    f'<span class="cj-t"><b>{html.escape(j["title"])}</b><span>{html.escape(j["loc"])}</span><small>{j["team"]} · Salary {html.escape(j["pay"])}</small></span>'
    f'<span class="cj-clock" data-tz="{j["tz"]}"><small>Local time</small><span class="t">--:--</span></span></a></li>' for j in jobs)
BOX = {'role': 'About the role', 'requirements': 'What we are looking for', 'life': 'Life at Lepide'}
CUR = ' aria-current="true"'
def detail(j):
    ks = [k for k, _ in TABS if j['sec'][k]]
    jump = ''.join(f'<button type="button" data-jump="{k}"{CUR if i == 0 else ""}>{BOX[k]}</button>' for i, k in enumerate(ks))
    body = ''.join(f'<section class="cj-sec" data-sec="{k}"><div class="cj-sh"><span class="cj-ico" aria-hidden="true">{ICON[k]}</span><h3>{BOX[k]}</h3></div>'
                   + polish(re.sub(r'<h3', '<h4', re.sub(r'</h3>', '</h4>', ''.join(h + b for h, b in j['sec'][k]))), k) + '</section>' for k in ks)
    return (f'<template id="cj-{j["id"]}"><div class="cj-top"><div class="cj-dh"><span class="cj-logo" aria-hidden="true">{mark}</span><div><h2>{html.escape(j["title"])}</h2>'
            f'<p>{html.escape(j["loc"])} · {j["team"]} · Salary {html.escape(j["pay"])} · <span class="cj-tz" data-zone="{j["tz"]}"><b>--:--</b> in {j["city"]}</span></p></div>'
            f'<div class="cj-act"><a class="btn btn-primary" href="{j["file"]}#apply">Apply now</a><a class="cj-open" href="{j["file"]}" aria-label="Open the full job page">'
            f'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg></a></div></div>'
            f'<nav class="cj-jump" aria-label="Sections">{jump}</nav></div><div class="cj-body">{body}</div></template>')
split = (f'<div class="cj" data-cj>'
         f'<div class="cj-l"><label class="cj-search"><span class="sr-only">Search roles</span><svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
         f'<input type="search" placeholder="Search roles or locations" autocomplete="off" data-cj-q></label>'
         f'<div class="cj-chipbar" role="group" aria-label="Filter by team">{chips}</div>'
         f'<p class="cj-count" aria-live="polite"><b>{len(jobs)}</b> open roles</p>'
         f'<ul class="cj-list">{items}</ul><p class="cj-empty" hidden>No roles match. <button type="button" data-cj-clear>Clear search</button></p></div>'
         f'<div class="cj-d" data-lenis-prevent aria-live="polite" tabindex="-1"></div>'
         + ''.join(detail(j) for j in jobs) + '</div>')
c = re.sub(r'<div class="co-tabs" role="tablist".*?</ul>|<div class="cj" data-cj>.*?</template></div>', lambda m: split, c, count=1, flags=re.S)
(root / 'careers.html').write_text(c)

# ---------- assets on the five pages ----------
for p in [root / 'careers.html', *[root / j['file'] for j in jobs]]:
    s = p.read_text()
    if 'assets/careers.css' not in s:
        s = s.replace('</head>', '<link rel="stylesheet" href="assets/careers.css?v=1">\n</head>', 1)
    if 'assets/careers.js' not in s:
        s = s.replace('<script src="assets/company.js', '<script src="assets/careers.js?v=1" defer></script>\n<script src="assets/company.js', 1)
    p.write_text(s)
print('careers:', len(jobs), 'roles;', [(j['id'], {k: len(v) for k, v in j['sec'].items()}) for j in jobs])
