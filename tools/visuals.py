"""Designed product visuals for the generated product pages, in the Lepide console style (the .cx and .ha classes in
assets/auditor.css, plus .dx-ui in assets/detail.css). They replace the live site's old screenshots. Every name, path
and number here is illustrative."""
import html, re, zlib

e = html.escape

# ---------------------------------------------------------------- page context
CTX = {
    'ad': dict(module='Auditor', icon='i-auditor', title='Active Directory', server='DC01',
               metrics=('Logons', 'Account lockouts', 'Group changes'), unit='logons',
               objects=['Domain Admins', 'Finance-RW', 'OU=Sales', 'svc-backup', 'Helpdesk Ops', 'VPN Users'],
               actions=['Added to group', 'Password reset', 'Account enabled', 'Removed from group', 'Object moved', 'Account unlocked'],
               f1=('Group membership changed', [('Lou.Bloom', 'Helpdesk Ops', 'Domain Admins'), ('Paul.Allen', 'Enabled', 'Disabled'), ('svc-deploy', 'OU=Servers', 'OU=Tier0')]),
               f2=('Privilege escalation', 'Ash.Williams', '<b>3 users</b> added to Domain Admins outside change hours')),
    'gpo': dict(module='Auditor', icon='i-auditor', title='Group Policy', server='DC01',
                metrics=('GPO changes', 'Settings changed', 'Links changed'), unit='changes',
                objects=['Default Domain Policy', 'Workstation Lockdown', 'Password Policy', 'USB Restrictions', 'Firewall Baseline', 'Mapped Drives'],
                actions=['Setting modified', 'GPO linked', 'GPO created', 'Setting removed', 'GPO unlinked', 'Security filter changed'],
                f1=('GPO setting changed', [('Lou.Bloom', 'Min length: 14', 'Min length: 8'), ('Paul.Allen', 'Lockout: 5 tries', 'Lockout: off'), ('svc-deploy', 'Linked: Sales', 'Linked: All')]),
                f2=('Policy weakened', 'Lou.Bloom', '<b>Default Domain Policy</b> password rules relaxed')),
    'file': dict(module='Auditor', icon='i-auditor', title='File Server', server='FS-EU01',
                 metrics=('All modifications', 'Files deleted', 'Files copied'), unit='changes',
                 objects=['Finance/Q3-budget.xlsx', 'Legal/Contracts/NDA.docx', 'HR/Payroll-2026.csv', 'Sales/Pipeline.pptx', 'IT/Scripts/deploy.ps1', 'Board/Minutes.pdf'],
                 actions=['Modified', 'Deleted', 'Copied', 'Renamed', 'Permission changed', 'Read'],
                 f1=('File modified', [('Lou.Bloom', 'Finance/Q3-budget.xlsx', 'Finance/Q3-budget-final.xlsx'), ('Paul.Allen', 'Read and write', 'Read only'), ('svc-deploy', 'Owner: Finance Admins', 'Owner: Paul.Allen')]),
                 f2=('Bulk file deletion', 'Ash.Williams', '<b>412 files</b> deleted from Legal/Contracts in 3 minutes')),
    'm365': dict(module='Auditor', icon='i-auditor', title='Microsoft 365', server='Tenant',
                 metrics=('Sharing events', 'External shares', 'Sign-ins'), unit='events',
                 objects=['Finance site', 'Board pack.pdf', 'Sales Team channel', 'HR/Offers folder', 'Q3 forecast.xlsx', 'Legal mailbox'],
                 actions=['Shared externally', 'Downloaded', 'Permission changed', 'File deleted', 'Mailbox accessed', 'Link created'],
                 f1=('Sharing link created', [('Lou.Bloom', 'Internal only', 'Anyone with link'), ('Paul.Allen', 'Member', 'Owner'), ('svc-sync', 'Private', 'Org-wide')]),
                 f2=('Mass download', 'Ash.Williams', '<b>1,280 files</b> downloaded from SharePoint in 10 minutes')),
    'sql': dict(module='Auditor', icon='i-auditor', title='SQL Server', server='SQL-PRD02',
                metrics=('Logins', 'Schema changes', 'Permission changes'), unit='logins',
                objects=['dbo.Customers', 'dbo.Payroll', 'sales_db', 'db_owner role', 'dbo.Orders', 'sa login'],
                actions=['Table altered', 'Login created', 'Role granted', 'Table dropped', 'Password changed', 'Login failed'],
                f1=('Permission granted', [('Lou.Bloom', 'db_datareader', 'db_owner'), ('Paul.Allen', 'Disabled', 'Enabled'), ('svc-etl', 'SELECT', 'SELECT, DELETE')]),
                f2=('Table dropped', 'Ash.Williams', '<b>dbo.Orders_archive</b> dropped on SQL-PRD02')),
    'data': dict(module='Identify', icon='i-identify', title='Data Classification', server='All stores',
                 metrics=('Sensitive files', 'PII found', 'Open access'), unit='files',
                 objects=['HR/Payroll-2026.csv', 'Finance/Cards-export.xlsx', 'Legal/Patients.docx', 'Sales/Contacts.csv', 'Board/Strategy.pdf', 'IT/Passwords.txt'],
                 actions=['PII', 'PCI', 'PHI', 'GDPR', 'Confidential', 'Credentials'],
                 f1=('Sensitive data found', [('Payroll-2026.csv', 'Everyone', 'HR only'), ('Cards-export.xlsx', 'Finance-RW', 'Finance Admins'), ('Patients.docx', 'Domain Users', 'Clinical')]),
                 f2=('Sensitive data exposed', 'Open share', '<b>148 files</b> with PII readable by Everyone')),
    'threat': dict(module='Detect', icon='i-detect', title='Threat Detection', server='All platforms',
                   metrics=('Anomalies', 'Threat models triggered', 'Responses run'), unit='alerts',
                   objects=['Finance share', 'Domain Admins', 'Legal/Contracts', 'CEO mailbox', 'svc-backup', 'HR site'],
                   actions=['Mass deletion', 'Unusual logon time', 'Privilege escalation', 'Ransomware pattern', 'Mass download', 'Failed logons'],
                   f1=('Anomaly detected', [('Ash.Williams', '40 files a day', '1,900 files in 1 hour'), ('Paul.Allen', 'Office hours', '03:12 logon'), ('svc-backup', 'Read only', 'Write and delete')]),
                   f2=('Ransomware pattern', 'Ash.Williams', '<b>Encrypted files</b> spreading on FS-EU01, account disabled')),
    'perms': dict(module='Trust', icon='i-trust', title='Permissions', server='All stores',
                  metrics=('Excessive permissions', 'Direct grants', 'Open shares'), unit='findings',
                  objects=['Finance share', 'HR/Payroll', 'Legal/Contracts', 'Board site', 'IT/Scripts', 'Sales/Pipeline'],
                  actions=['Full control', 'Modify', 'Read', 'Owner', 'Write', 'Read and execute'],
                  f1=('Permission changed', [('Paul.Allen', 'Read', 'Full control'), ('Everyone', 'No access', 'Read'), ('Lou.Bloom', 'Via group', 'Direct grant')]),
                  f2=('Least privilege breach', 'Paul.Allen', '<b>Full control</b> granted on HR/Payroll, not used in 90 days')),
    'ops': dict(module='Dashboards', icon='i-dashboards', title='IT Operations', server='All servers',
                metrics=('Server health', 'Replication', 'Changes rolled back'), unit='checks',
                objects=['DC01', 'DC02', 'EXCH01', 'FS-EU01', 'SQL-PRD02', 'SP-FARM'],
                actions=['Healthy', 'Warning', 'Restored', 'Rolled back', 'Recording', 'Healthy'],
                f1=('Change rolled back', [('Lou.Bloom', 'Deleted: Finance-RW', 'Restored'), ('Paul.Allen', 'OU moved', 'Moved back'), ('svc-deploy', 'GPO edited', 'Reverted')]),
                f2=('Replication delayed', 'DC02', '<b>Replication</b> 18 minutes behind, alert sent')),
}

