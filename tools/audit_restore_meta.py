"""Content audit fix: put back each page's live <title> and meta description (from audit/results.json).
Only pages whose title or description differs from the live page are touched; nothing else on the page changes.
A live page with no description keeps ours.   usage: python -I tools/audit_restore_meta.py <site root> [--dry]
"""
import sys, json, html, re, pathlib
root = pathlib.Path(sys.argv[1]); dry = '--dry' in sys.argv
R = json.loads((root / 'audit/results.json').read_text(encoding='utf-8'))
nt = nm = 0; log = []
for page, r in R.items():
    p = root / page; s = p.read_text(encoding='utf-8'); o = s
    live_t, live_m = r['title'][0].strip(), r['meta'][0].strip()
    if not r['title_same'] and live_t:
        s, k = re.subn(r'<title>.*?</title>', lambda m: f'<title>{html.escape(live_t, quote=False)}</title>', s, count=1, flags=re.S)
        if k: nt += 1; log.append(f'{page}\tTITLE\t{r["title"][1]}\t->\t{live_t}')
    if not r['meta_same'] and live_m:
        s, k = re.subn(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(live_m, quote=True) + m.group(2), s, count=1)
        if k: nm += 1; log.append(f'{page}\tMETA\t{r["meta"][1]}\t->\t{live_m}')
    if s != o and not dry: p.write_text(s, encoding='utf-8')
(root / 'audit/restored-meta.tsv').write_text('page\tfield\twas\t\tnow (live)\n' + '\n'.join(log), encoding='utf-8')
print(('would restore' if dry else 'restored'), 'titles', nt, '| descriptions', nm)
