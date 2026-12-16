# Reviews the latest real VOICE call with the Lepide assistant: what was said, how long each reply took to start,
# interruptions, tool use and phrases that sound robotic when spoken. Read-only; prints to the terminal only (no file),
# because transcripts contain visitors' words. usage: python3 -I tools/call_review.py <site root> [how many calls, default 1]
import sys, json, re, pathlib, subprocess, urllib.request
root = pathlib.Path(sys.argv[1]); n = int(sys.argv[2]) if len(sys.argv) > 2 else 1
k = subprocess.run(['osascript', '-e', 'text returned of (display dialog "Paste your ElevenLabs API key (it starts with sk_)" default answer "" with hidden answer with title "Lepide voice assistant" buttons {"Cancel", "Continue"} default button "Continue")'], capture_output=True, text=True).stdout.strip()
if not k.startswith('sk_'): sys.exit('No key entered.')
AGENT = re.search(r"const AGENT_ID = '([^']*)';", (root / 'assets/voice-agent.js').read_text()).group(1)
get = lambda p: json.loads(urllib.request.urlopen(urllib.request.Request('https://api.elevenlabs.io' + p, headers={'xi-api-key': k}), timeout=60).read())
ROBOTIC = {'symbol >': r'>', 'semicolon': r';', 'slash': r'\w/\w', 'parentheses': r'\(', 'markdown or list': r'\*\*|(^|\n)\s*([-*•]|\d+\.)\s',
           'long number': r'\b\d{4,}\b', 'e.g./i.e./etc': r'\b(e\.g\.|i\.e\.|etc\.)', 'url': r'https?://|www\.|\.com\b'}
convs = get(f'/v1/convai/conversations?agent_id={AGENT}&page_size=30').get('conversations', [])
shown = 0
for c in convs:
    full = get(f"/v1/convai/conversations/{c['conversation_id']}")
    dyn = ((full.get('conversation_initiation_client_data') or {}).get('dynamic_variables') or {})
    if dyn.get('visitor_source') == 'test': continue
    meta = full.get('metadata') or {}
    tr = full.get('transcript') or []
    voice = meta.get('text_only') is False or any((t.get('source_medium') or '') == 'audio' for t in tr) or full.get('has_audio')
    print('=' * 70)
    print('call', c['conversation_id'], '| started', meta.get('start_time_unix_secs'), '| length', meta.get('call_duration_secs'), 's',
          '| voice' if voice else '| text chat', '| ended by', meta.get('termination_reason'))
    if shown == 0 and tr: print('turn fields:', sorted(tr[0].keys()), '| metric names:', sorted(((tr[-1].get('conversation_turn_metrics') or {}).get('metrics') or {}).keys()))
    for t in tr:
        msg = (t.get('message') or '').strip()
        m = ((t.get('conversation_turn_metrics') or {}).get('metrics') or {})
        lat = ', '.join(f"{name.replace('convai_', '').replace('_service', '')} {v.get('elapsed_time', 0):.2f}s" for name, v in m.items() if isinstance(v, dict) and 'elapsed_time' in v)
        flags = [name for name, p in ROBOTIC.items() if t.get('role') == 'agent' and re.search(p, msg, re.M)]
        words = len(msg.split())
        tools = [x.get('tool_name') for x in (t.get('tool_calls') or [])]
        print(f"\n[{t.get('time_in_call_secs')}s] {t.get('role')}{' (INTERRUPTED)' if t.get('interrupted') else ''}: {msg}")
        if t.get('role') == 'agent':
            print(f"   {words} words" + (f" | timing: {lat}" if lat else '') + (f" | tools: {tools}" if tools else '') + (f" | sounds robotic: {flags}" if flags else '') + (' | LONG for speech' if words > 60 else ''))
    shown += 1
    if shown >= n: break
if not shown: print('No real calls yet. Make a short voice call on the site first.')
