# Creates or updates the Lepide voice agent so it matches everything in agent/ (one command for both).
# With a NEW ElevenLabs account or key it rebuilds the whole agent there and points the website at it.
# After the knowledge or instructions change:
# uploads agent/knowledge/*.md again (lepide-core-facts.md in "prompt" mode, so it is always in mind),
# re-applies agent/system-prompt.md and agent/first-message.txt, then deletes the documents it replaced.
# Run it yourself with your key in the environment:
#   python3 -I tools/build_agent_kb.py .   (with the bs4 venv)   then
#   ELEVENLABS_API_KEY=... python3 -I tools/elevenlabs_sync.py <site root>
import sys, os, json, re, pathlib, uuid, urllib.request, urllib.error
root = pathlib.Path(sys.argv[1])
def ask_key():
    """The key from the environment, or a hidden Mac pop-up (so it never lands in the terminal or shell history)."""
    k = os.environ.get('ELEVENLABS_API_KEY', '').strip()
    if k: return k
    import subprocess, getpass
    try:
        k = subprocess.run(['osascript', '-e', 'text returned of (display dialog "Paste your ElevenLabs API key (it starts with sk_)" '
                            'default answer "" with hidden answer with title "Lepide voice assistant" buttons {"Cancel", "Continue"} default button "Continue")'],
                           capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        k = getpass.getpass('ElevenLabs API key (hidden): ').strip()
    if not k.startswith('sk_'): sys.exit('That is not an API key: keys start with sk_ and are shown once, when the key is created.')
    return k
KEY = ask_key()
_m = re.search(r"const AGENT_ID = '([^']*)';", (root / 'assets/voice-agent.js').read_text(encoding='utf-8'))
AGENT = (_m.group(1) if _m else '') or 'none'   # 'none' (or an id from another account) makes the script create the agent
API = 'https://api.elevenlabs.io'

def call(method, path, body=None, files=None, ok_fail=False):
    headers = {'xi-api-key': KEY}
    if files:
        b = uuid.uuid4().hex; parts = []
        for k, f in files.items():
            fname, data, ctype = f if len(f) == 3 else (*f, 'text/markdown')
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{fname}"\r\nContent-Type: {ctype}\r\n\r\n'.encode() + data + b'\r\n')
        for k, v in (body or {}).items():
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        data = b''.join(parts) + f'--{b}--\r\n'.encode(); headers['Content-Type'] = f'multipart/form-data; boundary={b}'
    else:
        data = json.dumps(body).encode() if body is not None else None; headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(API + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=180) as r: return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        msg = f'{method} {path} failed: {e.code} {e.read().decode(errors="replace")[:800]}'
        if ok_fail: print('note:', msg); return None
        sys.exit(msg)

acct = json.loads((root / 'agent/account.json').read_text(encoding='utf-8'))
old = call('GET', f'/v1/convai/agents/{AGENT}', ok_fail=True)
if not old:
    # a different ElevenLabs account (or the agent was deleted): create a fresh agent here, then apply everything below to it
    print('This ElevenLabs account has no Lepide agent yet - creating one and copying everything across.')
    AGENT = call('POST', '/v1/convai/agents/create', {'name': acct['agent_name'], 'tags': ['lepide', 'website'],
        'conversation_config': {'tts': {'model_id': 'eleven_flash_v2'}, 'agent': {'language': 'en',
            'first_message': (root / 'agent/first-message.txt').read_text(encoding='utf-8').strip(),
            'prompt': {'prompt': (root / 'agent/system-prompt.md').read_text(encoding='utf-8')}}}})['agent_id']
    js = root / 'assets/voice-agent.js'
    js.write_text(re.sub(r"const AGENT_ID = '[^']*';", f"const AGENT_ID = '{AGENT}';", js.read_text(encoding='utf-8'), count=1), encoding='utf-8')
    # browsers must fetch the loader again to see the new id
    for page in root.glob('*.html'):
        t = page.read_text(encoding='utf-8')
        t2 = re.sub(r'assets/voice-agent\.js\?v=(\d+)', lambda m: f'assets/voice-agent.js?v={int(m.group(1)) + 1}', t)
        if t2 != t: page.write_text(t2, encoding='utf-8')
    ab = root / 'tools/add_voice_agent.py'
    ab.write_text(re.sub(r'voice-agent\.js\?v=(\d+)', lambda m: f'voice-agent.js?v={int(m.group(1)) + 1}', ab.read_text(encoding='utf-8')), encoding='utf-8')
    print('new agent:', AGENT, '- the website now points at it')
    # the HubSpot secret lived in the old account
    bpath = root / 'agent/booking.json'; bk = json.loads(bpath.read_text(encoding='utf-8'))
    if bk.get('secret_id'):
        bk['secret_id'] = ''; bk['enabled'] = False; bpath.write_text(json.dumps(bk, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        print('booking switched off: run tools/hubspot_secret.py to store the HubSpot token in this account, then enable it again')
    old = {}
old_ids = [d['id'] for d in (((old.get('conversation_config') or {}).get('agent') or {}).get('prompt') or {}).get('knowledge_base') or []]

# how the voice says "Lepide" (agent/pronunciation.json); the written text keeps the spelling.
# Needs the key permission "Pronunciation dictionaries: write"; without it the agent is still updated, just without this.
pron = json.loads((root / 'agent/pronunciation.json').read_text(encoding='utf-8'))['rules']
d = call('POST', '/v1/pronunciation-dictionaries/add-from-rules', {'name': f'Lepide pronunciation {uuid.uuid4().hex[:6]}',
         'rules': [{'type': 'alias', 'string_to_replace': r['word'], 'alias': r['alias']} for r in pron]}, ok_fail=True)
if d: print('pronunciation dictionary:', d['id'], f"({pron[0]['word']} -> {pron[0]['alias']})")
else: print('pronunciation skipped: give the key the "Pronunciation dictionaries: write" permission and run this again')

docs = []
for p in sorted((root / 'agent/knowledge').glob('*.md')):
    r = call('POST', '/v1/convai/knowledge-base/file', {'name': p.stem}, {'file': (p.name, p.read_bytes())})
    mode = 'prompt' if p.stem == 'lepide-core-facts' else 'auto'
    docs.append({'type': 'file', 'id': r['id'], 'name': p.stem, 'usage_mode': mode}); print('uploaded', p.name, f'({mode})')

# browser actions (agent/tools.json): created once as ElevenLabs tools and reused by name, then attached to the agent
tool_ids, inline_tools = [], []
booking = json.loads((root / 'agent/booking.json').read_text(encoding='utf-8'))
book_on = bool(booking.get('enabled') and booking.get('hubspot_slug') and booking.get('secret_id'))
all_tools = json.loads((root / 'agent/tools.json').read_text(encoding='utf-8'))['tools']
if book_on:
    HS = 'https://api.hubapi.com/scheduler/v3/meetings/meeting-links/book'
    auth = {'Authorization': {'secret_id': booking['secret_id']}}
    tz = {'type': 'string', 'dynamic_variable': 'visitor_timezone'}
    all_tools += [
        {'type': 'webhook', 'name': 'get_meeting_slots', 'response_timeout_secs': 20,
         'description': 'Lists free 30-minute meeting slots with the Lepide team. Returns linkAvailability with startMillisUtc and endMillisUtc for each slot.',
         'api_schema': {'url': f"{HS}/{booking['hubspot_slug']}", 'method': 'GET', 'request_headers': auth,
                        'query_params_schema': {'properties': {'timezone': tz,
                            'monthOffset': {'type': 'integer', 'description': '0 for the current month, 1 for next month, 2 for the month after.'}},
                            'required': ['timezone']}}},
        {'type': 'webhook', 'name': 'book_meeting', 'response_timeout_secs': 30,
         'description': 'Books the chosen meeting slot after the visitor has agreed and confirmed their name, email and the time.',
         'api_schema': {'url': HS, 'method': 'POST', 'request_headers': auth,
                        'query_params_schema': {'properties': {'timezone': tz}, 'required': ['timezone']},
                        'request_body_schema': {'type': 'object', 'required': ['slug', 'firstName', 'lastName', 'email', 'startTime', 'duration', 'timezone', 'locale'],
                            'properties': {
                                'slug': {'type': 'string', 'constant_value': booking['hubspot_slug']},
                                'firstName': {'type': 'string', 'description': "The visitor's first name, as they confirmed it."},
                                'lastName': {'type': 'string', 'description': "The visitor's last name, as they confirmed it."},
                                'email': {'type': 'string', 'description': "The visitor's work email, spelled back and confirmed."},
                                'startTime': {'type': 'integer', 'description': 'The exact startMillisUtc of the slot the visitor chose, copied from get_meeting_slots.'},
                                'duration': {'type': 'integer', 'constant_value': booking['duration_minutes'] * 60000},
                                'timezone': tz,
                                'locale': {'type': 'string', 'constant_value': 'en-us'}}}}}]
lead_on = bool(booking.get('lead_capture') and booking.get('secret_id'))
if lead_on:
    all_tools.append({'type': 'webhook', 'name': 'send_to_sales', 'response_timeout_secs': 20,
        'description': "Creates a HubSpot contact for the Lepide sales team with the visitor's name, work email, company and question, after they agreed to it.",
        'api_schema': {'url': 'https://api.hubapi.com/crm/v3/objects/contacts', 'method': 'POST', 'request_headers': {'Authorization': {'secret_id': booking['secret_id']}},
            'request_body_schema': {'type': 'object', 'required': ['properties'], 'properties': {'properties': {'type': 'object', 'description': 'The contact details',
                'required': ['email', 'firstname', 'lastname', 'company', 'message', 'lifecyclestage'],
                'properties': {
                    'email': {'type': 'string', 'description': "The visitor's work email, spelled back and confirmed."},
                    'firstname': {'type': 'string', 'description': "The visitor's first name."},
                    'lastname': {'type': 'string', 'description': "The visitor's last name."},
                    'company': {'type': 'string', 'description': "The visitor's company."},
                    'message': {'type': 'string', 'description': "One or two sentences summarising what they want, then ' (sent by the Lepide website assistant)'."},
                    'lifecyclestage': {'type': 'string', 'constant_value': 'lead'}}}}}}})
for t in all_tools:
    have = call('GET', '/v1/convai/tools', ok_fail=True)
    found = next((x for x in (have or {}).get('tools', []) if (x.get('tool_config') or {}).get('name') == t['name']), None)
    r = (call('PATCH', f"/v1/convai/tools/{found['id']}", {'tool_config': t}, ok_fail=True) if found
         else call('POST', '/v1/convai/tools', {'tool_config': t}, ok_fail=True))
    if r and r.get('id'): tool_ids.append(r['id']); print('tool ready:', t['name'])
    else: inline_tools.append(t); print('tool attached inline:', t['name'])

conv = {'agent': {
    'first_message': (root / 'agent/first-message.txt').read_text(encoding='utf-8').strip(),
    'prompt': {'prompt': (root / 'agent/system-prompt.md').read_text(encoding='utf-8') + ((root / 'agent/booking-prompt.md').read_text(encoding='utf-8') if book_on else '') + ((root / 'agent/lead-prompt.md').read_text(encoding='utf-8') if lead_on else ''), 'knowledge_base': docs, 'rag': {'enabled': True}}}}
# other languages (agent/languages.json): a greeting per language, a multilingual voice model, and the widget's language menu
langs = json.loads((root / 'agent/languages.json').read_text(encoding='utf-8'))
conv['language_presets'] = {code: {'overrides': {'agent': {'first_message': hello, 'language': code}}} for code, hello in langs['languages'].items()}
conv['tts'] = {'model_id': langs['tts_model']}
if acct.get('voice_id'): conv['tts']['voice_id'] = acct['voice_id']   # the assistant's voice (blank keeps the one set in ElevenLabs)
_v = acct.get('voice') or {}   # model, expressive mode, audio tags, stability... (same as tools/elevenlabs_voice.py)
if _v.get('model'): conv['tts']['model_id'] = _v['model']
for _k in ('expressive_mode', 'stability', 'similarity_boost', 'speed'):
    if _k in _v: conv['tts'][_k] = _v[_k]
if _v.get('suggested_audio_tags'): conv['tts']['suggested_audio_tags'] = [{'tag': t} for t in _v['suggested_audio_tags']]
if tool_ids: conv['agent']['prompt']['tool_ids'] = tool_ids
# turn-taking, slow-reply fillers and speech-recognition keywords (agent/conversation.json)
_cv = root / 'agent/conversation.json'
if _cv.exists():
    _c = json.loads(_cv.read_text(encoding='utf-8'))
    if _c.get('turn'): conv['turn'] = _c['turn']
    if _c.get('asr'): conv['asr'] = _c['asr']
    if _c.get('conversation'): conv['conversation'] = _c['conversation']
if acct.get('llm'): conv['agent']['prompt']['llm'] = acct['llm']   # if ElevenLabs rejects the name, its error lists the valid ones
# the widget always sends visitor_timezone, so the agent always declares it (with a default for tests in the dashboard)
conv['agent']['dynamic_variables'] = {'dynamic_variable_placeholders': {'visitor_timezone': booking.get('default_timezone', 'UTC'), 'visitor_source': 'website'}}
print('booking in conversation:', 'on (HubSpot ' + booking['hubspot_slug'] + ')' if book_on else 'off', '| lead capture:', 'on' if lead_on else 'off')
if inline_tools: conv['agent']['prompt']['tools'] = inline_tools
if d: conv['tts'] = {**conv.get('tts', {}), 'pronunciation_dictionary_locators': [{'pronunciation_dictionary_id': d['id'], 'version_id': d['version_id']}]}
# widget look and labels (agent/widget.json), merged into the agent's current widget settings
wcfg = json.loads((root / 'agent/widget.json').read_text(encoding='utf-8'))
widget = dict((old.get('platform_settings') or {}).get('widget') or {})
widget.update(wcfg['style'])
# the avatar: a local image (agent/widget.json avatar_file) uploaded to ElevenLabs, which hosts it for every domain
if wcfg.get('avatar_file'):
    img = root / wcfg['avatar_file']
    up = call('POST', f'/v1/convai/agents/{AGENT}/avatar', None, {'avatar_file': (img.name, img.read_bytes(), 'image/png')}, ok_fail=True)
    if up and up.get('avatar_url'):
        widget['avatar'] = {'type': 'image', 'url': up['avatar_url']}; print('avatar uploaded:', img.name)
    else: print('avatar upload skipped; keeping', widget.get('avatar', {}).get('type', 'orb'))
known = (widget.get('text_contents') or {})
texts = dict(known)
skipped = []
for k, v in wcfg['text'].items():
    if known and k not in known: skipped.append(k); continue
    texts[k] = v
widget['text_contents'] = texts
widget['supported_language_overrides'] = ['en'] + list(langs['languages'])
if skipped: print('widget text keys not recognised, skipped:', ', '.join(skipped), '| known keys:', ', '.join(sorted(known)))
# how long conversations are kept (agent/privacy.json), which the privacy policy states
priv = dict((old.get('platform_settings') or {}).get('privacy') or {})
priv.update({k: v for k, v in json.loads((root / 'agent/privacy.json').read_text(encoding='utf-8')).items() if not k.startswith('_')})
# let the widget switch the agent's language when the visitor picks one
ovr = dict((old.get('platform_settings') or {}).get('overrides') or {})
cco = dict(ovr.get('conversation_config_override') or {}); ag = dict(cco.get('agent') or {}); ag['language'] = True
cco['agent'] = ag; ovr['conversation_config_override'] = cco
auth_cfg = {'enable_auth': False, 'allowlist': [{'hostname': h} for h in acct['allowed_domains']]}
call('PATCH', f'/v1/convai/agents/{AGENT}', {'name': acct['agent_name'], 'conversation_config': conv, 'platform_settings': {'widget': widget, 'privacy': priv, 'overrides': ovr, 'auth': auth_cfg, **({'call_limits': _c['call_limits']} if _cv.exists() and _c.get('call_limits') else {})}})
print('languages:', ', '.join(['en'] + list(langs['languages'])), '| voice model', langs['tts_model'])
check = call('GET', f'/v1/convai/agents/{AGENT}', ok_fail=True) or {}
print('voice now:', ((check.get('conversation_config') or {}).get('tts') or {}).get('voice_id'))
print('conversation retention now:', ((check.get('platform_settings') or {}).get('privacy') or {}).get('retention_days'), 'days')
print('widget updated:', len(texts) - len(known) + len([k for k in wcfg['text'] if k in known]), 'labels set, Lepide blue style')
print('agent updated:', AGENT)

for i in old_ids:
    if call('DELETE', f'/v1/convai/knowledge-base/{i}', ok_fail=True) is not None: print('removed old document', i)

new_ids = {x['id'] for x in docs}; ours = {p.stem for p in (root / 'agent/knowledge').glob('*.md')}
listing = call('GET', '/v1/convai/knowledge-base?page_size=100', ok_fail=True) or {}
for doc in listing.get('documents', []):
    if doc.get('name') in ours and doc['id'] not in new_ids and doc['id'] not in old_ids:
        if call('DELETE', f"/v1/convai/knowledge-base/{doc['id']}", ok_fail=True) is not None: print('removed leftover document', doc['id'])
