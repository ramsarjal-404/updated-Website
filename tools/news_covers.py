"""Covers for the News page in a soft, glossy 3D style: one object per story on a brand-blue field,
with the card body tinted to match (assets/news-cards.css). Each returns an inline SVG (600 x 300)."""

def _defs(u, c1, c2, glow):
    return f'''<defs>
  <linearGradient id="{u}F" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
  <linearGradient id="{u}W" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D3E0FF"/></linearGradient>
  <linearGradient id="{u}B" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#8CB1FF"/><stop offset="1" stop-color="#2D57DB"/></linearGradient>
  <linearGradient id="{u}N" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#3D69EE"/><stop offset="1" stop-color="#0F2A80"/></linearGradient>
  <linearGradient id="{u}H" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <filter id="{u}Z" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="34"/></filter>
  <filter id="{u}S" x="-40%" y="-40%" width="180%" height="190%"><feDropShadow dx="0" dy="16" stdDeviation="14" flood-color="#061447" flood-opacity=".38"/></filter>
</defs>
<rect width="600" height="300" fill="url(#{u}F)"/>
<circle cx="150" cy="40" r="150" fill="{glow}" opacity=".7" filter="url(#{u}Z)"/>
<circle cx="520" cy="290" r="130" fill="#0A1959" opacity=".25" filter="url(#{u}Z)"/>
<g fill="none" stroke="#fff" stroke-opacity=".16" stroke-width="1.5"><circle cx="470" cy="320" r="150"/><circle cx="470" cy="320" r="215"/><circle cx="470" cy="320" r="280"/></g>'''

def _tile(u, x, y, w, h, r, fill='W', rot=0, cls='fl', icon=''):
    """A glossy rounded tile: gradient body, a soft top highlight and a thin bright rim."""
    t = f' transform="rotate({rot} {x + w / 2} {y + h / 2})"' if rot else ''
    return (f'<g class="{cls}"><g{t}><g filter="url(#{u}S)"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#{u}{fill})"/></g>'
            f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h * .46:.0f}" rx="{max(r - 4, 2)}" fill="url(#{u}H)" opacity=".8"/>'
            f'<rect x="{x + .75}" y="{y + .75}" width="{w - 1.5}" height="{h - 1.5}" rx="{r}" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="1.5"/>{icon}</g></g>')

def _star(x, y, s=1, o=.9):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0-12c1.5 8 4 10.5 12 12-8 1.5-10.5 4-12 12-1.5-8-4-10.5-12-12 8-1.5 10.5-4 12-12z" fill="#fff" opacity="{o}"/>'

def _svg(body):
    return f'<svg class="ar-art" viewBox="0 0 600 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{body}</svg>'

ST = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'

def security(u='pSec'):
    """Statement on two PHP vulnerabilities: a glossy shield with a check, and two patch tiles."""
    shield = 'M0-92c27 21 58 31 92 31v62c0 60-39 99-92 120-53-21-92-60-92-120v-62c34 0 65-10 92-31z'
    patch = (f'<g transform="translate(455 101) rotate(-45)"><rect x="-26" y="-10" width="52" height="20" rx="10" {ST} stroke="#2D57DB" stroke-width="4"/>'
             f'<path d="M-4-10v20M4-10v20" stroke="#2D57DB" stroke-width="3"/></g>')
    return _svg(_defs(u, '#3567EA', '#0D2B7E', '#7FB0FF') + f"""
{_tile(u, 150, 92, 120, 120, 30, 'B', -14, 'fl2')}
<g class="fl"><g transform="translate(300 150)"><g filter="url(#{u}S)"><path d="{shield}" fill="url(#{u}W)"/></g>
  <path d="M0-74c23 17 49 26 76 27v53c0 50-32 82-76 100-44-18-76-50-76-100v-53c27-1 53-10 76-27z" fill="none" stroke="#fff" stroke-width="2" opacity=".9"/>
  <path d="M-34 4l24 24 46-50" {ST} stroke="url(#{u}N)" stroke-width="17"/></g></g>
{_tile(u, 418, 64, 74, 74, 20, 'W', 10, icon=patch)}
{_tile(u, 446, 168, 62, 62, 18, 'N', -8, icon='<path d="M480 184l-12 17h11l-4 14 13-18h-11z" fill="#fff"/>')}
{_star(112, 70, 1)}{_star(520, 46, .7, .7)}{_star(384, 252, .6, .6)}""")

