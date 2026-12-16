"""Builds the 10 company, partner and legal pages from the About us page's shell (head, menu, footer, scripts).
Run with: python3 -I build_company.py <project dir> <live html dir>"""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ctas as CT  # noqa: E402  one set of call-to-action labels, and the free trial path
import tidy as TD  # noqa: E402  small clean-ups to copied article text
import facts as FX  # noqa: E402  company facts kept in one place

ROOT = Path(sys.argv[1]); LIVE = Path(sys.argv[2])
about = (ROOT / 'about-us.html').read_text(encoding='utf-8')
LOCAL = {p.name for p in ROOT.glob('*.html')}
LV = 'https://www.lepide.com/'
NEW = {'platforms.html', 'use-cases.html', 'contact-us.html', 'support.html', 'careers.html', 'partners.html',
       'become-a-partner.html', 'find-a-partner.html', 'register-a-deal.html', 'privacy-policy.html'}
LOCAL |= NEW

# ---------- shell pieces ----------
head_end = about.index('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo')
HEAD_TOP = about[:about.index('<title>')]
HEAD_LINKS = about[about.index('<link rel="preconnect"'):head_end]
BODY_TOP = about[about.index('</head>'):about.index('<main id="main">')]
BODY_TOP = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', BODY_TOP)   # page() marks each built page's own menu link
FOOTER = about[about.index('</main>') + len('</main>'):about.index('<script src="assets/site.js')]
FOOTER = re.sub(r'(<a [^>]*?) aria-current="page"', r'\1', FOOTER)
SCRIPTS_A = '<script src="assets/site.js?v=2"></script>\n<script src="assets/nav.js?v=20261128d"></script>\n<script src="assets/fx-glyph-sonar.js"></script>\n<script src="assets/fx-mark.js?v=4"></script>\n'
SCRIPTS_B = '<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js" defer></script>\n<script src="assets/smooth-scroll.js?v=1" defer></script>\n<script src="assets/band-shape.js?v=3" defer></script>\n</body>\n</html>\n'
ARCHIVO = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..900&display=swap">\n'

e = html.escape

# extra icons (Lucide outlines) on top of the page sprite
EXTRA_SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="c-phone" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></symbol>
<symbol id="c-pin" viewBox="0 0 24 24"><path d="M20 10c0 4.99-5.54 10.19-7.4 11.8a1 1 0 0 1-1.2 0C9.54 20.19 4 14.99 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></symbol>
<symbol id="c-brief" viewBox="0 0 24 24"><path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/></symbol>
<symbol id="c-hand" viewBox="0 0 24 24"><path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/><path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/></symbol>
<symbol id="c-trend" viewBox="0 0 24 24"><path d="M22 7 13.5 15.5 8.5 10.5 2 17"/><path d="M16 7h6v6"/></symbol>
<symbol id="c-buoy" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="m4.93 4.93 4.24 4.24"/><path d="m14.83 9.17 4.24-4.24"/><path d="m14.83 14.83 4.24 4.24"/><path d="m9.17 14.83-4.24 4.24"/><circle cx="12" cy="12" r="4"/></symbol>
<symbol id="c-arrow" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></symbol>
<symbol id="c-building" viewBox="0 0 24 24"><rect width="16" height="20" x="4" y="2" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/></symbol>
<symbol id="c-layers" viewBox="0 0 24 24"><path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/></symbol>
<symbol id="c-wrench" viewBox="0 0 24 24"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></symbol>
<symbol id="c-spark" viewBox="0 0 24 24"><path d="M9.94 14.06A2 2 0 0 0 8.5 12.6l-6.13-1.58a.5.5 0 0 1 0-.96L8.5 8.5a2 2 0 0 0 1.44-1.44l1.58-6.13a.5.5 0 0 1 .96 0L14.06 7.06A2 2 0 0 0 15.5 8.5l6.13 1.58a.5.5 0 0 1 0 .96L15.5 12.6a2 2 0 0 0-1.44 1.44l-1.58 6.13a.5.5 0 0 1-.96 0z"/></symbol>
<symbol id="c-scale" viewBox="0 0 24 24"><path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/></symbol>
<symbol id="c-heart" viewBox="0 0 24 24"><path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/></symbol>
<symbol id="c-book" viewBox="0 0 24 24"><path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"/></symbol>
<symbol id="c-cog" viewBox="0 0 24 24"><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/></symbol>
<symbol id="c-portal" viewBox="0 0 24 24"><path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></symbol>
</defs></svg>
'''

def ic(name):
    ref = name if name.startswith(('i-', 'c-')) else 'c-' + name
    return f'<svg aria-hidden="true" viewBox="0 0 24 24"><use href="#{ref}"/></svg>'

ARROW = '<svg class="ar" aria-hidden="true" viewBox="0 0 24 24"><use href="#c-arrow"/></svg>'

def link(live_path, local=None):
    """Local page when it exists, else the live URL."""
    if local and local in LOCAL:
        return local
    return LV + live_path

def crumb(*parts):
    out = ['<a href="index.html">Home</a>']
    for label, href in parts:
        out.append('<span aria-hidden="true">/</span>')
        out.append(f'<a href="{href}">{e(label)}</a>' if href else f'<span aria-current="page">{e(label)}</span>')
    return '<nav class="lib-crumb" aria-label="Breadcrumb">' + ''.join(out) + '</nav>'

FINAL = '''
  <!-- DEMO -->
  <section class="section final" id="demo" style="padding-top:clamp(48px,7vh,80px)">
    <div class="glyph-sonar" id="ctaSonar" aria-hidden="true"><canvas></canvas></div>
    <div class="wrap">
      <div class="mark-zone" id="markZone" aria-hidden="true"></div>
      <div class="head center">
        <h2>{h}</h2>
        {p}<div class="ctas-2">{btns}</div>
      </div>
    </div>
  </section>'''

def final(h='Ready to simplify <strong>your data security</strong>?', p='', btns='<a class="btn btn-primary" href="lepide-demo.html">Book a Live Demo</a>'):
    return FINAL.format(h=h, p=(f'<p>{p}</p>\n        ' if p else ''), btns=btns)

def page(fname, title, desc, main, css=(), js=(), demo_css=False):
    links = HEAD_LINKS + ARCHIVO
    if demo_css:
        links += '<link rel="stylesheet" href="assets/demo.css?v=3">\n'
    links += '<link rel="stylesheet" href="assets/library.css?v=4">\n<link rel="stylesheet" href="assets/company.css?v=11">\n'
    for c in css:
        links += f'<link rel="stylesheet" href="{c}">\n'
    body_top = re.sub(r'(<a (?:class="nv-[^"]*" )?href="' + re.escape(fname) + '")(?=>)', r'\1 aria-current="page"', BODY_TOP)
    doc = (HEAD_TOP + f'<title>{e(title)}</title>\n<meta name="description" content="{e(desc)}">\n' + links + body_top.replace('</defs></svg>\n', '</defs></svg>\n' + EXTRA_SPRITE, 1)
           + '<main id="main">\n' + main + '\n</main>' + re.sub(r'(<a href="' + re.escape(fname) + '")(?=>)', r'\1 aria-current="page"', FOOTER) + SCRIPTS_A
           + ''.join(f'<script src="{j}"></script>\n' for j in js) + '<script src="assets/company.js?v=6"></script>\n' + SCRIPTS_B)
    (ROOT / fname).write_text(FX.normalize(TD.tidy(CT.normalize(doc, fname), fname), fname), encoding='utf-8')
    print('wrote', fname, len(doc))

# ---------- tiles ----------
ICON = 'assets/logos/'   # lepide.com platform logos with the blue ring removed
def tile(name, href, sub='', logo=None, icon=None):
    ext = href.startswith('http')
    lg = f'<img src="{logo}" alt="" loading="lazy" width="28" height="28">' if logo else ic(icon or 'i-shield')
    attrs = ' target="_blank" rel="noopener"' if False else ''
    return (f'<li><a class="co-tile" href="{href}"{attrs}><span class="lg">{lg}</span>'
            f'<span><b>{e(name)}</b>{f"<small>{e(sub)}</small>" if sub else ""}</span>{ARROW}</a></li>')

def group(gid, title, icon, tiles, blurb=''):
    n = len(tiles)
    return (f'''  <section class="co-group" id="{gid}" aria-labelledby="{gid}H">
      <div class="co-gh"><span class="co-gi">{ic(icon)}</span><div><h2 id="{gid}H">{e(title)}</h2>{f"<p>{e(blurb)}</p>" if blurb else ""}</div><span class="co-n">{n} items</span></div>
      <ul class="co-tiles">
        ''' + '\n        '.join(tiles) + '''
      </ul>
    </section>''')

def jumpbar(groups, placeholder, label):
    chips = ''.join(f'<a href="#{g}">{e(t)} <small>{n}</small></a>' for g, t, n in groups)
    return f'''  <div class="co-jump">
    <div class="wrap">
      <nav aria-label="{e(label)}">{chips}</nav>
    </div>
  </div>'''

def searchbox(fid, placeholder, label):
    return f'''<label class="co-search"><span class="sr-only">{e(label)}</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg><input id="{fid}" type="search" data-filter placeholder="{e(placeholder)}" autocomplete="off"></label>'''

# ===================================================================== PLATFORMS
PLAT = [
  ('directories', 'User directories', 'i-users', 'Where your identities and access are managed.', [
    ('Windows Active Directory', 'active-directory-auditing.html', 'lepideauditor/active-directory-auditing.html', 'ad.svg', 'On-premises'),
    ('Microsoft Entra ID', 'entra-id-auditing.html', 'lepideauditor/entra-id-auditing.html', 'entra-id.svg', 'Cloud'),
  ]),
  ('productivity', 'Productivity suites', 'c-layers', 'Where people work, share and collaborate.', [
    ('Exchange Online', 'exchange-auditing.html', 'lepideauditor/exchange-auditing.html', 'exchange.svg', 'Cloud'),
    ('Microsoft 365', 'microsoft-365-auditing.html', 'lepideauditor/microsoft-365-auditing.html', '365.svg', 'Cloud'),
    ('MS Teams', None, 'lepideauditor/monitor-microsoft-teams-user-activities.html', 'ms-teams.png', 'Cloud'),
    ('Google Workspace', None, 'lepideauditor/google-workspace-auditing.html', 'google-workspace.png', 'Cloud'),
  ]),
  ('storage', 'Storage platforms', 'i-server', 'Where your files, mail and records are kept.', [
    ('Windows File Server', 'file-server-auditing.html', 'lepideauditor/file-server-auditing.html', 'file-server.svg', 'On-premises'),
    ('NetApp', None, 'lepideauditor/netapp-filer-auditing.html', 'netapp.png', 'On-premises'),
    ('Dell EMC PowerScale', None, 'lepideauditor/dell-powerscale-auditing.html', 'dellpowerscale.png', 'On-premises'),
    ('SharePoint', 'sharepoint-auditing.html', 'lepideauditor/sharepoint-auditing.html', 'sharepoint.png', 'On-premises and online'),
    ('Exchange Server', 'exchange-auditing.html', 'lepideauditor/exchange-auditing.html', 'exchange.svg', 'On-premises'),
    ('SQL Server', 'sql-server-auditing.html', 'lepideauditor/sql-server-auditing.html', 'sql.svg', 'On-premises'),
    ('Dropbox', None, 'lepideauditor/dropbox-auditing.html', 'dropbox.png', 'Cloud'),
    ('Amazon S3', None, 'lepideauditor/aws-s3-auditing.html', 'aws3.png', 'Cloud'),
    ('Nasuni', 'nasuni-auditing.html', 'lepideauditor/nasuni-auditing.html', 'nasuni1.png', 'Cloud file storage'),
    ('Nutanix', 'nutanix-auditing.html', 'lepideauditor/nutanix-auditing.html', 'nutanix.png', 'Hybrid cloud'),
  ]),
]
n_plat = sum(len(g[4]) for g in PLAT)
groups_html = '\n'.join(group(gid, t, icon, [tile(n, link(live, loc), sub, ICON + lg) for n, loc, live, lg, sub in items], blurb)
                        for gid, t, icon, blurb, items in PLAT)
main = f'''  <section class="co-hero" id="top">
    <div class="wrap">
      {crumb(('Platforms', None))}
      <h1 class="co-h1">Platforms</h1>
      <p class="co-lede">Every platform Lepide audits, grouped by where your identities and data live. Pick one to see what Lepide tracks there.</p>
      <ul class="co-stats" aria-label="At a glance"><li><b>{n_plat}</b>platforms</li><li><b>{len(PLAT)}</b>groups</li><li><b>1</b>platform to see them all</li></ul>
    </div>
  </section>

