"""Illustrations for news stories that have no photo, drawn on the News page's brand-blue dotted card.
Each returns an inline SVG (600 x 300) that fills .ar-img. Used by tools/build_detail.py and the News page."""

FONT = 'font-family="Manrope, Open Sans, Arial, sans-serif"'

def _bg(uid, glow_x=300, glow_y=150):
    return f'''<defs>
  <pattern id="{uid}D" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="9" cy="9" r="1.6" fill="#fff" opacity=".22"/></pattern>
  <radialGradient id="{uid}G" cx="{glow_x / 6}%" cy="{glow_y / 3}%" r="55%"><stop offset="0" stop-color="#3987FF" stop-opacity=".55"/><stop offset="1" stop-color="#3987FF" stop-opacity="0"/></radialGradient>
  <filter id="{uid}S" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#030A28" flood-opacity=".45"/></filter>
</defs>
<rect width="600" height="300" fill="#1C4599"/><rect width="600" height="300" fill="url(#{uid}D)"/><rect width="600" height="300" fill="url(#{uid}G)"/>'''

def security(uid='nSec'):
    """A security statement: a shield with a check, and the two CVE records being remediated."""
    card = lambda y, cve: f'''<g class="fl" filter="url(#{uid}S)">
    <rect x="318" y="{y}" width="246" height="74" rx="16" fill="#fff"/>
    <rect x="336" y="{y + 18}" width="38" height="38" rx="10" fill="#FFF4D6"/>
    <path d="M355 {y + 27}v11M355 {y + 44}v.5" stroke="#B54700" stroke-width="4" stroke-linecap="round"/>
    <text x="388" y="{y + 34}" {FONT} font-size="19" font-weight="800" fill="#0A1959">{cve}</text>
    <text x="388" y="{y + 56}" {FONT} font-size="13.5" font-weight="700" fill="#8A5A00">Remediation planned</text>
  </g>'''
    return f'''<svg class="ar-art" viewBox="0 0 600 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
{_bg(uid, 180, 150)}
<g opacity=".5" fill="none" stroke="#fff"><circle cx="178" cy="150" r="96" stroke-opacity=".18"/><circle cx="178" cy="150" r="128" stroke-opacity=".1" stroke-dasharray="4 8"/></g>
<g class="fl" filter="url(#{uid}S)">
  <path d="M178 66c20 16 44 24 70 24v48c0 46-30 76-70 92-40-16-70-46-70-92V90c26 0 50-8 70-24z" fill="#fff"/>
  <path d="M178 84c16 12 34 18 54 19v35c0 36-22 59-54 72-32-13-54-36-54-72v-35c20-1 38-7 54-19z" fill="#EEF3FB"/>
  <path d="M152 146l18 18 36-38" fill="none" stroke="#1EA976" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
</g>
{card(70, 'CVE-2026-109618')}
{card(158, 'CVE-2026-109619')}
<g><rect x="470" y="36" width="72" height="26" rx="13" fill="#E5372F"/><text x="506" y="54" text-anchor="middle" {FONT} font-size="13" font-weight="800" fill="#fff">UPDATE</text></g>
</svg>'''

def research(uid='nRes'):
    """A research report: the 2026 report open on its findings, with the headline number beside it."""
    bars = ''.join(f'<rect x="{150 + i * 26}" y="{232 - h}" width="16" height="{h}" rx="4" fill="{c}"/>'
                   for i, (h, c) in enumerate([(52, '#C7D4EF'), (88, '#E5372F'), (66, '#1C4599'), (40, '#C7D4EF'), (74, '#1C4599')]))
    lines = ''.join(f'<rect x="150" y="{y}" width="{w}" height="7" rx="3.5" fill="#DCE3EF"/>' for y, w in [(118, 120), (132, 96), (146, 110)])
    return f'''<svg class="ar-art" viewBox="0 0 600 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
{_bg(uid, 220, 140)}
<g transform="rotate(-7 210 150)" opacity=".45"><rect x="150" y="40" width="160" height="214" rx="12" fill="#fff"/></g>
<g class="fl" filter="url(#{uid}S)">
  <rect x="132" y="38" width="170" height="226" rx="14" fill="#fff"/>
  <rect x="132" y="38" width="170" height="58" rx="14" fill="#0A1959"/><rect x="132" y="80" width="170" height="16" fill="#0A1959"/>
  <text x="150" y="66" {FONT} font-size="12" font-weight="800" letter-spacing="1.5" fill="#8FC6EC">RESEARCH</text>
  <text x="150" y="86" {FONT} font-size="20" font-weight="800" fill="#fff">2026</text>
  {lines}
  {bars}
</g>
<g class="fl2">
  <circle cx="300" cy="218" r="30" fill="none" stroke="#fff" stroke-width="9"/>
  <path d="M322 240l26 26" stroke="#fff" stroke-width="11" stroke-linecap="round"/>
</g>
<g class="fl" filter="url(#{uid}S)">
  <rect x="372" y="64" width="196" height="172" rx="18" fill="#fff"/>
  <circle cx="420" cy="118" r="30" fill="none" stroke="#E3EAF8" stroke-width="12"/>
  <circle cx="420" cy="118" r="30" fill="none" stroke="#1C4599" stroke-width="12" stroke-dasharray="132 189" transform="rotate(-90 420 118)" stroke-linecap="round"/>
  <text x="466" y="112" {FONT} font-size="34" font-weight="800" fill="#0A1959">10</text>
  <text x="466" y="134" {FONT} font-size="12.5" font-weight="700" fill="#666B74">environments</text>
  <text x="392" y="184" {FONT} font-size="14.5" font-weight="800" fill="#0A1959">Identity &amp; data</text>
  <text x="392" y="204" {FONT} font-size="14.5" font-weight="800" fill="#0A1959">risk assessments</text>
  <rect x="392" y="214" width="62" height="6" rx="3" fill="#E5372F"/>
</g>
</svg>'''

