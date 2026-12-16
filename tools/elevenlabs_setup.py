# Creates the Lepide voice agent in your ElevenLabs account and wires it into the site.
#   1. uploads agent/knowledge/*.md to the agent knowledge base
#   2. creates the agent with agent/system-prompt.md and agent/first-message.txt
#   3. writes the new agent id into assets/voice-agent.js, which shows the widget on every page
# Run it yourself, with your own key in the environment (the key is never written to disk):
#   ELEVENLABS_API_KEY=... python3 -I tools/elevenlabs_setup.py <site root> [allowed-domain ...]
# e.g.  ELEVENLABS_API_KEY=... python3 -I tools/elevenlabs_setup.py . www.lepide.com localhost
import sys, os, json, re, pathlib, uuid, urllib.request, urllib.error
root = pathlib.Path(sys.argv[1]); domains = sys.argv[2:]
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
API = 'https://api.elevenlabs.io'

def call(method, path, body=None, files=None):
    headers = {'xi-api-key': KEY}
    if files:
        b = uuid.uuid4().hex; parts = []
        for k, (fname, data) in files.items():
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{fname}"\r\nContent-Type: text/markdown\r\n\r\n'.encode() + data + b'\r\n')
        for k, v in (body or {}).items():
            parts.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        data = b''.join(parts) + f'--{b}--\r\n'.encode(); headers['Content-Type'] = f'multipart/form-data; boundary={b}'
    else:
        data = json.dumps(body).encode() if body is not None else None; headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(API + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=180) as r: return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        sys.exit(f'{method} {path} failed: {e.code} {e.read().decode(errors="replace")[:800]}')

docs = []
for p in sorted((root / 'agent/knowledge').glob('*.md')):
    r = call('POST', '/v1/convai/knowledge-base/file', {'name': p.stem}, {'file': (p.name, p.read_bytes())})
    docs.append({'type': 'file', 'id': r['id'], 'name': p.stem, 'usage_mode': 'auto'}); print('uploaded', p.name, r['id'])

body = {
    'name': 'Lepide website assistant',
    'tags': ['lepide', 'website'],
    'conversation_config': {'agent': {
        'first_message': (root / 'agent/first-message.txt').read_text(encoding='utf-8').strip(),
        'language': 'en',
        'prompt': {'prompt': (root / 'agent/system-prompt.md').read_text(encoding='utf-8'), 'knowledge_base': docs, 'rag': {'enabled': True}},
    }},
    'platform_settings': {
        'auth': {'enable_auth': False, 'allowlist': [{'hostname': d} for d in domains]},
        'widget': {'variant': 'compact', 'placement': 'bottom-right', 'avatar': {'type': 'orb', 'color_1': '#1C4599', 'color_2': '#8FC6EC'}},
    },
}
agent = call('POST', '/v1/convai/agents/create', body)['agent_id']; print('agent created:', agent)

js = root / 'assets/voice-agent.js'; s = js.read_text(encoding='utf-8')
s = re.sub(r"const AGENT_ID = '[^']*';", f"const AGENT_ID = '{agent}';", s, count=1); js.write_text(s, encoding='utf-8')
print('assets/voice-agent.js now points at', agent, '- reload any page to talk to it.')
