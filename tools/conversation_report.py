# Reviews the assistant's recent conversations (ElevenLabs keeps them 30 days) and writes a report:
# how many, languages, what visitors asked, which questions it couldn't answer, and which pages and next steps it offered.
# The report holds visitors' own words, so it is kept out of git and deleted after 30 days, like the conversations.
# usage: python3 -I tools/conversation_report.py <site root> [days, default 7]
import sys, os, re, json, time, pathlib, subprocess, urllib.request, urllib.error, collections, datetime
root = pathlib.Path(sys.argv[1]); days = int(sys.argv[2]) if len(sys.argv) > 2 else 7

def ask_key():
    k = os.environ.get('ELEVENLABS_API_KEY', '').strip()
    if k: return k
    try:
        k = subprocess.run(['osascript', '-e', 'text returned of (display dialog "Paste your ElevenLabs API key (it starts with sk_)" '
                            'default answer "" with hidden answer with title "Lepide voice assistant" buttons {"Cancel", "Continue"} default button "Continue")'],
                           capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        import getpass; k = getpass.getpass('ElevenLabs API key (hidden): ').strip()
    if not k.startswith('sk_'): sys.exit('That is not an API key: keys start with sk_.')
    return k
KEY = ask_key()
AGENT = re.search(r"const AGENT_ID = '([^']*)';", (root / 'assets/voice-agent.js').read_text(encoding='utf-8')).group(1)

def get(path):
    req = urllib.request.Request('https://api.elevenlabs.io' + path, headers={'xi-api-key': KEY})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e: sys.exit(f'GET {path} failed: {e.code} {e.read().decode(errors="replace")[:400]}')

since = time.time() - days * 86400
convs, cursor = [], ''
while True:
    page = get(f'/v1/convai/conversations?agent_id={AGENT}&page_size=100' + (f'&cursor={cursor}' if cursor else ''))
    batch = page.get('conversations', [])
    convs += [c for c in batch if c.get('start_time_unix_secs', 0) >= since]
    if not page.get('has_more') or not batch or batch[-1].get('start_time_unix_secs', 0) < since: break
    cursor = page.get('next_cursor') or ''
print(f'{len(convs)} conversations in the last {days} days')

UNSURE = re.compile(r"(?i)don't have (that|this|those|the)|do not have (that|this)|not (in|part of) my knowledge|can't confirm|cannot confirm|not sure")
questions, unanswered, offtopic, tools, langs, modes, durations = [], [], [], collections.Counter(), collections.Counter(), collections.Counter(), []
tests = 0
for c in convs:
    d = get(f"/v1/convai/conversations/{c['conversation_id']}")
    dv = ((d.get('conversation_initiation_client_data') or {}).get('dynamic_variables') or {})
    if dv.get('visitor_source') == 'test': tests += 1; continue
    meta = d.get('metadata') or {}
    durations.append(meta.get('call_duration_secs') or c.get('call_duration_secs') or 0)
    langs[(meta.get('main_language') or (d.get('conversation_initiation_client_data') or {}).get('conversation_config_override', {}).get('agent', {}).get('language') or 'en')] += 1
    modes['text' if (meta.get('text_only') or not durations[-1]) else 'voice'] += 1
    tr = d.get('transcript') or []
    for i, t in enumerate(tr):
        for tc in (t.get('tool_calls') or []):
            name = tc.get('tool_name') or ''
            try: arg = json.loads(tc.get('params_as_json') or '{}').get('page', '')
            except Exception: arg = ''
            tools[f'{name}: {arg}' if arg else name] += 1
        if t.get('role') != 'user' or not (t.get('message') or '').strip(): continue
        q = t['message'].strip(); questions.append(q)
        reply = next((x.get('message') or '' for x in tr[i + 1:] if x.get('role') == 'agent' and x.get('message')), '')
        if re.search(r'(?i)only help with (questions about |anything about )?Lepide', reply): offtopic.append(q)
        elif UNSURE.search(reply): unanswered.append((q, reply[:220]))

def top(items, n=25):
    cnt = collections.Counter(re.sub(r'\s+', ' ', x.lower()).strip(' ?.!') for x in items)
    return cnt.most_common(n)

out = root / 'agent/reports'; out.mkdir(parents=True, exist_ok=True)
for old in out.glob('report-*.md'):        # same 30 days as the conversations themselves
    if time.time() - old.stat().st_mtime > 30 * 86400: old.unlink()
today = datetime.date.today().isoformat()
avg = (sum(durations) / len(durations)) if durations else 0
lines = [f'# Lepide assistant: conversation review, last {days} days ({today})', '',
         f'- Conversations: {len(convs) - tests} from visitors ({modes.get("voice", 0)} voice, {modes.get("text", 0)} text); {tests} automated test runs left out',
         f'- Visitor messages: {len(questions)}; average voice call length: {avg:.0f} s',
         f'- Languages: ' + (', '.join(f'{k} {v}' for k, v in langs.most_common()) or 'none'), '',
         '## Most asked', *[f'- {q} ({n}x)' for q, n in top(questions)], '',
         '## Questions it could not answer (gaps to fill in the knowledge)', *([f'- {q}\n  - reply: {r}' for q, r in unanswered] or ['- none']), '',
         '## Off-topic questions it declined', *([f'- {q}' for q in offtopic[:30]] or ['- none']), '',
         '## Pages and next steps it offered', *([f'- {k} ({n}x)' for k, n in tools.most_common()] or ['- none']), '']
path = out / f'report-{today}.md'; path.write_text('\n'.join(lines), encoding='utf-8')
print('report written:', path)
