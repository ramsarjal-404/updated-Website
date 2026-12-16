"""Copy every image the site loads from lepide.com into the repo and point the pages at the copies.

Why: pages used to hotlink about 4,250 images (blog and how-to images, team photos, story banners,
icons) from https://www.lepide.com/. When that server stopped answering HTTPS, every one of them
went blank on the redesign. Local copies keep the site whole whatever the old server does.

Usage (from the repo root, preview server not needed):
    python -I tools/selfhost_images.py . download   # fetch what is missing into assets/lp/ (safe to re-run)
    python -I tools/selfhost_images.py . rewrite    # point pages, CSS and JS at the local copies
    python -I tools/selfhost_images.py . status     # how many are downloaded / still remote

The copy keeps the original path: https://www.lepide.com/blog/wp-content/x.png -> assets/lp/blog/wp-content/x.png.
Only links whose file was downloaded are rewritten, so a partial download never breaks a page.
Re-run both steps after any builder script writes new lepide.com image links into pages.
"""
import hashlib, json, os, re, sys, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

root = Path(sys.argv[1]).resolve()
mode = sys.argv[2] if len(sys.argv) > 2 else 'status'
sys.stdout.reconfigure(encoding='utf8')

LOCAL = root / 'assets' / 'lp'
URL = re.compile(r'''(?:https?:)?//(?:www\.)?lepide\.com/([^"'\s()<>,]+?\.(?:jpe?g|png|webp|svg|gif))(?=[?#"'\s()<>,])''', re.I)
FAILED = LOCAL / '_failed.json'


def files():
    yield from sorted(root.glob('*.html'))
    for ext in ('css', 'js'):
        yield from sorted((root / 'assets').rglob(f'*.{ext}'))


def local_rel(path):
    """Path under assets/lp/ for a lepide.com path. The old server tells Figure-1.png and figure-1.png apart;
    Windows and git on Windows do not, so a path with capitals gets a short tag from its exact spelling."""
    if path == path.lower():
        return path
    stem, dot, ext = path.rpartition('.')
    return f'{stem}-u{hashlib.md5(path.encode()).hexdigest()[:6]}.{ext}'


def local_file(path):
    return LOCAL / urllib.parse.unquote(local_rel(path))


def collect():
    paths = set()
    for f in files():
        paths.update(m.group(1) for m in URL.finditer(f.read_text(encoding='utf8', errors='ignore')))
    return sorted(paths)


def fetch(path):
    dest = local_file(path)
    if dest.exists() and dest.stat().st_size:
        return path, 'have'
    url = 'https://www.lepide.com/' + path
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (site image copy)'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                ctype = r.headers.get('Content-Type', '')
                data = r.read()
            if not (ctype.startswith('image/') or path.lower().endswith('.svg') and b'<svg' in data[:2000]):
                return path, f'not an image ({ctype})'
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            return path, 'ok'
        except urllib.error.HTTPError as e:
            return path, f'HTTP {e.code}'
        except Exception as e:
            err = str(e)[:80]
            time.sleep(2 * (attempt + 1))
    return path, err


def download():
    paths = collect()
    print(len(paths), 'image links')
    failed, done = {}, 0
    with ThreadPoolExecutor(8) as ex:
        for i, (path, res) in enumerate(ex.map(fetch, paths), 1):
            if res in ('ok', 'have'):
                done += 1
            else:
                failed[path] = res
            if i % 250 == 0:
                print(f'{i}/{len(paths)}  have {done}  failed {len(failed)}', flush=True)
    LOCAL.mkdir(parents=True, exist_ok=True)
    FAILED.write_text(json.dumps(failed, indent=1), encoding='utf8')
    print(f'done: {done} local, {len(failed)} failed (see {FAILED.relative_to(root)})')


def rewrite():
    changed = swapped = 0
    for f in files():
        s = f.read_text(encoding='utf8')
        # CSS url() resolves from the stylesheet; paths in JS and HTML resolve from the page (all pages sit at the root)
        base = Path(os.path.relpath(LOCAL, f.parent if f.suffix == '.css' else root)).as_posix()
        n = 0

        def sub(m):
            nonlocal n
            if not local_file(m.group(1)).exists():
                return m.group(0)
            n += 1
            return f'{base}/{local_rel(m.group(1))}'
        s2 = URL.sub(sub, s)
        if n:
            f.write_text(s2, encoding='utf8', newline='')
            changed += 1
            swapped += n
    print(f'{swapped} links in {changed} files now point at assets/lp/')


def status():
    paths = collect()
    have = sum(local_file(p).exists() for p in paths)
    size = sum(p.stat().st_size for p in LOCAL.rglob('*') if p.is_file()) if LOCAL.exists() else 0
    print(f'{len(paths)} remote image links still in pages; {have} of them downloaded; assets/lp is {size / 1e6:.1f} MB')


{'download': download, 'rewrite': rewrite, 'status': status}[mode]()