def market(u='pMkt'):
    """Named a key player in a growing market: three glossy columns stepping up, a rising arrow and a medal."""
    def col(x, h, f):
        y = 248 - h
        return (f'<g class="fl"><g filter="url(#{u}S)"><path d="M{x} {y}h70v{h}h-70z" fill="url(#{u}{f})"/></g>'
                f'<path d="M{x} {y}l18-14h70l-18 14z" fill="#fff" opacity=".85"/><path d="M{x + 70} {y}l18-14v{h}l-18 14z" fill="#0A1959" opacity=".22"/>'
                f'<rect x="{x + 5}" y="{y + 5}" width="60" height="{min(h * .4, 40):.0f}" rx="4" fill="url(#{u}H)" opacity=".6"/></g>')
    return _svg(_defs(u, '#A7C1FF', '#4F79EE', '#E6EEFF') + f"""
{col(168, 70, 'W')}{col(258, 118, 'B')}{col(348, 170, 'N')}
<g class="fl2"><path d="M150 150c70-6 130-40 176-98" {ST} stroke="#fff" stroke-width="10"/><path d="M300 46l30 2-4 30" {ST} stroke="#fff" stroke-width="10"/></g>
<g class="fl"><g transform="translate(480 92)"><g filter="url(#{u}S)"><circle r="44" fill="url(#{u}W)"/></g><circle r="34" fill="none" stroke="#2D57DB" stroke-width="3" opacity=".35"/>
  <path d="M0-20l6 13 14 2-10 10 3 14-13-7-13 7 3-14-10-10 14-2z" fill="url(#{u}B)"/></g></g>
{_star(108, 236, .8)}{_star(540, 196, .6, .7)}""")

def research(u='pRes'):
    """The 2026 research report: fanned glossy pages, the front one carrying a donut and bars."""
    back = ''.join(f'<g class="fl2"><g transform="rotate({r} 300 158)"><rect x="222" y="48" width="156" height="206" rx="18" fill="#fff" opacity="{o}"/>'
                   f'<rect x="222.75" y="48.75" width="154.5" height="204.5" rx="18" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="1.5"/></g></g>'
                   for r, o in [(-22, .16), (-14, .24), (-6, .34)])
    bars = ''.join(f'<rect x="{262 + i * 20}" y="{226 - h}" width="12" height="{h}" rx="6" fill="url(#{u}{f})"/>'
                   for i, (h, f) in enumerate([(30, 'B'), (52, 'N'), (40, 'B'), (64, 'N')]))
    page = (f'<circle cx="306" cy="108" r="30" fill="none" stroke="#DCE6FF" stroke-width="13"/>'
            f'<circle cx="306" cy="108" r="30" fill="none" stroke="url(#{u}N)" stroke-width="13" stroke-linecap="round" stroke-dasharray="128 189" transform="rotate(-90 306 108)"/>{bars}')
    lens = f'<circle cx="444" cy="96" r="11" {ST} stroke="#fff" stroke-width="4.5"/><path d="M452 104l9 9" {ST} stroke="#fff" stroke-width="5"/>'
    return _svg(_defs(u, '#2C55D4', '#0A1D63', '#5E8DFF') + f"""{back}
{_tile(u, 228, 46, 156, 206, 18, 'W', 6, icon=page)}
{_tile(u, 418, 70, 58, 58, 16, 'B', 12, icon=lens)}
{_star(154, 84, 1)}{_star(470, 228, .7, .75)}""")

def ai(u='pAi'):
    """Lepide AI: a glossy orb with a spark, and tiles for the users, files and alerts it reasons over."""
    def ic(x, y, rot, f, path, col):
        return _tile(u, x, y, 62, 62, 17, f, rot, icon=f'<path d="{path}" {ST} stroke="{col}" stroke-width="4.5"/>')
    return _svg(_defs(u, '#8CAEFF', '#3A63E6', '#F0F5FF') + f"""
<defs><radialGradient id="{u}O" cx="36%" cy="30%" r="72%"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="#BFD8FF"/><stop offset=".7" stop-color="#4C7DF5"/><stop offset="1" stop-color="#14348F"/></radialGradient></defs>
<ellipse cx="300" cy="152" rx="150" ry="46" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2" transform="rotate(-14 300 152)"/>
<g class="fl"><g filter="url(#{u}S)"><circle cx="300" cy="150" r="74" fill="url(#{u}O)"/></g>
  <ellipse cx="276" cy="112" rx="34" ry="18" fill="#fff" opacity=".55" transform="rotate(-28 276 112)"/>
  <path d="M300 116c4 22 12 30 34 34-22 4-30 12-34 34-4-22-12-30-34-34 22-4 30-12 34-34z" fill="#fff"/></g>
{ic(116, 60, -14, 'W', 'M147 79a8 8 0 1 1-.1 0M133 105c0-9 6-13 14-13s14 4 14 13', '#2D57DB')}
{ic(132, 182, 10, 'N', 'M154 199h14l8 8v18h-22zM159 210h12M159 218h12', '#fff')}
{ic(424, 54, 12, 'W', 'M455 72l15 26h-30zM455 82v6M455 93v.5', '#2D57DB')}
{ic(436, 176, -10, 'B', 'M456 196h22a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5h-12l-8 7v-7h-2a5 5 0 0 1-5-5v-10a5 5 0 0 1 5-5z', '#fff')}
{_star(380, 62, .8)}{_star(226, 254, .6, .7)}""")

