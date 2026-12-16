"""Remove CSS rules whose selectors can't match anything on the site any more (e.g. the old menu's panels in assets/nav.css).

A selector is dead when it names a class that appears in no page's class="" attribute and in no script under assets/.
A rule is removed only when every selector in its list is dead. @media blocks are pruned inside and dropped when empty;
@keyframes, @font-face and comments are kept. Prints what it removed; --dry-run changes nothing.
usage: python -I tools/css_prune.py <site root> assets/nav.css [--dry-run]
"""
import sys, re, pathlib
root = pathlib.Path(sys.argv[1]); css_path = root / sys.argv[2]; dry = '--dry-run' in sys.argv

used = set()
for p in root.glob('*.html'):
    for m in re.finditer(r'class="([^"]*)"', p.read_text(encoding='utf-8', errors='replace')):
        used.update(m.group(1).split())
js = ' '.join(p.read_text(encoding='utf-8', errors='replace') for p in (root / 'assets').rglob('*.js'))
js_words = set(re.findall(r'[A-Za-z][\w-]*', js))

def dead(sel):
    sel = re.sub(r':(not|has|is|where)\([^()]*\)', '', sel)          # don't judge by classes inside :not() / :has()
    return any(c not in used and c not in js_words for c in re.findall(r'\.(-?[A-Za-z_][\w-]*)', sel))

def blocks(s):
    """split CSS text into (prelude, body) top-level blocks, keeping comments as their own items"""
    out, i, n = [], 0, len(s)
    while i < n:
        if s.startswith('/*', i):
            j = s.index('*/', i) + 2; out.append(('comment', s[i:j])); i = j; continue
        if s[i].isspace(): j = i
        while i < n and s[i].isspace(): i += 1
        if i >= n: break
        if s.startswith('/*', i): continue
        b = s.index('{', i); pre = s[i:b]; depth, j = 0, b
        while True:
            if s.startswith('/*', j): j = s.index('*/', j) + 2; continue
            if s[j] == '{': depth += 1
            elif s[j] == '}':
                depth -= 1
                if depth == 0: break
            j += 1
        out.append((pre.strip(), s[b + 1:j])); i = j + 1
    return out

removed = []
def prune(s, indent=''):
    keep = []
    for pre, body in blocks(s):
        if pre == 'comment': keep.append(body); continue
        if pre.startswith('@media') or pre.startswith('@supports'):
            inner = prune(body, indent + '  ')
            if re.sub(r'/\*.*?\*/', '', inner, flags=re.S).strip(): keep.append(f'{pre}{{\n{inner}\n}}')
            continue
        if pre.startswith('@'): keep.append(f'{pre}{{{body}}}'); continue
        sels = [x.strip() for x in pre.split(',')]
        if all(dead(x) for x in sels): removed.append(pre[:90]); continue
        keep.append(f'{indent}{pre}{{{body}}}')
    return '\n'.join(keep)

src = css_path.read_text(encoding='utf-8')
new = prune(src)
print(f'{len(removed)} rules removed, {len(src)/1024:.0f} KB -> {len(new)/1024:.0f} KB')
for r in removed[:400]: print('  -', r)
if not dry: css_path.write_text(new + '\n', encoding='utf-8')