{jumpbar([(g[0], g[1], len(g[4])) for g in PLAT], '', 'Platform groups')}

  <div class="wrap co-sec tight">
    <div class="co-finder" style="margin-top:6px">{searchbox('coPlatQ', 'Find a platform, for example SharePoint', 'Find a platform')}</div>
    <p class="co-empty" role="status">No platform matches “<b></b>”. <a href="contact-us.html">Ask us about it</a>.</p>
{groups_html}
  </div>
{final()}'''
page('platforms.html', 'Lepide | Supported Platforms', 'The on-premises and cloud platforms Lepide audits: Active Directory, Entra ID, Microsoft 365, Exchange, SharePoint, file servers, NAS, SQL Server and more.', main)

# ===================================================================== USE CASES
def U(name, live, local=None, logo=None, icon=None):
    return (name, link(live, local), logo, icon)
UC = [
  ('auditing', 'Auditing & Reporting', 'i-auditor', [
    U('Windows Active Directory', 'lepideauditor/active-directory-auditing.html', 'active-directory-auditing.html', 'ad.svg'),
    U('Group Policy Auditing', 'lepideauditor/group-policy-auditing.html', None, None, 'i-clipboard'),
    U('Windows File Server', 'lepideauditor/file-server-auditing.html', 'file-server-auditing.html', 'file-server.svg'),
    U('Microsoft 365', 'lepideauditor/microsoft-365-auditing.html', 'microsoft-365-auditing.html', '365.svg'),
    U('Microsoft Entra ID', 'lepideauditor/entra-id-auditing.html', 'entra-id-auditing.html', 'entra-id.svg'),
    U('Exchange On-prem & Online', 'lepideauditor/exchange-auditing.html', 'exchange-auditing.html', 'exchange.svg'),
    U('MS Teams', 'lepideauditor/monitor-microsoft-teams-user-activities.html', None, 'ms-teams.png'),
    U('Google Workspace', 'lepideauditor/google-workspace-auditing.html', None, 'google-workspace.png'),
    U('NetApp', 'lepideauditor/netapp-filer-auditing.html', None, 'netapp.png'),
    U('Dell EMC PowerScale', 'lepideauditor/dell-powerscale-auditing.html', None, 'dellpowerscale.png'),
    U('SharePoint On-prem & Online', 'lepideauditor/sharepoint-auditing.html', 'sharepoint-auditing.html', 'sharepoint.png'),
    U('SQL Server', 'lepideauditor/sql-server-auditing.html', 'sql-server-auditing.html', 'sql.svg'),
    U('Amazon S3', 'lepideauditor/aws-s3-auditing.html', None, 'aws3.png'),
    U('Nasuni', 'lepideauditor/nasuni-auditing.html', 'nasuni-auditing.html', 'nasuni1.png'),
    U('Nutanix', 'lepideauditor/nutanix-auditing.html', 'nutanix-auditing.html', 'nutanix.png'),
  ]),
  ('data-security', 'Data Security', 'i-shield', [
    U('Microsoft 365 Copilot Security', 'data-security-platform/microsoft-365-copilot-security.html', 'microsoft-365-copilot-security.html', None, 'i-ai'),
    U('AI Security', 'lepide-ai/', 'lepide-ai.html', None, 'c-spark'),
    U('DSPM', 'data-security-platform/dspm.html', None, None, 'i-dashboards'),
    U('Data Classification', 'lepide-identify/data-classification.html', None, None, 'i-identify'),
    U('Data Access Governance', 'data-security-platform/data-access-governance.html', 'data-access-governance.html', None, 'i-key'),
    U('Compromised Users', 'data-security-platform/detect-compromised-users.html', None, None, 'i-user'),
    U('Data Breaches', 'data-security-platform/data-breaches.html', None, None, 'i-alert'),
    U('Data Loss Prevention', 'data-security-platform/data-loss-prevention.html', None, None, 'i-lock'),
    U('Insider Threats', 'data-security-platform/detect-and-prevent-insider-threats.html', 'detect-and-prevent-insider-threats.html', None, 'i-detect'),
    U('Microsoft 365 Security', 'data-security-platform/microsoft-365-security.html', None, '365.svg'),
    U('Cloud Data Security', 'data-security-platform/cloud-data-security.html', None, None, 'i-cloud'),
    U('Ransomware Protection', 'data-security-platform/ransomware-protection-solution.html', 'ransomware-protection-solution.html', None, 'i-protect'),
    U('Remote Worker Security', 'data-security-platform/remote-worker-monitoring.html', None, None, 'i-home'),
    U('Zero Trust', 'data-security-platform/zero-trust.html', None, None, 'i-trust'),
  ]),
  ('identity', 'Identity Access Management', 'i-key', [
    U('Active Directory Security', 'data-security-platform/active-directory-security-tool.html', 'active-directory-security-tool.html', 'ad.svg'),
    U('Active Directory Self Service', 'active-directory-self-service/', None, None, 'i-user'),
    U('Manage Inactive AD Accounts', 'data-security-platform/active-directory-cleanup.html', None, None, 'i-history'),
    U('AD Password Expiry Notifications', 'data-security-platform/password-expiration-notification.html', None, None, 'i-mail'),
    U('Privileged Access Management', 'data-security-platform/privileged-access-management.html', None, None, 'i-lock'),
  ]),
  ('compliance', 'Compliance', 'i-clipboard', [
    U(n, 'compliance/' + f, f, None, 'i-check') for n, f in [
      ('PCI DSS Compliance', 'pci-compliance.html'), ('GDPR Compliance', 'gdpr-compliance.html'), ('CCPA Compliance', 'ccpa-compliance.html'),
      ('SOX Compliance', 'sox-compliance.html'), ('GLBA Compliance', 'glba-compliance.html'), ('HIPAA Compliance', 'hipaa-compliance.html'),
      ('FISMA Compliance', 'fisma-compliance.html'), ('CMMC Compliance', 'cmmc-compliance.html'), ('CJIS Compliance', 'cjis-compliance.html'),
      ('ISO Compliance', 'iso-compliance.html')]
  ]),
  ('industry', 'Industry', 'c-building', [
    U('Finance/Banking Industry', 'industry/finance.html', 'industry-finance.html', None, 'c-scale'),
    U('Healthcare Industry', 'industry/healthcare.html', 'industry-healthcare.html', None, 'c-heart'),
    U('Education Industry', 'industry/education.html', 'industry-education.html', None, 'c-book'),
    U('Government', 'industry/government.html', 'industry-government.html', None, 'c-building'),
    U('Technology Sector', 'industry/technology.html', None, None, 'i-server'),
  ]),
  ('it-management', 'IT Management', 'c-cog', [
    U('IT Operations', 'data-security-platform/it-operations.html', None, None, 'c-cog'),
    U('Restore Deleted Objects', 'data-security-platform/restore-deleted-ad-objects.html', None, None, 'i-restore'),
    U('Rollback Unwanted Changes', 'data-security-platform/rollback-active-directory-changes.html', None, None, 'i-refresh'),
    U('Session Recording', 'data-security-platform/session-recording.html', None, None, 'i-calendar'),
    U('Server Health Check', 'data-security-platform/health-monitoring.html', None, None, 'i-server'),
  ]),
]
n_uc = sum(len(g[3]) for g in UC)
groups_html = '\n'.join(group(gid, t, icon, [tile(n, h, '', ICON + lg if lg else None, i) for n, h, lg, i in items])
                        for gid, t, icon, items in UC)
main = f'''  <section class="co-hero" id="top">
    <div class="wrap">
      {crumb(('Use Cases', None))}
      <h1 class="co-h1">Lepide <em>use cases</em></h1>
      <p class="co-lede">From auditing and reporting to compliance, data security and IT management: find what you need Lepide to do, then see how it does it.</p>
      <ul class="co-stats" aria-label="At a glance"><li><b>{n_uc}</b>use cases</li><li><b>{len(UC)}</b>areas</li></ul>
    </div>
  </section>

