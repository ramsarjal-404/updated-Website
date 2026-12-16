# Shows where the ElevenLabs credits go: plan usage, and the Lepide assistant's conversations split into
# automated tests, voice calls and text chats, with their cost. Read-only, prints only (no file, no transcripts).
# usage: python3 -I tools/credit_report.py <site root> [days, default 7]
import sys, json, re, time, pathlib, subprocess, urllib.request, collections, datetime
root = pathlib.Path(sys.argv[1]); days = int(sys.argv[2]) if len(sys.argv) > 2 else 7
k = subprocess.run(['osascript', '-e', 'text returned of (display dialog "Paste your ElevenLabs API key (it starts with sk_)" default answer "" with hidden answer with title "Lepide voice assistant" buttons {"Cancel", "Continue"} default button "Continue")'], capture_output=True, text=True).stdout.strip()
if not k.startswith('sk_'): sys.exit('No key entered.')
AGENT = re.search(r"const AGENT_ID = '([^']*)';", (root / 'assets/voice-agent.js').read_text()).group(1)
get = lambda p: json.loads(urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io' + p, headers={'xi-api-key': k}), timeout=60).read())
s = get('/v1/user/subscription')
used, limit = s.get('character_count'), s.get('character_limit')
reset = s.get('next_character_count_reset_unix')
print(f"plan: {s.get('tier')} | credits used {used:,} of {limit:,} ({used / max(limit, 1):.0%})" + (f" | resets {datetime.date.fromtimestamp(reset)}" if reset else ''))
since = time.time() - days * 86400
convs, cursor = [], None
while True:
    page = get(f'/v1/convai/conversations?agent_id={AGENT}&page_size=100' + (f'&cursor={cursor}' if cursor else ''))
    batch = [c for c in page.get('conversations', []) if c.get('start_time_unix_secs', 0) >= since]
    convs += batch
    cursor = page.get('next_cursor')
    if not page.get('has_more') or len(batch) < len(page.get('conversations', [])): break
groups = collections.defaultdict(lambda: {'n': 0, 'secs': 0, 'cost': 0, 'llm': 0.0})
first_fields = None
for c in convs:
    full = get(f"/v1/convai/conversations/{c['conversation_id']}")
    meta = full.get('metadata') or {}
    if first_fields is None: first_fields = sorted(meta.keys())
    dyn = ((full.get('conversation_initiation_client_data') or {}).get('dynamic_variables') or {})
    tr = full.get('transcript') or []
    voice = any((t.get('source_medium') or '') == 'audio' for t in tr if t.get('role') == 'user')
    kind = 'automated tests' if dyn.get('visitor_source') == 'test' else ('voice calls' if voice else 'text chats')
    g = groups[kind]; g['n'] += 1; g['secs'] += meta.get('call_duration_secs') or 0
    g['cost'] += meta.get('cost') or 0
    g['llm'] += ((meta.get('charging') or {}).get('llm_price') or 0)
print(f"\nLepide assistant, last {days} days: {len(convs)} conversations")
total = sum(g['cost'] for g in groups.values()) or 1
for kind, g in sorted(groups.items(), key=lambda x: -x[1]['cost']):
    print(f"  {kind:16} {g['n']:4} conversations | {g['secs'] / 60:6.1f} min | {g['cost']:8,} credits ({g['cost'] / total:.0%})"
          + (f" | about {g['cost'] // max(g['n'], 1):,} each" if g['n'] else '') + (f" | LLM ${g['llm']:.3f}" if g['llm'] else ''))
print('\n(metadata fields seen:', first_fields, ')')
