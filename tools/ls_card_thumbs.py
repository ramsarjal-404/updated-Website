"""Session cards (live-sessions.html and the "More sessions" grid on each session page):
date on the left, the presenters' photos as tilted prints on the right. Safe to run again."""
import re, sys, html, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
BIG = {'Phil-Robinson.png': 'meettheteam/phil.jpg', 'aidan-small.png': 'meettheteam/aidan.jpg', 'danny-small.png': 'meettheteam/danny.jpg'}
PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>'
def big(src):
    base, name = src.split('imagesrd/', 1)
    return f'{base}imagesrd/{BIG.get(name.rsplit("/",1)[-1], name)}'
people = {}
for p in root.glob('live-session-*.html'):
    s = p.read_text()
    people[p.name] = [(big(src), html.unescape(nm)) for src, nm in re.findall(r'<span class="ls-spk"><img src="([^"]+)"[^>]*><span><b>([^<]+)</b>', s)]
CARD = re.compile(r'(<a class="[^"]*\bls-card\b[^"]*" href="([^"]+)"[^>]*>)(<span class="ls-th ls-(?:cv|pt)\b.*?)(<span class="ls-cb">)', re.S)
def build(m):
    old, href = m.group(3), m.group(2)
    kind = re.search(r'k-(rec|up|tour)', old).group(1)
    if 'pt-k' in old:
        return m.group(1) + old + m.group(4)   # already converted
    label = re.sub(r'<[^>]+>', '', re.search(r'<span class="cv-top"><span>(.*?)</span>', old).group(1)).strip()
    d = re.search(r'<span class="cv-d[^"]*"><b>([^<]+)</b><span><b>([^<]+)</b><b>([^<]+)</b>', old)
    word = 'cv-word' in old
    sp = people.get(href, [])[:3]
    imgs = ''.join(f'<img src="{u}" alt="" width="120" height="150" loading="lazy" decoding="async">' for u, _ in sp)
    play = f'<span class="pt-play">{PLAY}</span>' if kind != 'up' else ''
    new = (f'<span class="ls-th ls-pt k-{kind}{" pt-word" if word else ""}" aria-hidden="true">'
           f'<span class="pt-k"><i></i>{label}</span>'
           f'<span class="pt-d"><b>{d.group(1)}</b><span><b>{d.group(2)}</b><b>{d.group(3)}</b></span></span>'
           f'<span class="pt-ppl n{len(sp)}">{imgs}{play}</span></span>')
    return m.group(1) + new + m.group(4)
n = 0
for p in [root / 'live-sessions.html', *sorted(root.glob('live-session-*.html'))]:
    s = p.read_text(); t = CARD.sub(build, s)
    if t != s: p.write_text(t); n += 1
print('updated', n, 'pages')