def inactive(u='pIna'):
    """Free tool for inactive AD accounts: two live user tiles and one gone quiet, with a moon."""
    def user(x, y, rot):
        cx, cy = x + 45, y + 44
        icon = (f'<circle cx="{cx}" cy="{cy - 6}" r="15" fill="url(#{u}B)"/>'
                f'<path d="M{cx - 25} {cy + 36}c0-15 10-22 25-22s25 7 25 22z" fill="url(#{u}B)"/>'
                f'<circle cx="{x + 74}" cy="{y + 17}" r="7" fill="#22C38E" stroke="#fff" stroke-width="2.5"/>')
        return _tile(u, x, y, 90, 104, 22, 'W', rot, icon=icon)
    return _svg(_defs(u, '#5C84F2', '#1E4299', '#A9C6FF') + f"""
{user(140, 104, -10)}{user(372, 96, 9)}
<g class="fl2" opacity=".6"><rect x="252" y="62" width="96" height="112" rx="24" fill="#fff" fill-opacity=".16" stroke="#fff" stroke-width="2.5" stroke-dasharray="7 8"/>
  <circle cx="300" cy="102" r="15" fill="#fff" fill-opacity=".55"/><path d="M274 150c0-16 11-23 26-23s26 7 26 23z" fill="#fff" fill-opacity=".55"/></g>
<g class="fl"><g transform="translate(330 190)"><g filter="url(#{u}S)"><circle r="32" fill="url(#{u}N)"/></g><circle r="31" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="1.5"/>
  <path d="M6-16a17 17 0 1 0 11 26 14 14 0 0 1-11-26z" fill="#fff"/></g></g>
{_star(96, 74, .9)}{_star(520, 248, .6, .7)}""")

def risk(u='pRsk'):
    """Free AD risk assessment: a glossy gauge reading high, with a warning tile and a directory tile."""
    import math
    def arc(a0, a1, r=96):
        pt = lambda a: (300 + r * math.cos(math.radians(a)), 214 - r * math.sin(math.radians(a)))
        (x0, y0), (x1, y1) = pt(a0), pt(a1)
        return f'M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}'
    nx, ny = 300 + 80 * math.cos(math.radians(38)), 214 - 80 * math.sin(math.radians(38))
    warn = f'<path d="M483 80l17 29h-34z" {ST} stroke="#fff" stroke-width="4.5"/><path d="M483 91v7M483 103v.5" {ST} stroke="#fff" stroke-width="4.5"/>'
    tree = ('<circle cx="120" cy="106" r="6" fill="#2D57DB"/><circle cx="107" cy="126" r="5" fill="#8CB1FF"/><circle cx="133" cy="126" r="5" fill="#8CB1FF"/>'
            '<path d="M120 112l-11 10M120 112l11 10" stroke="#2D57DB" stroke-width="2.5"/>')
    return _svg(_defs(u, '#B2C9FF', '#5F86F4', '#F2F6FF') + f"""
<g class="fl"><g filter="url(#{u}S)"><path d="M168 214a132 132 0 0 1 264 0z" fill="url(#{u}W)"/></g>
  <path d="M170 213a130 130 0 0 1 260 0" fill="none" stroke="#fff" stroke-width="2"/>
  <path d="{arc(176, 124)}" {ST} stroke="#C9D8FF" stroke-width="20"/>
  <path d="{arc(118, 66)}" {ST} stroke="url(#{u}B)" stroke-width="20"/>
  <path d="{arc(60, 6)}" {ST} stroke="url(#{u}N)" stroke-width="20"/>
  <path d="M300 214L{nx:.1f} {ny:.1f}" {ST} stroke="#0A1959" stroke-width="8"/>
  <circle cx="300" cy="214" r="15" fill="url(#{u}N)" stroke="#fff" stroke-width="3"/></g>
{_tile(u, 448, 62, 70, 70, 19, 'N', 10, icon=warn)}
{_tile(u, 92, 88, 56, 56, 16, 'W', -12, icon=tree)}
{_star(420, 252, .7)}{_star(196, 60, .7, .8)}""")

# local news page -> (cover, card tint, category label)
COVERS = {
    'news-lepide-statement-on-php-vulnerabilities.html': (security, 'mist', 'Statement'),
    'news-lepide-named-key-player-in-granular-permissions-market.html': (market, 'mist', 'Recognition'),
    'news-lepide-publishes-state-of-identity-and-data-security-2026-research-report.html': (research, 'navy', 'Research'),
    'news-lepide-ai-transforming-security-from-visibility-into-action.html': (ai, 'peri', 'Product launch'),
    'news-lepide-launches-free-tool-to-identify-inactive-active-directory-accounts.html': (inactive, 'lime', 'Free tool'),
    'news-lepide-launches-free-active-directory-risk-assessment-tool.html': (risk, 'mist', 'Free tool'),
}
