# Applies the assistant's voice and conversation behaviour to the live agent, quickly (no knowledge upload):
# agent/account.json voice_id and voice, agent/conversation.json (turn-taking, fillers, keywords) and the system prompt text.
# usage: python3 -I tools/elevenlabs_voice.py <site root>     (asks for the key in a hidden Mac pop-up)
import sys, json, re, pathlib, subprocess, urllib.request, urllib.error
root = pathlib.Path(sys.argv[1])
k = subprocess.run(['osascript', '-e', 'text returned of (display dialog "Paste your ElevenLabs API key (it starts with sk_)" default answer "" with hidden answer with title "Lepide voice assistant" buttons {"Cancel", "Continue"} default button "Continue")'], capture_output=True, text=True).stdout.strip()
if not k.startswith('sk_'): sys.exit('No key entered.')
AGENT = re.search(r"const AGENT_ID = '([^']*)';", (root / 'assets/voice-agent.js').read_text()).group(1)
acct = json.loads((root / 'agent/account.json').read_text()); v = acct.get('voice') or {}
def call(m, p, b=None):
    r = urllib.request.Request('https://api.elevenlabs.io' + p, data=json.dumps(b).encode() if b is not None else None, method=m,
                               headers={'xi-api-key': k, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: return json.loads(x.read() or b'{}')
    except urllib.error.HTTPError as e: sys.exit(f'{m} {p} refused: {e.code} {e.read().decode(errors="replace")[:1500]}')
model = v.get('model')
if not model and v.get('model_name'):
    want = re.sub(r'[^a-z0-9]', '', v['model_name'].lower())
    models = call('GET', '/v1/models')
    hit = [m for m in models if want in re.sub(r'[^a-z0-9]', '', (m.get('name') or '').lower()) or want in re.sub(r'[^a-z0-9]', '', m['model_id'])]
    print('models on this account:', ', '.join(f"{m.get('name')} = {m['model_id']}" for m in models))
    if hit: model = hit[0]['model_id']
    else: print('note: no model called', v['model_name'], '- keeping the current one')
tts = {'voice_id': acct['voice_id']}
booking = json.loads((root / 'agent/booking.json').read_text())
prompt = (root / 'agent/system-prompt.md').read_text()
if booking.get('enabled') and booking.get('hubspot_slug') and booking.get('secret_id'): prompt += (root / 'agent/booking-prompt.md').read_text()
if booking.get('lead_capture') and booking.get('secret_id'): prompt += (root / 'agent/lead-prompt.md').read_text()
extra = {'agent': {'prompt': {'prompt': prompt}}}
cv = root / 'agent/conversation.json'
if cv.exists():
    c = json.loads(cv.read_text())
    for key in ('turn', 'asr', 'conversation'):
        if c.get(key): extra[key] = c[key]
if model: tts['model_id'] = model
for key in ('expressive_mode', 'suggested_audio_tags', 'stability', 'similarity_boost', 'speed'):
    if key in v: tts[key] = v[key]
# audio tags are objects; ElevenLabs names the fields it needs, so learn them from its answer (the tag text goes in the first)
fields = acct.get('voice', {}).get('audio_tag_fields') or []
for attempt in range(6):
    if 'suggested_audio_tags' in v:
        tts['suggested_audio_tags'] = [({f: (t if i == 0 else '') for i, f in enumerate(fields)}) for t in v['suggested_audio_tags']]
    r = urllib.request.Request('https://api.elevenlabs.io' + f'/v1/convai/agents/{AGENT}', method='PATCH',
            data=json.dumps({'conversation_config': {'tts': tts, **extra}, **({'platform_settings': {'call_limits': c['call_limits']}} if cv.exists() and c.get('call_limits') else {})}).encode(), headers={'xi-api-key': k, 'Content-Type': 'application/json'})
    try:
        urllib.request.urlopen(r, timeout=60).read(); break
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors='replace'); m = re.search(r'suggested_audio_tags\.0\.(\w+)', body)
        if m and m.group(1) not in fields: fields.append(m.group(1)); print('audio tags need the field:', m.group(1)); continue
        if not fields and 'SuggestedAudioTag' in body: fields.append('tag'); continue
        sys.exit(f'update refused: {e.code} {body[:1500]}')
else: sys.exit('could not work out the audio tag format')
if fields: print('audio tag fields used:', fields)
agent_now = call('GET', f'/v1/convai/agents/{AGENT}'); full = agent_now['conversation_config']; now = full['tts']
print('limits: end call after', (full.get('turn') or {}).get('silence_end_call_timeout'), 's silence | longest call', (full.get('conversation') or {}).get('max_duration_seconds'), 's | call limits', (agent_now.get('platform_settings') or {}).get('call_limits'))
turn = full.get('turn') or {}; sto = turn.get('soft_timeout_config') or {}
print('turn timeout:', turn.get('turn_timeout'), '| speculative:', turn.get('speculative_turn'), '| filler after:', sto.get('timeout_seconds'), 's', '(generated)' if sto.get('use_llm_generated_message') else '')
print('keywords:', len((full.get('asr') or {}).get('keywords') or []), '| prompt has talk-first rule:', 'Talk first, then show' in full['agent']['prompt']['prompt'])
print('voice:', now.get('voice_id'), '| model:', now.get('model_id'), '| expressive:', now.get('expressive_mode'))
print('audio tags:', now.get('suggested_audio_tags'))
print('stability:', now.get('stability'), '| similarity:', now.get('similarity_boost'))
pr = full['agent']['prompt']
print('kept: knowledge files', len(pr.get('knowledge_base') or []), '| tools', len(pr.get('tool_ids') or []), '| llm', pr.get('llm'))