PLATFORM_HINTS = [
    ('group-policy', 'gpo'), ('gpo', 'gpo'), ('sql', 'sql'),
    ('classification', 'data'), ('dspm', 'data'), ('data-loss', 'data'), ('subject-access', 'data'), ('data-protection', 'data'),
    ('data-breaches', 'data'), ('cloud-data', 'data'),
    ('insider', 'threat'), ('compromised', 'threat'), ('ransomware', 'threat'), ('zero-trust', 'perms'),
    ('permission', 'perms'), ('ntfs', 'perms'), ('privileged', 'perms'),
    ('health', 'ops'), ('it-operations', 'ops'), ('session', 'ops'), ('restore', 'ops'), ('rollback', 'ops'),
    ('microsoft-365', 'm365'), ('teams', 'm365'), ('onedrive', 'm365'), ('google', 'm365'), ('dropbox', 'm365'), ('aws', 'm365'),
    ('exchange', 'm365'), ('sharepoint', 'm365'), ('remote-worker', 'm365'),
    ('file', 'file'), ('netapp', 'file'), ('powerscale', 'file'), ('nasuni', 'file'), ('nutanix', 'file'), ('share', 'file'),
    ('active-directory', 'ad'), ('ad-', 'ad'), ('password', 'ad'), ('cleanup', 'ad'), ('logon', 'ad'), ('login', 'ad'),
    ('lepide-vs', 'threat'), ('technology', 'threat'), ('change-reporter-for-exchange', 'm365'), ('change-reporter-for-active', 'ad'),
]
TITLES = {'netapp': 'NetApp Filer', 'powerscale': 'Dell PowerScale', 'teams': 'Microsoft Teams', 'onedrive': 'OneDrive',
          'google': 'Google Workspace', 'dropbox': 'Dropbox', 'aws': 'Amazon S3', 'exchange': 'Exchange', 'sharepoint': 'SharePoint'}

