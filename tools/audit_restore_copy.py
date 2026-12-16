"""Content audit fix: put back the live wording where a live sentence was paraphrased on our page.

For each page, every live sentence that is missing here is paired with the most similar sentence that was added here
(word overlap). When the pair is close (a rewrite of the same sentence) and our sentence appears verbatim in the HTML,
it is replaced with the live sentence. Live sentences with no close partner are listed for placing by hand.
Writes audit/copy-pairs.tsv (what was or would be replaced) and audit/copy-unplaced.tsv.
usage: python -I tools/audit_restore_copy.py <site root> [--dry] [--pages a.html,b.html] [--min 0.45]
"""
import sys, json, html, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import audit_compare as A
args = sys.argv; root = pathlib.Path(args[1]); dry = '--dry' in args
only = set(args[args.index('--pages') + 1].split(',')) if '--pages' in args else None
MIN = float(args[args.index('--min') + 1]) if '--min' in args else .45
R = json.loads((root / 'audit/results.json').read_text(encoding='utf-8'))
KEEP_OURS = re.compile(r'trial|^(Save your seat|Join us as)', re.I)
STOP = set('the a an and or of to in on for with your you our we is are be by as at it its this that from can lepide'.split())
toks = lambda s: {w for w in A.norm(s).split() if w not in STOP and len(w) > 1}
def sim(a, b):
    ta, tb = toks(a), toks(b)
    return len(ta & tb) / (len(ta | tb) or 1)
pairs, unplaced, changed = [], [], 0
for page, r in R.items():
    if only and page not in only: continue
    if not r['missing']: continue
    p = root / page; s = p.read_text(encoding='utf-8'); o = s
    pool = list(r['added'])
    for m in r['missing']:
        if KEEP_OURS.search(m): continue   # deliberate edits: no free trial; past sessions are recordings
        best, bs = None, 0
        for a in pool:
            v = sim(m, a)
            if v > bs: bs, best = v, a
        if best and bs >= MIN:
            esc = html.escape(best, quote=False)
            hit = best if best in s else (esc if esc in s else None)
            status = 'replaced' if hit else 'not-verbatim'
            if hit and not dry: s = s.replace(hit, html.escape(m, quote=False))   # every copy (looping carousels repeat their cards)
            pool.remove(best)
            pairs.append(f'{page}\t{bs:.2f}\t{status}\t{best}\t->\t{m}')
        else:
            unplaced.append(f'{page}\t{m}')
    if s != o: p.write_text(s, encoding='utf-8'); changed += 1
(root / 'audit/copy-pairs.tsv').write_text('page\tsimilarity\tstatus\tours\t\tlive\n' + '\n'.join(pairs), encoding='utf-8')
(root / 'audit/copy-unplaced.tsv').write_text('page\tlive sentence with no counterpart here\n' + '\n'.join(unplaced), encoding='utf-8')
rep = sum('\treplaced\t' in x for x in pairs)
print(('dry run: ' if dry else '') + f'pairs {len(pairs)} (verbatim {rep}), unplaced {len(unplaced)}, pages changed {changed}')
