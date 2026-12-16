# Small clean-ups to article text copied from the live site, applied by the builders to every page they write.
#  - Numbered lists whose items also start with a typed number ("1. 1. Define...") lose the typed number.
#  - Figure captions that repeat a number are renumbered (FIXES below).
# `python3 -I tools/tidy.py <site root>` applies it to every page once.
import re, sys, pathlib

FIXES = {
    'how-to-get-an-ntfs-permissions-report-using-powershell.html': [('>Figure 1: Permissions by users report', '>Figure 2: Permissions by users report')],
}

def _ol(m):
    attrs, body = m.group(1), m.group(2)
    if 'class=' in attrs: return m.group(0)            # styled lists (steps, trackers) draw their own numbers
    return f'<ol{attrs}>' + re.sub(r'(<li[^>]*>(?:\s*<(?:strong|b|em|span)[^>]*>)?)\s*\d{1,2}[.)]\s+', r'\1', body) + '</ol>'

def tidy(doc, fname=''):
    a = doc.find('<article class="co-prose"')
    if a >= 0:
        b = doc.find('</article>', a)
        prose = re.sub(r'<ol([^>]*)>(.*?)</ol>', _ol, doc[a:b], flags=re.S)
        doc = doc[:a] + prose + doc[b:]
    for old, new in FIXES.get(fname, []):
        doc = doc.replace(old, new)
    return doc

if __name__ == '__main__':
    root = pathlib.Path(sys.argv[1]); n = 0
    for p in sorted(root.glob('*.html')):
        if p.name == 'index.backup-before-ai-era.html': continue
        s = p.read_text(encoding='utf-8'); t = tidy(s, p.name)
        if t != s: p.write_text(t, encoding='utf-8'); n += 1
    print('pages tidied', n)
