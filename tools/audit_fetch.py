"""Content audit, step 2: fetch each mapped live page once into audit/cache/ (4 at a time, polite pauses, retries).
usage: python -I tools/audit_fetch.py <site root>"""
import sys, json, pathlib, hashlib, time, urllib.request, concurrent.futures as cf
root = pathlib.Path(sys.argv[1]); cache = root / 'audit/cache'; cache.mkdir(parents=True, exist_ok=True)
m = json.loads((root / 'audit/map.json').read_text(encoding='utf-8'))
def get(item):
    page, url = item
    f = cache / (pathlib.Path(page).stem + '.html')
    if f.exists() and f.stat().st_size > 500: return page, 'cached'
    for a in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Lepide site content audit)'}), timeout=45)
            f.write_bytes(r.read()); time.sleep(.25); return page, r.status
        except Exception as e:
            err = str(e); time.sleep(2 * (a + 1))
    return page, 'FAIL ' + err[:80]
fails = []
with cf.ThreadPoolExecutor(4) as ex:
    for i, (p, st) in enumerate(ex.map(get, m.items())):
        if str(st).startswith('FAIL') or st not in ('cached', 200): fails.append((p, st))
        if i % 200 == 0: print(i, flush=True)
print('done', len(m), 'failures', len(fails)); [print(' ', f) for f in fails[:30]]