def context(path):
    p = path.lower()
    key = next((k for hint, k in PLATFORM_HINTS if hint in p), 'threat')
    c = dict(CTX[key]); c['key'] = key
    for hint, t in TITLES.items():
        if hint in p: c['title'] = t
    return c

def seed(*parts):
    return zlib.crc32('|'.join(parts).encode())

NAMES = ['Lou.Bloom', 'Paul.Allen', 'Ash.Williams', 'Mia.Chen', 'Raj.Patel', 'Sade.Okafor', 'Ken.Novak', 'Tia.Reyes', 'svc-deploy']
TIMES = ['09:14', '09:42', '10:05', '11:31', '13:02', '14:47', '15:20', '16:58', '03:12']

def pick(lst, n, s):
    return [lst[(s + i * 3) % len(lst)] for i in range(n)]

# ---------------------------------------------------------------- hero dashboard (the coverage pages' .ha pattern)
LOGO = None  # filled by the builder with the Lepide mark svg

RAIL = [('i-home', 'Home'), ('i-ai', 'Lepide AI'), ('i-auditor', 'Auditor'), ('i-trust', 'Trust'), ('i-detect', 'Detect'),
        ('i-protect', 'Protect'), ('i-identify', 'Identify'), ('i-dashboards', 'Dashboards')]

