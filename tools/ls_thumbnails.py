"""Turn the sidebar cover on every live-session page into a video-style thumbnail
with the session title, date and the presenters' photos. Safe to run again."""
import re, sys, html, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
BIG = {  # larger copies of the same headshots, from lepide.com's team page
  'Phil-Robinson.png': 'meettheteam/phil.jpg',
  'aidan-small.png': 'meettheteam/aidan.jpg',
  'danny-small.png': 'meettheteam/danny.jpg',
}
MON = dict(JAN='Jan',FEB='Feb',MAR='Mar',APR='Apr',MAY='May',JUN='Jun',JUL='Jul',AUG='Aug',SEP='Sep',OCT='Oct',NOV='Nov',DEC='Dec')
PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>'
n = 0
for p in sorted(root.glob('live-session-*.html')):
    s = p.read_text()
    i = s.find('<span class="ls-f-th'); j = s.find('<form class="ls-form"', i)
    if i < 0 or j < 0: continue
    old = s[i:j]
    kind = re.search(r'k-(rec|up|tour)', old).group(1)
    label = re.sub(r'<[^>]+>', '', re.search(r'<span class="(?:cv-top|tn-k)">(?:<span>)?(.*?)</span>', old).group(1)).strip() if 'cv-top' in old else re.sub(r'<[^>]+>','',re.search(r'<span class="tn-k">(.*?)</span>',old).group(1)).strip()
    mark = re.search(r'<svg class="tk-mark".*?</svg>', old, re.S).group(0)
    if 'cv-word' in old:
        date = 'On demand'
    elif 'cv-d' in old:
        d = re.search(r'<span class="cv-d"><b>(\d+)</b><span><b>([A-Z]+)</b><b>(\d+)</b>', old)
        date = f'{int(d.group(1))} {MON.get(d.group(2), d.group(2).title())} {d.group(3)}'
    else:
        date = re.search(r'<span class="tn-date">(.*?)</span>', old).group(1)
    title = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S).group(1).strip()
    spk = re.findall(r'<span class="ls-spk"><img src="([^"]+)"[^>]*><span><b>([^<]+)</b>', s)
    imgs = ''.join(
        f'<img src="{src.rsplit("imagesrd/",1)[0]}imagesrd/{BIG.get(src.rsplit("/",1)[-1], src.split("imagesrd/",1)[-1])}" alt="" width="120" height="120" loading="lazy" decoding="async">'
        for src, _ in spk[:3])
    names = [html.unescape(nm) for _, nm in spk]
    who = names[0] + (f' + {len(names)-1}' if len(names) > 1 else '') if names else 'Lepide'
    play = f'<span class="tn-play">{PLAY}</span>' if kind != 'up' else ''
    new = (f'<span class="ls-f-th ls-tn k-{kind}" aria-hidden="true">'
           f'<span class="tn-copy"><span class="tn-k"><i></i>{label}</span><span class="tn-t">{title}</span>'
           f'<span class="tn-m"><span class="tn-date">{date}</span><span class="tn-who">{html.escape(who)}</span></span></span>'
           f'<span class="tn-ppl n{min(len(spk),3) or 0}">{imgs}{play}</span>'
           f'<span class="tn-mark">{mark}</span>'
           f'<span class="tn-bar"><i></i></span></span>')
    if new != old:
        p.write_text(s[:i] + new + s[j:]); n += 1
print('updated', n, 'pages')
