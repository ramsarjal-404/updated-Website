# Puts the voice assistant loader (assets/voice-agent.js) on every page. Safe to re-run after any build.
# usage: python3 -I tools/add_voice_agent.py <site root>
import sys, pathlib
root = pathlib.Path(sys.argv[1]); TAG = '<script src="assets/voice-agent.js?v=13" defer></script>'
SKIP = {'index.backup-before-ai-era.html', 'preview-all-posts-options.html'}
n = 0
for p in sorted(root.glob('*.html')):
    if p.name in SKIP: continue
    s = p.read_text(encoding='utf-8')
    if 'assets/voice-agent.js' in s or '</body>' not in s: continue
    i = s.rindex('</body>'); p.write_text(s[:i] + TAG + '\n' + s[i:], encoding='utf-8'); n += 1
print('pages given the voice assistant:', n)