def hero(ctx, page_title):
    s = seed(page_title)
    bars = [32, 38, 27, 48, 82, 42, 35]
    k = s % 3
    bars = bars[k:] + bars[:k]
    top = bars.index(max(bars))
    days = ['Apr 12', 'Apr 13', 'Apr 14', 'Apr 15', 'Apr 16', 'Apr 17', 'Apr 18']
    bh = ''.join(f'<i style="--h:{h}%;--n:{i}" class="{"on" if i == top else ""}" data-v="{round(h * 1.07)}" data-u="{ctx["unit"]}" data-d="{days[i]}">'
                 + (f'<span class="ha-tip" id="haTip">{round(h * 1.07)} {ctx["unit"]} · {days[i]}</span>' if i == top else '') + '</i>' for i, h in enumerate(bars))
    rail = ''.join(f'<span class="{"on" if label == ctx["module"] else ""}"><svg class="ic"><use href="#{ic}"/></svg>{label}</span>' for ic, label in RAIL)
    m = ctx['metrics']
    rows = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td class="ha-reason">{e(c)}</td></tr>' for a, b, c in ctx['f1'][1])
    col1 = 'File' if ctx['key'] == 'data' else 'Who'
    label = f"Lepide {ctx['module']} dashboard for {ctx['title']}, with a recent change showing its before and after values, and a real-time alert."
    return f'''<div class="ha" id="heroArt" role="img" aria-label="{e(label)}">
      <div class="ha-in" aria-hidden="true">
        <div class="ha-dash">
          <div class="ha-rail"><div class="ha-brand">{LOGO}Lepide</div>{rail}</div>
          <div class="ha-main">
            <div class="ha-crumb">Home › {e(ctx["module"])} › {e(ctx["title"])}</div>
            <div class="ha-title">{e(ctx["title"])}</div>
            <div class="ha-grid">
              <div class="ha-card" id="haLogons"><b>{e(m[0])}</b>
                <div class="ha-bars b">{bh}</div><div class="ha-axis"><span>12</span><span>13</span><span>14</span><span>15</span><span>16</span><span>17</span><span>18</span></div>
              </div>
              <div class="ha-card"><b>{e(m[1])}</b><svg viewBox="0 0 200 74" preserveAspectRatio="none"><g stroke="#eceef1" stroke-width="1"><path d="M0 25H200M0 49H200M0 73H200" vector-effect="non-scaling-stroke"/></g><path class="ha-line" pathLength="1" stroke="#ec5a5f" d="M0 60C30 58 50 56 70 50S110 20 130 24S170 52 200 46"/></svg></div>
              <div class="ha-card"><b>{e(m[2])}</b><svg viewBox="0 0 200 74" preserveAspectRatio="none"><g stroke="#eceef1" stroke-width="1"><path d="M0 1H200M0 25H200M0 49H200M0 73H200" vector-effect="non-scaling-stroke"/></g><path class="ha-line" pathLength="1" stroke="#ee8a5f" d="M6 62L40 58L74 60L108 40L142 46L176 34L196 38"/></svg></div>
              <div class="ha-card"><b>Risk score</b><svg viewBox="0 0 200 74" preserveAspectRatio="none"><defs><linearGradient id="haMods" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#1c4599" stop-opacity=".22"/><stop offset="1" stop-color="#1c4599" stop-opacity="0"/></linearGradient></defs><path d="M0 30C30 34 60 40 90 44S150 54 200 58V74H0Z" fill="url(#haMods)"/><path class="ha-line" pathLength="1" stroke="#1c4599" d="M0 30C30 34 60 40 90 44S150 54 200 58"/></svg></div>
            </div>
          </div>
        </div>
        <div class="ha-float ha-f1">
          <div class="ha-fh"><b>{e(ctx["f1"][0])}</b><span>{e(ctx["server"])}</span></div>
          <table class="ha-t"><tr><th style="width:26%">{col1}</th><th style="width:37%">Before</th><th>After</th></tr>{rows}</table>
        </div>
        <div class="ha-float ha-f2">
          <div class="ha-fh"><b>{e(ctx["f2"][0])}</b><span class="dt-crit">{e(ctx["f2"][1])}</span></div>
          <div class="dt-hf"><p>{ctx["f2"][2]}</p><p class="dt-ok"><svg class="ic" aria-hidden="true"><use href="#i-check"/></svg>Detected in real time, response started automatically</p></div>
        </div>
      </div>
    </div>'''

# ---------------------------------------------------------------- feature visuals
ARCH = [
    ('ai', r'\bai\b|copilot|chatbot|assistant|natural language'),
    ('session', r'session record|recording|playback|video'),
    ('restore', r'restor|rollback|roll back|undo|backup|snapshot|recycle'),
    ('health', r'health|replication|performance|uptime|server monitoring|availability'),
    ('classify', r'classif|sensitive data|discover|\bpii\b|\bphi\b|personal data|subject access|dsar|locate'),
    ('users', r'inactive|stale|dormant|password|expir|logon history|login history|user status|self.?service|lockout|never logged'),
    ('perms', r'permission|access rights|privilege|least|ntfs|who has access|overexpos|entitle|excessive'),
    ('compliance', r'complian|regulat|audit.?ready|hipaa|\bsox\b|pci|iso 27001|cmmc|cjis|fisma|glba|ccpa'),
    ('response', r'workflow|automat|script|remediat|mobile app|shut ?down|threat response|respond to'),
    ('report', r'chang|modif|track|audit trail|who did|forensic|histor|report'),
    ('alerts', r'alert|real.?time|anomal|suspicious|notif|ransomware|threat|detect|insider|breach'),
    ('dashboard', r'dashboard|visibil|overview|insight|single pane|at a glance|interface|graphical|intuitive'),
    ('report', r'audit|monitor|log|investigat|who|what|when'),
]

def archetype(title, text, used):
    t = (title + ' ' + text).lower()
    hits = [a for a, rx in ARCH if re.search(rx, t)]
    for a in hits:
        if a not in used: return a
    return hits[0] if hits else 'report'

def chip(t, kind=''):
    return f'<span class="cx-chip {kind}">{e(t)}</span>'

