# Stores your HubSpot private app token in ElevenLabs' secret store, so the assistant's booking tools can use it
# without it ever being written to disk or sent to a browser. Asks for both keys in hidden Mac pop-ups.
# usage: python3 -I tools/hubspot_secret.py <site root>
import sys, os, json, pathlib, subprocess, urllib.request, urllib.error
root = pathlib.Path(sys.argv[1]); cfg_path = root / 'agent/booking.json'

def ask(prompt, prefix):
    try:
        v = subprocess.run(['osascript', '-e', f'text returned of (display dialog "{prompt}" default answer "" with hidden answer '
                            'with title "Lepide voice assistant" buttons {"Cancel", "Continue"} default button "Continue")'],
                           capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        import getpass; v = getpass.getpass(prompt + ' (hidden): ').strip()
    if not v.startswith(prefix): sys.exit(f'That does not look right: it should start with {prefix}')
    return v

eleven = os.environ.get('ELEVENLABS_API_KEY', '').strip() or ask('Paste your ElevenLabs API key (it starts with sk_)', 'sk_')
hub = ask('Paste your HubSpot private app access token (it starts with pat-)', 'pat-')

def call(method, path, body):
    req = urllib.request.Request('https://api.elevenlabs.io' + path, data=json.dumps(body).encode(), method=method,
                                 headers={'xi-api-key': eleven, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e: sys.exit(f'{method} {path} failed: {e.code} {e.read().decode(errors="replace")[:600]}')

cfg = json.loads(cfg_path.read_text(encoding='utf-8'))
if cfg.get('secret_id'):
    call('PATCH', f"/v1/convai/secrets/{cfg['secret_id']}", {'type': 'update', 'name': 'lepide_hubspot_token', 'value': 'Bearer ' + hub})
    print('HubSpot token updated in ElevenLabs secret', cfg['secret_id'])
else:
    r = call('POST', '/v1/convai/secrets', {'type': 'new', 'name': 'lepide_hubspot_token', 'value': 'Bearer ' + hub})
    cfg['secret_id'] = r['secret_id']; cfg_path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print('HubSpot token stored in ElevenLabs secret', r['secret_id'], '- reference saved in agent/booking.json')