{jumpbar([(g[0], g[1], len(g[3])) for g in UC], '', 'Use case areas')}

  <div class="wrap co-sec tight">
    <div class="co-finder" style="margin-top:6px">{searchbox('coUseQ', 'Search use cases, for example ransomware or HIPAA', 'Search use cases')}</div>
    <p class="co-empty" role="status">No use case matches “<b></b>”. <a href="contact-us.html">Tell us what you need</a>.</p>
{groups_html}
  </div>
{final()}'''
page('use-cases.html', 'Lepide Use Cases', 'Lepide use cases across auditing and reporting, data security, identity access management, compliance, industry and IT management.', main)

# ===================================================================== shared contact bits
SUPPORT_LINES = f'''<ul class="co-lines">
        <li><a href="mailto:support@lepide.com"><i>{ic('i-mail')}</i><span><small>Email</small><b>support@lepide.com</b></span><em>Write</em></a></li>
        <li><a href="tel:+18008140578"><i>{ic('phone')}</i><span><small>USA/Canada</small><b>+1 800 814 0578</b></span><em>Call</em></a></li>
        <li><a href="tel:+442080995403"><i>{ic('phone')}</i><span><small>UK/Europe</small><b>+44 20 8099 5403</b></span><em>Call</em></a></li>
      </ul>'''
DESK = '<p class="co-pill" data-desk style="margin-top:18px"><span class="dot live"></span><span class="s">Desk open now</span></p>'

def office(city, country, tz, tzl, addr, phone, phone_href):
    return f'''<article class="co-office co-rv">
          <header><h3>{e(country)}</h3><span class="co-pill"><span class="dot live"></span>{e(city)}</span></header>
          <time data-tz="{tz}"><span class="t">--:--</span><small>{e(tzl)} local time</small></time>
          <address>{addr}</address>
          <p class="co-olinks"><a href="tel:{phone_href}">{e(phone)}</a><a href="mailto:support@lepide.com">support@lepide.com</a><a href="mailto:sales@lepide.com">sales@lepide.com</a></p>
        </article>'''

OFFICES = '\n        '.join([
    office('Austin', 'United States', 'America/Chicago', 'Austin', '600 Congress Avenue 14th Floor<br>Austin, Texas 78701', '+1 800 814 0578', '+18008140578'),
    office('Flimwell', 'United Kingdom', 'Europe/London', 'UK', '10 Flimwell Park, Hawkhurst Rd, Flimwell,<br>Ticehurst, Wadhurst TN5 7FJ', '+44 20 8099 5403', '+442080995403'),
    office('Noida', 'India', 'Asia/Kolkata', 'Noida', 'B-57, Sector-57, Noida,<br>Uttar Pradesh 201301', '+1 800 814 0578', '+18008140578'),
])

SIZES = ['1-250', '251-500', '501-1,000', '1,001-2,500', '2,501-10,000', '10,000+']
def f_in(fid, name, label, typ='text', full=False, auto='', req=True, extra=''):
    cls = 'dm-f' + (' full' if full else '')
    a = f' autocomplete="{auto}"' if auto else ''
    return f'<div class="{cls}"><input id="{fid}" name="{name}" type="{typ}"{a} placeholder=" "{" required" if req else ""}{extra}><label for="{fid}">{e(label)}{"*" if req else ""}</label><em></em></div>'
def f_area(fid, name, label, req=True, minlen=0, maxlen=1000):
    mn = f' minlength="{minlen}"' if minlen else ''
    return f'<div class="dm-f full area"><textarea id="{fid}" name="{name}" placeholder=" " maxlength="{maxlen}"{mn}{" required" if req else ""}></textarea><label for="{fid}">{e(label)}{"*" if req else ""}</label><span class="co-count" aria-hidden="true"></span><em></em></div>'
def f_country(fid, name='country', label='Country', full=False):
    return f'<div class="dm-f sel{" full" if full else ""}"><select id="{fid}" name="{name}" data-countries required><option value="" disabled selected hidden></option></select><label for="{fid}">{e(label)}*</label><em></em></div>'
def f_chips(name, legend, opts, five=False, req=True, cls=''):
    ch = ''.join(f'<label><input type="radio" name="{name}" value="{e(o)}"{" required" if req and i == 0 else ""}><span>{e(o)}</span></label>' for i, o in enumerate(opts))
    return f'<fieldset class="dm-size full{cls}"{" data-req" if req else ""}><legend>{e(legend)}{"*" if req else " (optional)"}</legend><div class="dm-chips{" co-chips5" if five else ""}">{ch}</div><em></em></fieldset>'
def done(did, form_id, title, body, steps, alt):
    st = ''.join(f'<li><b>{e(b)}</b><span>{e(s)}</span></li>' for b, s in steps)
    return f'''<div class="dm-done" id="{did}" tabindex="-1" hidden>
          <span class="dm-tick" aria-hidden="true"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l7.5 7.5L37 19"/></svg></span>
          <h2>{title}</h2>
          <p>{e(body)}</p>
          <ol class="dm-next">{st}</ol>
          {alt}
          <p class="co-note">This is a concept page. Nothing was sent. <button type="button" class="co-linkbtn" data-reset="{form_id}">Fill in the form again</button></p>
        </div>'''
LEGAL = '<p class="dm-legal">By submitting the form you agree to the terms in our <a href="privacy-policy.html">privacy policy</a>.</p>'
DEAL_TERMS = '<p class="co-terms"><a href="https://www.lepide.com/deal-register-terms-and-conditions.html">View our terms and conditions on deal registrations</a></p>'

# ===================================================================== CONTACT US
form = f'''<div class="dm-card co-rv in">
        <form class="co-form" id="coContact" data-done="coContactDone" novalidate aria-labelledby="coContactT">
          <h2 id="coContactT">Send us a message</h2>
          <p class="co-req">Fields marked with an asterisk (*) are required.</p>
          <div class="dm-grid">
            {f_chips('reason', 'What can we help with', ['Sales and pricing', 'A demo', 'Technical support', 'Becoming a partner', 'Something else'], cls=' co-reasons')}
            <p class="co-route full" data-route-for="Technical support" hidden>For the fastest help, call support on <a href="tel:+18008140578">+1 800 814 0578</a> or <a href="tel:+442080995403">+44 20 8099 5403</a> and choose option 2, or email <a href="mailto:support@lepide.com">support@lepide.com</a>. Critical issues get a first response within 2 hours, 24x5. <a href="support.html#triage">More ways to get help</a></p>
            <p class="co-route full" data-route-for="A demo" hidden>You can pick a time yourself: <a href="lepide-demo.html">book a demo</a> and choose a slot, or <a href="in-browser-demo.html">try the live demo</a> now with just your work email.</p>
            <p class="co-route full" data-route-for="Becoming a partner" hidden>Partner applications have their own form with the details we need: <a href="become-a-partner.html">apply to become a partner</a>.</p>
            {f_in('cFirst', 'firstname', 'First Name', auto='given-name', extra=' data-name')}
            {f_in('cLast', 'lastname', 'Last Name', auto='family-name')}
            {f_in('cEmail', 'email', 'Business Email', 'email', True, 'email', extra=' inputmode="email" data-business')}
            {f_in('cPhone', 'phone', 'Phone (optional)', 'tel', auto='tel', req=False, extra=' inputmode="tel"')}
            {f_in('cCompany', 'company', 'Company Name', auto='organization')}
            {f_country('cCountry', full=True)}
            {f_chips('size', 'Company size', SIZES, req=False)}
            {f_area('cDesc', 'description', 'How can we help?', minlen=10)}
          </div>
          <button class="dm-go" type="submit"><span>Send message</span><i aria-hidden="true">→</i></button>
          {LEGAL}
        </form>
        {done('coContactDone', 'coContact', 'Thanks, <span data-name-out>there</span>. We’ve got your message.', 'It goes to the team that handles your topic, and they reply by email.', [('We read it', 'Your message goes to sales, support or partners, depending on what you chose.'), ('We reply', 'By email, or by phone if you left a number.'), ('Urgent technical issue?', 'Call support and choose option 2: critical issues get a first response within 2 hours, 24x5.')], '<a class="btn btn-outline dm-alt" href="in-browser-demo.html">While you wait, launch the online demo</a>')}
      </div>'''
main = f'''  <section class="co-hero" id="top">
    <div class="wrap co-formhero co-formfirst">
      <div>
        {crumb(('Contact us', None))}
        <h1 class="co-h1">Contact us</h1>
        <p class="co-lede" style="margin-top:22px">Ask about products, pricing or partnerships, or get help with Lepide. Tell us what you need and your message goes to the right team.</p>
        <ul class="co-lines">
          <li><a href="mailto:sales@lepide.com"><i>{ic('i-mail')}</i><span><small>Sales</small><b>sales@lepide.com</b></span><em>Write</em></a></li>
          <li><a href="lepide-demo.html"><i>{ic('i-calendar')}</i><span><small>See it live</small><b>Book a personalized demo</b></span><em>Book</em></a></li>
          <li><a href="lepide-pricing.html"><i>{ic('i-clipboard')}</i><span><small>Pricing</small><b>Get a custom quote</b></span><em>Quote</em></a></li>
        </ul>
      </div>
      {form}
    </div>
  </section>

  <section class="co-sec co-band" id="support" aria-labelledby="supT">
    <div class="wrap co-split">
      <div class="co-rv">
        <h2 class="co-h2" id="supT">Already a customer? Contact support</h2>
        <p class="co-intro">Support engineers are on hand 24x5, and at the weekend by prior arrangement. Call and choose option 2: critical issues get a first response within 2 hours. <a href="support.html#targets">See all response targets</a></p>
        {DESK}
      </div>
      <div class="co-rv">{SUPPORT_LINES}</div>
    </div>
  </section>

  <section class="co-sec last" id="locations" aria-labelledby="locT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="locT">Our Locations</h2><p>Three offices across the United States, the United Kingdom and India.</p></div>
      <div class="co-offices">
        {OFFICES}
      </div>
    </div>
  </section>
{final()}'''
page('contact-us.html', 'Contact Us | Lepide', 'Contact Lepide sales or support, or find our offices in the United States, the United Kingdom and India.', main, js=['assets/countries.js'], demo_css=True)

# ===================================================================== SUPPORT
OPTS = [
  ('Evaluation Support', 'i-search', '24x5', 'Evaluation Support is provided through the 15-day trial at the same level as Full Support, to help ensure you get the most from your Lepide Data Security Platform trial.', ''),
  ('Full Support', 'c-buoy', '24x5', 'Included with any Lepide Data Security Platform license purchase and product updates or hotfixes, offers industry competitive response time to technical issues.', ' feature'),
  ('Limited Support', 'i-clock', '8am-5pm, Mon-Fri', 'Support during local business hours 8am-5pm (from Monday to Friday) and periodic access to Lepide Data Security Platform updates and hotfixes.', ''),
  ('Professional Services', 'c-wrench', 'On request', 'Full professional service options to validate installation and configuration of Lepide Data Security Platform, ensuring we are addressing your key business challenges.', ''),
]
cards = '\n        '.join(f'<article class="co-card co-rv{cls}"><span class="ic">{ic(i)}</span><span class="co-pill">{e(h)}</span><h3>{e(t)}</h3><p>{e(p)}</p></article>' for t, i, h, p, cls in OPTS)
GUIDE = 'https://www.lepide.com/guide/lepide-customer-support-reference-guide.pdf'
main = f'''  <section class="co-hero" id="top">
    <div class="wrap">
      {crumb(('Company', None), ('Support', None))}
      <h1 class="co-h1">Support.</h1>
      <p class="co-lede">Support engineers are on hand 24x5 by phone, email and the Customer Portal. Tell us how urgent it is and you get a first response within the targets below.</p>
      <ul class="co-stats" aria-label="At a glance"><li><b>2 hours</b>first response to critical issues</li><li><b>24x5</b>support desk</li><li><b>98%</b>customer satisfaction</li></ul>
      <div class="co-actions"><a class="btn btn-primary" href="#triage">Get help now</a><a class="btn btn-outline" href="https://www.lepide.com/customerportal/">Customer Portal</a></div>
    </div>
  </section>

  <section class="co-sec tight co-triage" id="triage" aria-labelledby="triT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="triT">What do you need help with?</h2><p>Pick the closest match. The faster route depends on how urgent it is.</p></div>
      <div class="co-routes">
        <article class="co-routec urgent co-rv"><span class="co-sev">High severity</span><h3>Lepide is down, or production is affected</h3><p>The solution is inoperable, audit data is missing from reports, or your infrastructure is slowing down.</p>
          <p class="co-call"><a href="tel:+18008140578">+1 800 814 0578</a><a href="tel:+442080995403">+44 20 8099 5403</a></p><p class="co-small">Call and choose <b>option 2</b> for the next available engineer. First response within <b>2 hours</b> (Full Support, 24x5).</p></article>
        <article class="co-routec co-rv"><span class="co-sev med">Medium or low</span><h3>How do I configure or tune something?</h3><p>Report tuning, configuration changes, a general question or a feature request.</p>
          <p class="co-btns"><a class="btn btn-primary" href="knowledgebase.html">Search the knowledgebase</a><a class="btn btn-outline" href="how-to.html">How-to guides</a></p><p class="co-small">Still stuck? Email <a href="mailto:support@lepide.com">support@lepide.com</a>. It goes to a ticketing system watched 24x5.</p></article>
        <article class="co-routec co-rv"><span class="co-sev acct">Account</span><h3>Licences, renewals and your tickets</h3><p>Check a licence, follow up a support ticket you raised, or download updates and hotfixes.</p>
          <p class="co-btns"><a class="btn btn-outline" href="https://www.lepide.com/customerportal/">Open the Customer Portal</a></p><p class="co-small">Using a free tool? Free tools are supported through the <a href="knowledgebase.html">knowledgebase</a> and the <a href="freeware.html">free tool pages</a>.</p></article>
      </div>
    </div>
  </section>

  <section class="co-sec co-band" id="targets" aria-labelledby="tarT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="tarT">Response targets.</h2><p>Set the severity when you raise a request. The engineer and you agree any change to it as you work through the issue.</p></div>
      <div class="co-tablewrap co-rv" tabindex="0" role="region" aria-labelledby="tarT">
        <table class="co-sla">
          <thead><tr><th scope="col">Severity</th><th scope="col">For example</th><th scope="col">Full and Evaluation Support<small>Monday to Friday, around the clock</small></th><th scope="col">Limited Support<small>Business hours, 8am to 5pm local time</small></th></tr></thead>
          <tbody>
            <tr><th scope="row"><span class="co-sev">High</span></th><td>The solution is inoperable or affects your IT environment, such as audit data missing from reports or production performance suffering.</td><td><b>2 hours</b></td><td><b>8 business hours</b></td></tr>
            <tr><th scope="row"><span class="co-sev med">Medium</span></th><td>Production is not affected and the solution works, but not as you want it to, such as configuration changes or report tuning.</td><td><b>4 hours</b></td><td><b>12 business hours</b></td></tr>
            <tr><th scope="row"><span class="co-sev low">Low</span></th><td>A minor issue that does not affect the solution or your environment, such as a general question, feedback or a feature request.</td><td><b>8 hours</b></td><td><b>24 business hours</b></td></tr>
          </tbody>
        </table>
      </div>
      <p class="co-small co-rv">Times are to the first response. Out of hours, email <a href="mailto:support@lepide.com">support@lepide.com</a> or use the Customer Portal and the clock starts when the desk opens. Weekend support is available by prior arrangement.</p>
      <div class="co-ready co-rv"><h3>Have this ready when you contact us</h3><ul><li>Your name and company</li><li>The product name and version number</li><li>What is happening, and its impact on your environment</li><li>The severity, from the table above</li><li>The best way and time to reach you</li></ul></div>
    </div>
  </section>


  <section class="co-sec tight" id="options" aria-labelledby="optT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="optT">Support options.</h2></div>
      <div class="co-cards">
        {cards}
      </div>
    </div>
  </section>

  <section class="co-sec co-band" id="guide" aria-labelledby="guideT">
    <div class="wrap co-split">
      <div class="co-rv">
        <h2 class="co-h2" id="guideT">Lepide support reference guide.</h2>
        <p class="co-intro">Need more information about how we can provide you with unparalleled support for Lepide Data Security Platform? Download this full list of support options and an explanation of how to contact our team.</p>
        <div class="co-actions"><a class="btn btn-primary" href="{GUIDE}">Download Support Guide</a></div>
      </div>
      <a class="co-guide co-rv" href="{GUIDE}" aria-label="Download the Lepide support reference guide (PDF)">
        <span class="co-book"><span class="co-book-k">Lepide</span><span class="co-book-t">Customer support reference guide</span><span class="co-book-l"><i></i><i></i><i></i><i></i></span><span class="co-book-f">PDF</span></span>
      </a>
    </div>
  </section>

  <section class="co-sec last" id="contact" aria-labelledby="conT">
    <div class="wrap co-split">
      <div class="co-rv">
        <h2 class="co-h2" id="conT">Contact our support team.</h2>
        <p class="co-intro">On the phone, choose option 2 to reach the next available engineer. If nobody is free, leave a voicemail and an engineer calls you back within the response targets. Support is on hand 24x5, and at the weekend by prior arrangement.</p>
        {DESK}
      </div>
      <div class="co-rv">{SUPPORT_LINES}</div>
    </div>
  </section>
{final('Still stuck? <strong>We will help.</strong>', btns='<a class="btn btn-primary" href="mailto:support@lepide.com">Email support</a><a class="btn btn-outline" href="https://www.lepide.com/customerportal/">Customer Portal</a>')}'''
page('support.html', 'Lepide Support', 'Get help with Lepide: what to do for urgent issues, response targets for each support plan, and how to contact our support engineers.', main)

# ===================================================================== CAREERS
JOBS = [
  ('Sales Development Representative', 'Sales', 'Austin, Texas', 'America/Chicago', 'careers/sales-development-representative-team-leader.html'),
  ('Product Developer', 'Development', 'NOIDA, India', 'Asia/Kolkata', 'careers/product-developer.html'),
  ('Account Manager', 'Sales', 'London, UK', 'Europe/London', 'careers/sales-role-uk.html'),
  ('Account Manager', 'Sales', 'Austin, USA', 'America/Chicago', 'careers/sales-role-usa.html'),
]
from collections import Counter
dc = Counter(j[1] for j in JOBS)
tabs = f'<button type="button" role="tab" aria-selected="true" data-dept="all">All <small>{len(JOBS)}</small></button>' + ''.join(
    f'<button type="button" role="tab" aria-selected="false" tabindex="-1" data-dept="{d}">{d} <small>{dc[d]}</small></button>' for d in ['Development', 'Sales'])
jobs = '\n        '.join(f'''<li data-dept="{d}"><a class="co-job" href="{LV + u}"><div><h3>{e(t)}</h3><p><span>{ic('pin')}{e(loc)}</span><span>{ic('brief')}{e(d)}</span></p></div><span class="co-local" data-tz="{tz}"><small>Local time</small><span class="t">--:--</span></span><span class="go">View Details {ARROW}</span></a></li>''' for t, d, loc, tz, u in JOBS)
main = f'''  <section class="co-hero" id="top">
    <div class="wrap">
      {crumb(('Company', None), ('Careers', None))}
      <h1 class="co-h1">Lepide <em>Careers</em></h1>
      <p class="co-lede">Help organizations protect their data and identities. Our open roles are below, across our offices in Austin, London and Noida.</p>
      <ul class="co-stats" aria-label="At a glance"><li><b>{len(JOBS)}</b>open roles</li><li><b>3</b>global offices</li><li><b>100+</b>employees</li></ul>
    </div>
  </section>

  <section class="co-sec tight" id="jobs" aria-labelledby="jobsT">
    <div class="wrap">
      <h2 class="sr-only" id="jobsT">Open roles</h2>
      <div class="co-tabs" role="tablist" aria-label="Filter roles by team">{tabs}</div>
      <ul class="co-jobs" aria-live="polite">
        {jobs}
      </ul>
    </div>
  </section>

  <section class="co-sec co-band last" id="life" aria-labelledby="lifeT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="lifeT">Get to know us.</h2><p>Since 2005, we’ve empowered thousands of companies to protect and manage their unstructured data effectively.</p></div>
      <div class="co-paths">
        <a class="co-path co-rv" href="about-us.html"><span class="ic">{ic('i-shield')}</span><h3>About Lepide</h3><p>Our mission, who we are, and why we exist.</p><span class="go">About us <i aria-hidden="true">→</i></span></a>
        <a class="co-path co-rv" href="meet-the-team.html"><span class="ic">{ic('i-users')}</span><h3>Meet the team</h3><p>The people who build, sell and support Lepide.</p><span class="go">Meet the team <i aria-hidden="true">→</i></span></a>
        <a class="co-path co-rv" href="contact-us.html#locations"><span class="ic">{ic('pin')}</span><h3>Our locations</h3><p>Austin, Texas. Flimwell, United Kingdom. Noida, India.</p><span class="go">See our offices <i aria-hidden="true">→</i></span></a>
      </div>
    </div>
  </section>'''
page('careers.html', 'Lepide Careers', 'Open roles at Lepide in development and sales, across Austin, London and Noida.', main)

# ===================================================================== PARTNERS
partners = json.loads((ROOT / 'assets/partners-data.js').read_text(encoding='utf-8').split('window.LP_PARTNERS = ', 1)[1].strip().rstrip(';'))
n_names = len({p['name'] for p in partners if p['name'] != 'Contact Lepide Directly'})
n_countries = len({p['country'] for p in partners})
BEN = [
  ('Create more opportunities', 'c-trend', 'Help customers solve critical identity and data security challenges. Expand your offering, open new conversations, and create more opportunities within your customer base.'),
  ('Win with expert support', 'c-buoy', 'Get the resources and expertise you need throughout the sales cycle. From enablement and technical guidance to marketing support, our team works alongside you to help move opportunities forward.'),
  ('Grow your revenue', 'i-dashboards', 'Build a profitable partnership with competitive margins and new revenue opportunities. Lepide helps you turn growing demand for identity and data security into sustainable business growth.'),
  ('Deliver more customer value.', 'i-shield', 'Give your customers greater visibility into identities, permissions, sensitive data, and risk. Help them strengthen their security posture, reduce exposure, and demonstrate measurable value.'),
]
FIT = [
  ('Want a vendor that values the partnership', 'Tired of vendors competing with you, changing the rules, or leaving you to go it alone? Lepide puts the partnership first, with a team that’s responsive, transparent, and committed to you.'),
  ('Need security that makes commercial sense', 'If customers are pushing back on the rising cost of security, Lepide gives you a compelling alternative. Deliver powerful identity and data security capabilities without the price tag.'),
  ('Help customers reduce identity and data risk', 'Give customers greater visibility into identities, permissions, privilege, and sensitive data so they can uncover risk and take action before it becomes a security incident.'),
  ('Want to grow your security business', 'Create new revenue opportunities, strengthen existing customer relationships, and differentiate your offering with identity and data security capabilities.'),
]
cards = '\n        '.join(f'<article class="co-card co-rv"><span class="ic">{ic(i)}</span><h3>{e(t)}</h3><p>{e(p)}</p></article>' for t, i, p in BEN)
fit = '\n        '.join(f'<li class="co-rv"><i>{ic("i-check")}</i><div><b>{e(t)}</b><span>{e(p)}</span></div></li>' for t, p in FIT)
PATHS = f'''<div class="co-paths">
        <a class="co-path co-rv" href="become-a-partner.html"><span class="ic">{ic('hand')}</span><h3>Become a partner</h3><p>We offer a simple program that feeds, rewards and protects our most valued partners.</p><span class="go">Apply now <i aria-hidden="true">→</i></span></a>
        <a class="co-path co-rv" href="find-a-partner.html"><span class="ic">{ic('i-globe')}</span><h3>Locate a partner</h3><p>Learn more about our current partner coverage.</p><span class="go">Partner locator <i aria-hidden="true">→</i></span></a>
        <a class="co-path co-rv" href="register-a-deal.html"><span class="ic">{ic('i-clipboard')}</span><h3>Register a deal</h3><p>Tell us about an opportunity you have that you would like expert support with.</p><span class="go">Register a deal <i aria-hidden="true">→</i></span></a>
      </div>'''
main = f'''  <section class="co-hero" id="top">
    <div class="wrap">
      {crumb(('Partner', None))}
      <h1 class="co-h1">Lepide <em>Partner Program</em></h1>
      <p class="co-lede">Join the Lepide Partner Program and grow your business by helping organizations strengthen identity security, protect sensitive data, and reduce risk.</p>
      <ul class="co-stats" aria-label="At a glance"><li><b>{n_names}</b>partners</li><li><b>{n_countries}</b>countries</li></ul>
      <div class="co-actions"><a class="btn btn-primary" href="become-a-partner.html">Become a partner</a><a class="btn btn-outline" href="https://www.lepide.com/partnersportal/">Partner portal</a></div>
    </div>
  </section>

  <section class="co-sec tight" id="why" aria-labelledby="whyT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="whyT">Why partner with Lepide?</h2></div>
      <div class="co-cards">
        {cards}
      </div>
    </div>
  </section>

  <section class="co-sec co-band" id="fit" aria-labelledby="fitT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="fitT">Is the Lepide Partner Program right for you?</h2><p>The Lepide Partner Program is built for organizations that want to grow their security offering, create new revenue opportunities, and help customers reduce identity and data security risk. You’re a great fit if you:</p></div>
      <ul class="co-fit">
        {fit}
      </ul>
    </div>
  </section>

  <section class="co-sec last" id="next" aria-labelledby="nextT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="nextT">Where to next?</h2></div>
      {PATHS}
    </div>
  </section>'''
page('partners.html', 'Lepide Partner Program | Grow Your Security Business', 'Join the Lepide Partner Program and grow your business by helping organizations strengthen identity security, protect sensitive data, and reduce risk.', main)

# ===================================================================== BECOME A PARTNER
form = f'''<div class="dm-card co-rv in">
        <form class="co-form" id="coApply" data-done="coApplyDone" novalidate aria-labelledby="coApplyT">
          <h2 id="coApplyT">Partner application</h2>
          <p class="co-req">All fields marked with an asterisk (*) are required.</p>
          <fieldset class="co-fs"><legend>Your company</legend>
            <div class="dm-grid">
              {f_in('aCompany', 'company', 'Company Name', full=True, auto='organization')}
              {f_in('aName', 'contact', 'Contact Name', auto='name', extra=' data-name')}
              {f_in('aPhone', 'phone', 'Phone No.', 'tel', auto='tel', extra=' inputmode="tel"')}
              {f_in('aEmail', 'email', 'Email ID', 'email', True, 'email', extra=' inputmode="email"')}
              {f_country('aCountry')}
              {f_in('aStaff', 'employees', 'No. of Employees', extra=' inputmode="numeric"')}
            </div>
          </fieldset>
          <fieldset class="co-fs"><legend>Partnership</legend>
            <div class="dm-grid">
              {f_chips('type', 'Partnership Type', ['VAR', 'MSP', 'SI', 'Distributor', 'Other'], five=True)}
              {f_in('aLive', 'live', 'Do you currently have a live opportunity?', full=True)}
              {f_in('aComp', 'competitors', 'Do you, or have you ever worked with our competitors?', full=True)}
              {f_in('aSource', 'source', 'How did you hear about Lepide?', full=True)}
              {f_area('aDesc', 'description', 'Request Description', minlen=10)}
            </div>
          </fieldset>
          <label class="co-check"><input type="checkbox" name="updates"><span>Tick this box if you want to receive product updates, news and other cool marketing stuff.</span></label>
          <button class="dm-go" type="submit"><span>Submit</span><i aria-hidden="true">→</i></button>
          {LEGAL}
          {DEAL_TERMS}
        </form>
        {done('coApplyDone', 'coApply', 'Thanks, <span data-name-out>there</span>. Your application is in.', 'Our partner team will review it and be in touch.', [('We review', 'The partner team looks at your company and the markets you serve.'), ('We talk', 'We set up a call to agree how we work together.'), ('You get set up', 'Access to the partner portal, enablement and deal registration.')], '<a class="btn btn-outline dm-alt" href="register-a-deal.html">Have an opportunity already? Register a deal</a>')}
      </div>'''
ticks = ''.join(f'<li><b>{e(t)}</b><span>{e(p)}</span></li>' for t, i, p in BEN)
main = f'''  <section class="co-hero" id="top">
    <div class="wrap co-formhero narrow co-formfirst">
      <div>
        {crumb(('Partner', 'partners.html'), ('Become a Partner', None))}
        <h1 class="co-h1">Become a <em>Partner</em></h1>
        <p class="co-lede">We offer a simple program that feeds, rewards and protects our most valued partners.</p>
        <ol class="co-steps">{ticks}</ol>
        <p class="co-intro" style="margin-top:22px; font-size:15px">Already a partner? <a href="https://www.lepide.com/partnersportal/">Open the partner portal</a> or <a href="register-a-deal.html">register a deal</a>.</p>
      </div>
      {form}
    </div>
  </section>'''
page('become-a-partner.html', 'Become a Lepide Partner | Join Our Partner Program', 'Apply to join the Lepide Partner Program: a simple program that feeds, rewards and protects our most valued partners.', main, js=['assets/countries.js'], demo_css=True)

# ===================================================================== FIND A PARTNER
main = f'''  <section class="co-hero" id="top">
    <div class="wrap">
      {crumb(('Partner', 'partners.html'), ('Find a Partner', None))}
      <h1 class="co-h1">Find a <em>Partner</em></h1>
      <p class="co-lede">Learn more about our current partner coverage. Pick your country to see the Lepide partners and distributors who can help you.</p>
      <div class="co-finder" id="coFinder" role="search">
        <label class="co-select"><span class="sr-only">Country</span><select id="coCountry"><option value="">All countries</option></select></label>
        <label class="co-search"><span class="sr-only">Search partners</span><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg><input id="coPartnerQ" type="search" placeholder="Search by name or city" autocomplete="off"></label>
        <div class="co-toggle" id="coType" role="group" aria-label="Partner type"><button type="button" data-type="all" aria-pressed="true">All</button><button type="button" data-type="Distributor" aria-pressed="false">Distributors</button><button type="button" data-type="Reseller" aria-pressed="false">Resellers</button></div>
      </div>
    </div>
  </section>

  <section class="co-sec tight last" aria-labelledby="coResult">
    <div class="wrap">
      <p class="co-result" id="coResult" role="status" aria-live="polite"></p>
      <ul class="co-partners" id="coPartners"></ul>
      <div class="co-more" id="coMore" hidden><button type="button" class="btn btn-outline">Show more partners</button></div>
      <div class="co-empty on" id="coNone" hidden>No partner matches that search. <button type="button" class="co-linkbtn" id="coReset">Show all partners</button> or <a href="contact-us.html">contact Lepide directly</a>.</div>
    </div>
  </section>

  <section class="co-sec co-band last" aria-labelledby="joinT">
    <div class="wrap">
      <div class="co-head co-rv"><h2 class="co-h2" id="joinT">Want to partner with Lepide?</h2><p>Join the Lepide Partner Program and grow your business by helping organizations strengthen identity security, protect sensitive data, and reduce risk.</p></div>
      {PATHS}
    </div>
  </section>'''
page('find-a-partner.html', 'Find a Lepide Partner Near You | Lepide', 'Find a Lepide partner or distributor near you.', main, js=['assets/partners-data.js'])

# ===================================================================== REGISTER A DEAL
form = f'''<div class="dm-card co-rv in">
        <form class="co-form" id="coDeal" data-done="coDealDone" novalidate aria-labelledby="coDealT">
          <h2 id="coDealT">Deal registration</h2>
          <p class="co-req">Please complete all required fields marked with an asterisk (*)</p>
          <fieldset class="co-fs"><legend>Partner</legend>
            <div class="dm-grid">
              {f_in('dPartner', 'partner', 'Partner Name', full=True, auto='organization')}
              {f_in('dPEmail', 'partner_email', 'Partner Email ID', 'email', auto='email', extra=' inputmode="email"')}
              {f_in('dPPhone', 'partner_phone', 'Partner Contact Number', 'tel', auto='tel', extra=' inputmode="tel"')}
            </div>
          </fieldset>
          <fieldset class="co-fs"><legend>End user</legend>
            <div class="dm-grid">
              {f_in('dFirst', 'first', 'End User First Name', extra=' data-name')}
              {f_in('dLast', 'last', 'End User Last Name')}
              {f_in('dEmail', 'email', 'End User Email', 'email', extra=' inputmode="email"')}
              {f_in('dCompany', 'company', 'End User Company')}
              {f_in('dPhone', 'phone', 'End User Phone Number', 'tel', True, extra=' inputmode="tel"')}
              {f_chips('size', 'End User Company Size', SIZES)}
            </div>
          </fieldset>
          <fieldset class="co-fs"><legend>Opportunity</legend>
            <div class="dm-grid">
              {f_area('dDetails', 'details', 'Details of Opportunity', minlen=10)}
              {f_in('dComp', 'competitors', 'Competitors', full=True)}
              {f_country('dCountry', full=True)}
            </div>
          </fieldset>
          <button class="dm-go" type="submit"><span>Submit</span><i aria-hidden="true">→</i></button>
          {DEAL_TERMS}
        </form>
        {done('coDealDone', 'coDeal', 'Deal registered for <span data-name-out>your customer</span>.', 'Our partner team will review the registration and confirm it with you.', [('We check it', 'We make sure the opportunity isn’t already registered.'), ('We confirm', 'You hear back from the partner team.'), ('We work it together', 'Technical guidance and sales support to help you win.')], '<a class="btn btn-outline dm-alt" href="https://www.lepide.com/partnersportal/">Open the partner portal</a>')}
      </div>'''
main = f'''  <section class="co-hero" id="top">
    <div class="wrap co-formhero narrow co-formfirst">
      <div>
        {crumb(('Partner', 'partners.html'), ('Register a Deal', None))}
        <h1 class="co-h1">Register a <em>Deal</em></h1>
        <p class="co-lede">Tell us about an opportunity you have that you would like expert support with.</p>
        <ol class="co-steps">
          <li><b>Win with expert support</b><span>From enablement and technical guidance to marketing support, our team works alongside you to help move opportunities forward.</span></li>
          <li><b>Grow your revenue</b><span>Build a profitable partnership with competitive margins and new revenue opportunities.</span></li>
        </ol>
        <p class="co-intro" style="margin-top:22px; font-size:15px">Not a partner yet? <a href="become-a-partner.html">Become a partner</a>. Read the <a href="https://www.lepide.com/deal-register-terms-and-conditions.html">deal registration terms</a>.</p>
      </div>
      {form}
    </div>
  </section>'''
page('register-a-deal.html', 'Register a Deal | Lepide Partner Program', 'Register an opportunity with Lepide and get expert support to win it.', main, js=['assets/countries.js'], demo_css=True)

# ===================================================================== PRIVACY POLICY
src = (LIVE / 'privacy-policy.html.htm').read_text(encoding='utf-8', errors='ignore')
intro = re.search(r'Privacy and Cookie Policy</strong></h1>\s*<p[^>]*>(.*?)</p>', src, re.S).group(1).strip()
body = src[src.index('<h2', src.index('Privacy and Cookie Policy')):src.index('newfooter')]
body = body[:body.rfind('</div>', 0, body.rfind('<footer') if '<footer' in body else len(body))]
body = re.sub(r'<(script|style)\b.*?</\1>', '', body, flags=re.S)
body = re.sub(r'<img[^>]*>', '', body)
body = re.sub(r'<div class="smallheading">(.*?)</div>', r'<h3>\1</h3>', body, flags=re.S)
body = re.sub(r'<h2[^>]*>\s*(?:<strong>)?(.*?)(?:</strong>)?\s*</h2>', r'\n<h2>\1</h2>', body, flags=re.S)
# a separate topic on the live page, shown there as a sub-heading
body = body.replace('<h3>Third Party Processors</h3>', '\n<h2>Third Party Processors</h2>')
# drop the page's closing call to action, which sits inside the same container
if 'Ready to simplify' in body:
    body = body[:body.rfind('<h2', 0, body.index('Ready to simplify'))]
body = re.sub(r'</?(div|span|section|center)[^>]*>', '', body)
body = re.sub(r'\s(class|style|id)="[^"]*"', '', body)
body = re.sub(r'\s+rel="nofollow"', ' rel="nofollow noopener"', body)
body = re.sub(r'<p>\s*(&nbsp;)?\s*</p>', '', body)
body = re.sub(r'[ \t]+', ' ', body)
body = re.sub(r'\n\s*\n+', '\n', body).strip()
# our own addition: the website's voice and chat assistant (listed under Third Party Processors, then its own section)
body += '\n' + re.sub(r'<!--.*?-->', '', (ROOT / 'tools/privacy-voice-assistant.html').read_text(encoding='utf-8'), flags=re.S).strip()
# split into sections at each h2 and give ids to headings
def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', html.unescape(re.sub(r'<[^>]+>', '', s)).lower()).strip('-')[:48]
parts = re.split(r'(?=<h2>)', body)
secs, toc = [], []
for part in parts:
    m = re.match(r'<h2>(.*?)</h2>', part, re.S)
    if not m:
        continue
    h2 = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    if h2.startswith('Ready to simplify'):   # the page's closing call to action, not policy text
        continue
    sid = slug(h2)
    subs = []
    def h3(mm):
        t = re.sub(r'<[^>]+>', '', mm.group(1)).strip().rstrip(':')
        i = sid + '-' + slug(t)
        subs.append((i, t))
        return f'<h3 id="{i}">{mm.group(1).strip()}</h3>'
    inner = re.sub(r'<h3>(.*?)</h3>', h3, part[m.end():], flags=re.S)
    secs.append(f'<section id="{sid}" aria-labelledby="{sid}H"><h2 id="{sid}H">{e(h2)}</h2>\n{inner.strip()}\n</section>')
    toc.append((sid, h2, subs))
doc = '\n'.join(secs)
# the numbered cookie tools list becomes a compact grid
doc = re.sub(r'<ol>', '<ol class="co-trackers">', doc, count=1)
def tracker(m):
    name, url = m.group(1).strip(), m.group(2)
    host = re.sub(r'^https?://(www\.)?', '', url).split('/')[0]
    return f'<li><a href="{url}" rel="nofollow noopener"><b>{name}</b><small>{host}</small></a></li>'
tl = re.search(r'<ol class="co-trackers">.*?</ol>', doc, re.S)
if tl:
    doc = doc[:tl.start()] + re.sub(r'<li>\s*(.*?)\s*-\s*<a href="([^"]+)"[^>]*>.*?</a>\s*</li>', tracker, tl.group(0), flags=re.S) + doc[tl.end():]
toc_html = ''.join(f'<li><a href="#{i}">{e(t)}</a>' + (('<ol class="sub">' + ''.join(f'<li><a href="#{si}">{e(st)}</a></li>' for si, st in subs) + '</ol>') if subs else '') + '</li>' for i, t, subs in toc)
main = f'''  <section class="co-hero" id="top">
    <div class="wrap">
      {crumb(('Legal', None), ('Privacy Policy', None))}
      <h1 class="co-h1">Privacy and <em>Cookie Policy</em></h1>
      <p class="co-lede">{intro}</p>
      <div class="co-actions"><a class="btn btn-outline" href="mailto:data-privacy@lepide.com">Email our Data Privacy Officer</a></div>
    </div>
  </section>

  <section class="co-sec tight last">
    <div class="wrap co-doc">
      <aside class="co-toc" aria-labelledby="tocT">
        <h2 id="tocT">On this page</h2>
        <ol>{toc_html}</ol>
        <div class="co-progress" aria-hidden="true"><i></i></div>
      </aside>
      <article class="co-prose">
{doc}
      </article>
    </div>
  </section>'''
page('privacy-policy.html', 'Lepide Privacy Policy', 'How Lepide collects, uses and protects personally identifiable information, and how we use cookies.', main)
print('toc:', [(t, [s[1] for s in subs]) for _, t, subs in toc])
