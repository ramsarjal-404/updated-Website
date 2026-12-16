"""Content audit fix: two blog posts have a self-assessment that the import broke (it kept the widget's labels as loose
text and dropped the questions). Rebuild it from the live page's own config (audit/cache/, data-assessment-config):
the questions are real HTML (readable without JavaScript), with Yes / No / Not sure answers that assets/detail.js
scores, plus the live scoring note and disclaimer.   usage: python -I tools/restore_assessments.py <site root>"""
import sys, re, html, json, pathlib
root = pathlib.Path(sys.argv[1])
PAGES = ['blog-how-to-identify-what-sensitive-data-copilot-can-access.html', 'blog-review-and-clean-up-over-permissioned-users-and-groups.html']
for page in PAGES:
    live = (root / 'audit/cache' / page).read_text(encoding='utf-8', errors='replace')
    cfg = json.loads(html.unescape(re.search(r'data-assessment-config="([^"]+)"', live).group(1)))
    p = root / page; s = p.read_text(encoding='utf-8')
    m = re.search(r'(<h2 id="[^"]+">\s*' + re.escape(cfg['title'].strip()) + r'</h2>)\s*Your score\s*<strong>0/\d+</strong>\s*\d+ of \d+ answered\s*In progress\s*', s)
    assert m, page
    n = len(cfg['questions'])
    qs = ''.join(f'<li><p>{html.escape(q)}</p><div class="dx-as-opts" role="radiogroup" aria-label="{html.escape(q, quote=True)}">'
                 + ''.join(f'<label><input type="radio" name="as{i}" value="{v}"><span>{t}</span></label>' for v, t in (('1', 'Yes'), ('0', 'No'), ('0n', 'Not sure')))
                 + '</div></li>' for i, q in enumerate(cfg['questions']))
    block = (f'{m.group(1)}<div class="dx-assess" data-assess>'
             f'<p class="dx-as-note">{html.escape(cfg["scoring_note"])}</p><ol class="dx-as-list">{qs}</ol>'
             f'<p class="dx-as-score" aria-live="polite">Your score <strong>0/{n}</strong> <span>0 of {n} answered</span></p>'
             f'<p class="dx-as-disc">{html.escape(cfg["disclaimer"])}</p></div>\n')
    s = s[:m.start()] + block + s[m.end():]
    p.write_text(s, encoding='utf-8'); print(page, n, 'questions')

css = root / 'assets/detail.css'; c = css.read_text(encoding='utf-8')
if '.dx-assess' not in c:
    c += '''
/* self-assessment in articles (tools/restore_assessments.py) */
.dx-assess{margin:20px 0 32px; padding:24px; border-radius:16px; background:#EEF5FC; box-shadow:0 0 0 1px #D9E2EC}
.dx-as-note,.dx-as-disc{margin:0; font-size:14px; color:var(--c-slate,#334155)}
.dx-as-disc{margin-top:12px; font-size:13px}
.dx-as-list{margin:16px 0 0; padding-left:22px; display:grid; gap:14px}
.dx-as-list li p{margin:0 0 8px; font-weight:600; color:#102447}
.dx-as-opts{display:flex; flex-wrap:wrap; gap:8px}
.dx-as-opts label{display:inline-flex; align-items:center; gap:6px; padding:6px 12px; border-radius:50px; background:#fff; box-shadow:0 0 0 1px #D9E2EC; font-size:14px; cursor:pointer}
.dx-as-opts input{accent-color:#1C4599; margin:0}
.dx-as-opts label:has(input:checked){box-shadow:0 0 0 1.5px #1C4599}
.dx-as-score{margin:18px 0 0; font-size:16px; color:#102447} .dx-as-score span{margin-left:8px; font-size:14px; color:var(--c-muted,#627188)}
'''
    css.write_text(c, encoding='utf-8')
js = root / 'assets/detail.js'; j = js.read_text(encoding='utf-8')
if 'data-assess' not in j:
    j += '''
/* self-assessment: each Yes = 1 point (tools/restore_assessments.py) */
document.querySelectorAll('[data-assess]').forEach(box => {
  const qs = box.querySelectorAll('.dx-as-list > li'), out = box.querySelector('.dx-as-score');
  box.addEventListener('change', () => {
    let score = 0, answered = 0;
    qs.forEach(li => { const v = li.querySelector('input:checked'); if (v) { answered++; if (v.value === '1') score++; } });
    out.innerHTML = `Your score <strong>${score}/${qs.length}</strong> <span>${answered} of ${qs.length} answered</span>`;
  });
});
'''
    js.write_text(j, encoding='utf-8')
print('css/js ok')