def ai(uid='nAi'):
    """The Lepide AI launch: the AI orb connected to identities, data and alerts, answering a question."""
    node = lambda x, y, d: f'<g><line x1="{x}" y1="{y}" x2="180" y2="150" stroke="#8FC6EC" stroke-opacity=".5" stroke-width="2" stroke-dasharray="3 6"/><circle cx="{x}" cy="{y}" r="22" fill="#fff"/><path d="{d}" fill="none" stroke="#1C4599" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
    user = 'M{0} {1}a6 6 0 1 1 0 .1M{2} {3}c0-7 5-10 11-10s11 3 11 10'
    return f'''<svg class="ar-art" viewBox="0 0 600 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
{_bg(uid, 180, 150)}
<defs><radialGradient id="{uid}O" cx="38%" cy="34%" r="70%"><stop offset="0" stop-color="#E6F2FF"/><stop offset=".35" stop-color="#8FC6EC"/><stop offset=".75" stop-color="#3987FF"/><stop offset="1" stop-color="#1C4599"/></radialGradient></defs>
{node(70, 72, 'M70 64a6 6 0 1 1-.1 0M59 84c0-7 5-10 11-10s11 3 11 10')}
{node(62, 226, 'M52 218h20l6 6v12H52zM60 226h10M60 232h10')}
{node(290, 46, 'M290 36l11 20h-22zM290 44v5M290 52v.5')}
<ellipse cx="180" cy="150" rx="104" ry="40" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="2" transform="rotate(-18 180 150)"/>
<g class="fl"><circle cx="180" cy="150" r="74" fill="#3987FF" opacity=".25"/><circle cx="180" cy="150" r="58" fill="url(#{uid}O)"/>
  <path d="M180 120c3 17 9 24 26 27-17 3-23 10-26 27-3-17-9-24-26-27 17-3 23-10 26-27z" fill="#fff"/></g>
<g class="fl" filter="url(#{uid}S)">
  <rect x="330" y="58" width="236" height="50" rx="20" fill="#2550A8"/><rect x="540" y="88" width="26" height="20" fill="#2550A8"/>
  <text x="350" y="89" {FONT} font-size="16" font-weight="700" fill="#fff">Who can access payroll?</text>
  <rect x="318" y="126" width="252" height="118" rx="20" fill="#fff"/><rect x="318" y="224" width="26" height="20" fill="#fff"/>
  <text x="340" y="158" {FONT} font-size="16" font-weight="800" fill="#0A1959">3 users have unused</text>
  <text x="340" y="180" {FONT} font-size="16" font-weight="800" fill="#0A1959">access to Payroll.</text>
  <rect x="340" y="198" width="96" height="30" rx="15" fill="#E8F5E9"/><text x="388" y="218" text-anchor="middle" {FONT} font-size="13.5" font-weight="800" fill="#1E8A5A">Fix access</text>
  <rect x="446" y="198" width="98" height="30" rx="15" fill="#EEF3FB"/><text x="495" y="218" text-anchor="middle" {FONT} font-size="13.5" font-weight="800" fill="#1C4599">Show users</text>
</g>
</svg>'''

# local news page file -> illustration
ART = {
    'news-lepide-statement-on-php-vulnerabilities.html': security,
    'news-lepide-publishes-state-of-identity-and-data-security-2026-research-report.html': research,
    'news-lepide-ai-transforming-security-from-visibility-into-action.html': ai,
}

def art_for(local, uid_suffix=''):
    f = ART.get(local)
    if not f: return ''
    return f(uid=f.__name__[:3] + uid_suffix)