def frame(title, sub, body, tools='', foot='', badge=''):
    return f'''<div class="dx-ui cx" role="img" aria-label="{e(title)}: {e(sub)}">
          <div class="cx-card" aria-hidden="true">
            <div class="cx-rhead"><h4>{e(title)}</h4>{chip(sub, 'info')}<span class="sp"></span>{tools}</div>
            {body}
            {foot}
          </div>{badge}
        </div>'''

BTN = lambda t, pri=False: f'<span class="cx-btn sm{" pri" if pri else ""}">{e(t)}</span>'

def toast(text):
    return f'<div class="dx-toast" aria-hidden="true"><svg class="ic"><use href="#i-check"/></svg><span>{e(text)}</span></div>'

def visual(kind, ctx, title, s):
    names = pick(NAMES, 5, s); times = pick(TIMES, 5, s); objs = pick(ctx['objects'], 5, s); acts = pick(ctx['actions'], 5, s)
    T = ctx['title']
    if kind == 'report':
        rows = ''.join(f'<tr><td>{e(n)}</td><td>{chip(a, "hi" if a in ("Deleted", "Table dropped", "Removed from group", "Shared externally", "Mass deletion") else "")}</td><td>{e(o)}</td><td>{e(t)}</td></tr>' for n, a, o, t in zip(names, acts, objs, times))
        body = f'<div class="cx-tw"><table class="cx-t"><colgroup><col style="width:22%"><col style="width:26%"><col><col style="width:13%"></colgroup><thead><tr><th>Who</th><th>What</th><th>Where</th><th>When</th></tr></thead><tbody>{rows}</tbody></table></div>'
        foot = '<div class="cx-foot"><span>Showing 1–5 of 1,284 changes</span><span class="cx-pg"><i>1</i><i>2</i><i>3</i></span></div>'
        return frame(f'{T} changes', 'Last 7 days', body, BTN('Export') + BTN('Schedule', True), foot)
    if kind == 'alerts':
        sev = ['hi', 'med', 'hi', 'ok', 'med']
        lab = {'hi': 'Critical', 'med': 'Warning', 'ok': 'Resolved'}
        items = ''.join(f'<li><span class="dot {v}"></span><div><b>{e(a)}</b><small>{e(n)} · {e(o)}</small></div><time>{e(t)}</time>{chip(lab[v], v)}</li>'
                        for v, a, n, o, t in zip(sev, pick(CTX['threat']['actions'], 5, s), names, objs, times))
        return frame('Live alerts', f'{T}', f'<ul class="dx-feed">{items}</ul>', BTN('Threat models'), '', toast('Response started: account disabled'))
    if kind == 'perms':
        lv = ['Full control', 'Modify', 'Read', 'Full control', 'Write']
        how = ['Direct', 'Via Finance-RW', 'Via Everyone', 'Direct', 'Via Domain Users']
        risk = ['hi', 'med', 'hi', 'hi', 'ok']
        rl = {'hi': 'Excessive', 'med': 'Review', 'ok': 'Expected'}
        rows = ''.join(f'<tr><td>{e(n)}</td><td>{e(o)}</td><td>{e(l)}</td><td>{e(h)}</td><td>{chip(rl[r], r)}</td></tr>' for n, o, l, h, r in zip(names, pick(CTX['perms']['objects'], 5, s), lv, how, risk))
        body = f'<div class="cx-tw"><table class="cx-t"><colgroup><col style="width:19%"><col style="width:22%"><col style="width:18%"><col><col style="width:16%"></colgroup><thead><tr><th>User</th><th>Resource</th><th>Access</th><th>Granted</th><th>Risk</th></tr></thead><tbody>{rows}</tbody></table></div>'
        return frame('Effective permissions', T, body, BTN('Fix access', True), '<div class="cx-foot"><span>3 excessive permissions found</span><span>Least privilege score <b>71%</b></span></div>')
    if kind == 'classify':
        tags = [('PII', 'hi'), ('PCI', 'hi'), ('PHI', 'med'), ('GDPR', 'med'), ('Confidential', 'info')]
        files = pick(CTX['data']['objects'], 5, s)
        counts = [(s >> i) % 400 + 12 for i in range(5)]
        rows = ''.join(f'<tr><td>{e(f.split("/")[-1])}</td><td>{e("/".join(f.split("/")[:-1]) or "Root")}</td><td>{chip(t, k)}</td><td>{c}</td></tr>' for f, (t, k), c in zip(files, tags, counts))
        body = (f'<div class="dx-meter"><div><b>2,418</b><small>sensitive files</small></div><div class="bar"><i style="--w:46%" class="hi"></i><i style="--w:28%" class="med"></i><i style="--w:18%" class="info"></i></div></div>'
                f'<div class="cx-tw"><table class="cx-t"><colgroup><col style="width:30%"><col><col style="width:20%"><col style="width:14%"></colgroup><thead><tr><th>File</th><th>Location</th><th>Type</th><th>Matches</th></tr></thead><tbody>{rows}</tbody></table></div>')
        return frame('Classified files', 'All data stores', body, BTN('Scan now', True))
    if kind == 'users':
        st = [('Inactive 94 days', 'hi'), ('Password expires in 3 days', 'med'), ('Never logged on', 'hi'), ('Active', 'ok'), ('Locked out', 'med')]
        rows = ''.join(f'<tr><td>{e(n)}</td><td>{e(o)}</td><td>{chip(a, k)}</td><td>{BTN("Disable") if k == "hi" else BTN("Notify") if k == "med" else ""}</td></tr>'
                       for n, o, (a, k) in zip(names, ['OU=Sales', 'OU=Finance', 'OU=Contractors', 'OU=IT', 'OU=HR'], st))
        body = f'<div class="cx-tw"><table class="cx-t"><colgroup><col style="width:22%"><col style="width:22%"><col><col style="width:16%"></colgroup><thead><tr><th>User</th><th>Location</th><th>Status</th><th></th></tr></thead><tbody>{rows}</tbody></table></div>'
        return frame('User accounts', 'Active Directory', body, BTN('Clean up', True), '<div class="cx-foot"><span>42 accounts need attention</span><span>Updated 5 min ago</span></div>')
    if kind == 'compliance':
        regs = ['GDPR', 'HIPAA', 'PCI DSS', 'SOX', 'ISO 27001']
        reps = ['Access to sensitive data', 'Permission changes', 'Failed logons', 'Privileged user activity', 'Data deletions']
        rows = ''.join(f'<li><span class="ic-box"><svg class="ic"><use href="#i-clipboard"/></svg></span><div><b>{e(r)}</b><small>Every Monday · PDF and CSV</small></div>{chip(g, "info")}{chip("Ready", "ok")}</li>' for r, g in zip(pick(reps, 4, s), pick(regs, 4, s)))
        return frame('Compliance reports', 'Scheduled', f'<ul class="dx-list">{rows}</ul>', BTN('Export PDF', True), '', toast('Report sent to auditors@company.com'))
    if kind == 'dashboard':
        cards = []
        for i, (lab, col) in enumerate(zip(ctx['metrics'] + ('Risk score',), ['#1C4599', '#EC5A5F', '#EE8A5F', '#1EA976'])):
            pts = [(s >> (i + j)) % 30 + 20 for j in range(7)]
            d = 'M' + ' L'.join(f'{j * 33},{70 - p}' for j, p in enumerate(pts))
            val = sum(pts) * (3 if i == 0 else 1)
            cards.append(f'<div class="dx-mini"><small>{e(lab)}</small><b>{val:,}</b><svg viewBox="0 0 200 74" preserveAspectRatio="none"><path d="{d}" stroke="{col}"/></svg></div>')
        return frame(f'{T} overview', 'Last 7 days', f'<div class="dx-minis">{"".join(cards)}</div>', BTN('Customize'))
    if kind == 'restore':
        pairs = [('Group: Finance-RW', 'Deleted', 'Exists, 14 members'), ('User: Mia.Chen', 'Disabled', 'Enabled'), ('GPO: Password Policy', 'Min length 8', 'Min length 14')]
        rows = ''.join(f'<tr><td>{e(o)}</td><td>{chip(b, "hi")}</td><td>{chip(a, "ok")}</td></tr>' for o, b, a in pairs)
        body = f'<div class="cx-tw"><table class="cx-t"><colgroup><col style="width:38%"><col><col></colgroup><thead><tr><th>Object</th><th>Now</th><th>Snapshot 16 Apr, 02:00</th></tr></thead><tbody>{rows}</tbody></table></div>'
        return frame('Restore wizard', 'Compare with snapshot', body, BTN('Restore selected', True), '', toast('3 objects restored'))
    if kind == 'health':
        srv = pick(CTX['ops']['objects'], 6, s)
        st = ['ok', 'ok', 'med', 'ok', 'hi', 'ok']
        lab = {'ok': 'Healthy', 'med': 'Warning', 'hi': 'Critical'}
        tiles = ''.join(f'<div class="dx-tile"><span class="dot {k}"></span><b>{e(n)}</b><small>{lab[k]}</small><div class="bar"><i class="{k}" style="--w:{(s >> i) % 50 + 35}%"></i></div></div>' for i, (n, k) in enumerate(zip(srv, st)))
        return frame('Server health', 'All servers', f'<div class="dx-tiles">{tiles}</div>', BTN('Run check', True))
    if kind == 'session':
        marks = ''.join(f'<i style="--x:{p}%" class="{c}"></i>' for p, c in [(12, ''), (38, 'hi'), (61, ''), (79, 'med')])
        body = (f'<div class="dx-player"><div class="scr"><span class="win"><i></i><i></i><i></i></span><span class="ln" style="--w:70%"></span><span class="ln" style="--w:52%"></span><span class="ln" style="--w:64%"></span><span class="play"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span></div>'
                f'<div class="tl"><span class="t">00:14:32</span><div class="track"><b style="--w:41%"></b>{marks}</div><span class="t">00:35:10</span></div></div>')
        return frame(f'Session: {names[0]}', f'{ctx["server"]} · RDP', body, BTN('Download'))
    if kind == 'response':
        steps = [('i-alert', 'Trigger', f'{pick(CTX["threat"]["actions"], 1, s)[0]} detected'), ('i-detect', 'Check', 'Threat model: 50 files in 1 minute'),
                 ('i-lock', 'Respond', f'Disable {names[0]}, stop share'), ('i-mail', 'Notify', 'Email and mobile app alert')]
        flow = ''.join(f'<li class="{"on" if i == 2 else ""}"><span class="ic-box"><svg class="ic"><use href="#{ic}"/></svg></span><div><small>{e(a)}</small><b>{e(b)}</b></div></li>' for i, (ic, a, b) in enumerate(steps))
        return frame('Automated response', 'Workflow', f'<ol class="dx-flow">{flow}</ol>', BTN('Edit workflow'), '', toast('Response ran in 4 seconds'))
    if kind == 'ai':
        q = f'Who can access sensitive data in {ctx["title"]}?'
        a = f'<b>3 users</b> have access they have not used in 90 days, including {names[0]} on {objs[0]}. Removing it lowers your risk score by 12%.'
        body = (f'<div class="dx-chat"><p class="me">{e(q)}</p><p class="ai"><span class="ic-box"><svg class="ic"><use href="#i-ai"/></svg></span><span>{a}</span></p>'
                f'<div class="sugg">{chip("Show the users", "info")}{chip("Fix access", "info")}{chip("Export", "info")}</div></div>')
        return frame('Lepide AI', 'Ask anything', body)
    return visual('report', ctx, title, s)

