"""Very long joined words in page titles (LastLogonTimeStamp, Changes/Modifications) get invisible break points
(<wbr>) between their parts, so on a phone they wrap where a reader expects instead of mid-word. Nothing changes on
wide screens. fix() is used by tools/build_detail.py; run on all pages with:
    python3 -I tools/title_breaks.py <site root>      (safe to run again)"""
import re, sys, pathlib

LONG = 14   # words at least this long get break points

def _word(w):
    """One break point per long word, at the join nearest its middle, with at least 5 letters on each side."""
    if len(w) < LONG or '&' in w: return w
    joins = [m.start() for m in re.finditer(r'(?<=[a-z])(?=[A-Z])|(?<=[/_])(?=\w)', w)]
    joins = [i for i in joins if i >= 5 and len(w) - i >= 5]
    if not joins: return w
    i = min(joins, key=lambda j: abs(j - len(w) / 2))
    return w[:i] + '<wbr>' + w[i:]

def _h1(m):
    inner = m.group(2).replace('<wbr>', '')   # recomputed every run, so a rule change applies everywhere
    parts = re.split(r'(<[^>]+>)', inner)
    parts = [p if p.startswith('<') else re.sub(r'\S+', lambda w: _word(w.group(0)), p) for p in parts]
    return m.group(1) + ''.join(parts) + m.group(3)

def fix(doc):
    return re.sub(r'(<h1\b[^>]*>)(.*?)(</h1>)', _h1, doc, flags=re.S)

if __name__ == '__main__':
    root = pathlib.Path(sys.argv[1]); n = 0
    for p in sorted(root.glob('*.html')):
        if p.name.startswith(('preview-', 'index.backup')): continue
        s = p.read_text(encoding='utf-8'); t = fix(s)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    print('titles given break points', n)