# ---------------------------------------------------------------- card icons (theme sprite, chosen by meaning)
ICONS = [
    (r'ai\b|copilot|genai', 'i-ai'), (r'alert|threat|risk|attack|ransom|breach|insider', 'i-alert'), (r'detect|anomal|monitor', 'i-detect'),
    (r'permission|privilege|least|access', 'i-key'), (r'classif|sensitive|discover|identify', 'i-identify'), (r'protect|secur', 'i-shield'),
    (r'complian|regulat|report|audit', 'i-clipboard'), (r'restore|rollback|recover|backup', 'i-restore'), (r'history|log|track|time', 'i-history'),
    (r'user|account|identity|people|team', 'i-users'), (r'cloud|microsoft 365|online|saas', 'i-cloud'), (r'server|infrastructure|health|operation', 'i-server'),
    (r'file|folder|share|data', 'i-folder'), (r'password|lock|encrypt', 'i-lock'), (r'dashboard|visib|insight|overview', 'i-dashboards'),
    (r'email|mail|notif', 'i-mail'), (r'search|investigat|forensic|find', 'i-file-search'), (r'fast|easy|simple|quick|time to value|deploy', 'i-refresh'),
    (r'global|anywhere|remote', 'i-globe'), (r'cost|price|value|roi', 'i-check'),
]
def icon_for(text):
    t = text.lower()
    return next((ic for rx, ic in ICONS if re.search(rx, t)), 'i-shield')
