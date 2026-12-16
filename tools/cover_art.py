"""Scenes for the blog covers (tools/covers.py). Each scene draws an SVG (viewBox 0 0 480 300) in one of two visual
languages, styled by assets/covers.css:
  Radar      midnight, glowing scopes, networks and signals, with a red mark for the threat
  Blueprint  grid paper, white line drawings, dimension lines and mono annotations
Every scene has three layouts (c.v = 0, 1, 2), and every layout takes a seeded random generator and words from the
post (acronyms, numbers, event IDs, the "X vs Y" terms), so each cover is its own drawing."""
import html, math, re
from ig_icons import ICON

def f(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s

def esc(s):
    return html.escape(str(s), quote=False)

def I(name, x, y, s=1.0, cls='k-ic'):
    return f'<g class="{cls}" transform="translate({f(x - 12 * s)} {f(y - 12 * s)}) scale({f(s)})">{ICON.get(name, ICON["shield"])}</g>'

def C(x, y, r, cls='k-nd'):
    return f'<circle class="{cls}" cx="{f(x)}" cy="{f(y)}" r="{f(r)}"/>'

def E(x, y, rx, ry, cls='k-nd'):
    return f'<ellipse class="{cls}" cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}"/>'

def R(x, y, w, h, rx=6, cls='k-nd'):
    return f'<rect class="{cls}" x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}"/>'

def L(x1, y1, x2, y2, cls='k-ln'):
    return f'<line class="{cls}" x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}"/>'

def P(d, cls='k-ln'):
    return f'<path class="{cls}" d="{d}"/>'

def PL(pts, cls='k-nd'):
    return f'<polygon class="{cls}" points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}"/>'

def T(x, y, s, cls='k-tx', a='start'):
    return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="{a}">{esc(s)}</text>'

def poly(pts):
    return 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts)

def dim(x1, y1, x2, y2, label=''):
    a = math.atan2(y2 - y1, x2 - x1); nx, ny = -math.sin(a) * 5, math.cos(a) * 5
    out = L(x1, y1, x2, y2, 'k-dim') + L(x1 - nx, y1 - ny, x1 + nx, y1 + ny, 'k-dim') + L(x2 - nx, y2 - ny, x2 + nx, y2 + ny, 'k-dim')
    if label: out += T((x1 + x2) / 2 - nx * 2.2, (y1 + y2) / 2 - ny * 2.2 + 3, label, 'k-tx sm', 'middle')
    return out

def arrow(x1, y1, x2, y2, cls='k-ln k-flow', head='k-ln'):
    a = math.atan2(y2 - y1, x2 - x1); h = 7
    p1 = (x2 - h * math.cos(a - .45), y2 - h * math.sin(a - .45)); p2 = (x2 - h * math.cos(a + .45), y2 - h * math.sin(a + .45))
    return L(x1, y1, x2, y2, cls) + P(f'M{f(p1[0])} {f(p1[1])} L{f(x2)} {f(y2)} L{f(p2[0])} {f(p2[1])}', head)

def pill(x, y, label, cls='k-pill'):
    w = 14 + len(label) * 6.2
    return R(x - w / 2, y - 9, w, 18, 9, cls) + T(x, y + 3.5, label, 'k-tx pl' + (' hot' if 'hot' in cls else ''), 'middle')

def ticks(cx, cy, r, n=36, ln=6):
    return ''.join(L(cx + math.cos(a) * (r - ln), cy + math.sin(a) * (r - ln), cx + math.cos(a) * r, cy + math.sin(a) * r, 'k-tick')
                   for a in (i * 2 * math.pi / n for i in range(n)))

def wedge(cx, cy, r, rd):
    w = ''.join(P(f'M{f(cx)} {f(cy)} L{f(cx + r * math.cos(math.radians(a)))} {f(cy + r * math.sin(math.radians(a)))} '
                  f'A{f(r)} {f(r)} 0 0 1 {f(cx + r * math.cos(math.radians(a + 7)))} {f(cy + r * math.sin(math.radians(a + 7)))} Z', f'k-wedge o{k}')
                for k, a in enumerate(range(-42, 0, 7)))
    return f'<g class="k-spin" style="transform-origin:{f(cx)}px {f(cy)}px;animation-delay:-{f(rd.random() * 7)}s">{w}</g>'

def gear(cx, cy, r, teeth, cls):
    pts = [(cx + (r if k % 2 == 0 else r * .82) * math.cos(k * math.pi / teeth), cy + (r if k % 2 == 0 else r * .82) * math.sin(k * math.pi / teeth)) for k in range(teeth * 2)]
    return PL(pts, cls) + C(cx, cy, r * .38, 'k-ring')

def hexagon(x, y, r, cls='k-nd'):
    return PL([(x + r * math.cos(math.radians(60 * i + 30)), y + r * math.sin(math.radians(60 * i + 30))) for i in range(6)], cls)

def cyl(cx, y, rx, h, cls='k-nd strong'):
    return E(cx, y, rx, rx * .25, cls) + P(f'M{f(cx - rx)} {f(y)} L{f(cx - rx)} {f(y + h)} A{f(rx)} {f(rx * .25)} 0 0 0 {f(cx + rx)} {f(y + h)} L{f(cx + rx)} {f(y)}', 'k-ln')

def envelope(x, y, w, h, hot=False):
    return R(x, y, w, h, 5, 'k-hot' if hot else 'k-nd') + P(f'M{f(x)} {f(y + 2)} L{f(x + w / 2)} {f(y + h * .55)} L{f(x + w)} {f(y + 2)}', 'k-ln hot' if hot else 'k-ln')

def bars(x, y, w, rd, n=3, gap=13):
    return ''.join(R(x, y + k * gap, w * rd.uniform(.45, 1), 6, 3, 'k-bar2' if k else 'k-bar') for k in range(n))

def fig(c):
    return T(8, 294, c.fig)

# ================================================================== RADAR family
def r_scope(c):
    rd = c.rnd
    if c.v == 1:   # dome on the horizon
        cx, cy, r = 240, 290, 240
        s = ''.join(P(f'M{f(cx - r * k / 4)} {cy} A{f(r * k / 4)} {f(r * k / 4)} 0 0 1 {f(cx + r * k / 4)} {cy}', 'k-ring') for k in range(1, 5))
        s += ''.join(L(cx, cy, cx + math.cos(math.radians(a)) * r, cy - math.sin(math.radians(a)) * r, 'k-axis') for a in (30, 60, 90, 120, 150))
        s += wedge(cx, cy, r, rd)
        for k in range(rd.randint(5, 8)):
            a = math.radians(rd.uniform(15, 165)); d = r * rd.uniform(.3, .92); x, y = cx + math.cos(a) * d, cy - math.sin(a) * d
            s += (C(x, y, 5, 'k-hot k-pulse') + L(x, y - 6, x, y - 30, 'k-ln hot') + T(x, y - 36, c.label(0), 'k-tx hot', 'middle')) if k == 0 else C(x, y, 3, 'k-blip')
        return s + T(20, 284, f'RANGE {rd.randint(40, 300)}', 'k-tx sm')
    if c.v == 2:   # scope with a readout list
        cx, cy, r = 140, 150, 104
        s = ''.join(C(cx, cy, r * k / 3, 'k-ring') for k in (1, 2, 3)) + ticks(cx, cy, r + 7, 36, 4) + wedge(cx, cy, r, rd)
        s += L(cx - r, cy, cx + r, cy, 'k-axis') + L(cx, cy - r, cx, cy + r, 'k-axis')
        hot = rd.randrange(4)
        for k in range(4):
            y = 82 + k * 40; a = rd.uniform(0, 6.28); d = rd.uniform(.3, .85) * r
            s += C(cx + math.cos(a) * d, cy + math.sin(a) * d, 4.5 if k == hot else 3, 'k-hot k-pulse' if k == hot else 'k-blip')
            s += R(280, y - 15, 180, 30, 8, 'k-hot' if k == hot else 'k-nd') + C(296, y, 4, 'k-hot' if k == hot else 'k-blip')
            s += T(310, y + 4, c.label(0) if k == hot else f'SIGNAL {k + 1:02d}', 'k-tx' + (' hot' if k == hot else ''))
        return s + T(280, 56, 'CONTACTS', 'k-tx sm')
    cx, cy, r = 250, 150, 128; n = rd.randint(3, 5)
    s = ''.join(C(cx, cy, r * (k + 1) / n, 'k-ring') for k in range(n)) + ticks(cx, cy, r + 8, 48, 4)
    s += L(cx - r, cy, cx + r, cy, 'k-axis') + L(cx, cy - r, cx, cy + r, 'k-axis') + wedge(cx, cy, r, rd)
    for k in range(rd.randint(4, 7)):
        a = rd.random() * 6.283; d = r * (.25 + rd.random() * .65); x, y = cx + math.cos(a) * d, cy + math.sin(a) * d
        s += (C(x, y, 5, 'k-hot k-pulse') + L(x + 6, y - 6, x + 26, y - 22, 'k-ln hot') + T(x + 29, y - 24, c.label(k), 'k-tx hot')) if k < 1 else C(x, y, 3, 'k-blip')
    return s

def _infect(rd, n, edges, want):
    start = rd.randrange(n); inf = {start}; fr = [start]
    while fr and len(inf) < want:
        a = fr.pop(0)
        for x, y in edges:
            b = y if x == a else x if y == a else None
            if b is not None and b not in inf and len(inf) < want: inf.add(b); fr.append(b)
    return start, inf

def r_spread(c):
    rd = c.rnd; icon = 'lock' if 'ransom' in c.t else 'bug' if re.search('worm|malware|virus|trojan|bot', c.t) else 'alert'
    if c.v == 1:   # rings around a core
        pts = [(240, 150)] + [(240 + math.cos(k * 6.283 / 6 + .3) * 70, 150 + math.sin(k * 6.283 / 6 + .3) * 70) for k in range(6)]
        pts += [(240 + math.cos(k * 6.283 / 10) * 130, 150 + math.sin(k * 6.283 / 10) * 125) for k in range(10)]
        edges = {(0, k) for k in range(1, 7)} | {(1 + k, 7 + (k * 10) // 6) for k in range(6)} | {(7 + k, 7 + (k + 1) % 10) for k in range(10)}
    elif c.v == 2:   # a tree: server, switches, endpoints
        pts = [(240, 40)]; edges = set(); sw = rd.randint(3, 4)
        for k in range(sw):
            x = 60 + k * (360 / (sw - 1)); pts.append((x, 140)); edges.add((0, len(pts) - 1)); p = len(pts) - 1
            for j in range(rd.randint(2, 3)):
                pts.append((x + (j - 1) * 34, 240)); edges.add((p, len(pts) - 1))
    else:
        pts = []; cols, rows = rd.choice([(5, 3), (4, 3), (5, 4)])
        for i in range(cols):
            for j in range(rows):
                pts.append((60 + i * (360 / (cols - 1)) + rd.uniform(-22, 22), 50 + j * (200 / (rows - 1)) + rd.uniform(-18, 18)))
        edges = set()
        for a, p in enumerate(pts):
            for b in sorted(range(len(pts)), key=lambda b: (pts[b][0] - p[0]) ** 2 + (pts[b][1] - p[1]) ** 2)[1:3]: edges.add(tuple(sorted((a, b))))
    start, inf = _infect(rd, len(pts), edges, rd.randint(3, 6))
    s = ''.join(L(*pts[a], *pts[b], 'k-ln hot k-flow' if a in inf and b in inf else 'k-ln') for a, b in edges)
    for k, (x, y) in enumerate(pts):
        r = 17 if k == 0 and c.v else 14
        s += (C(x, y, r + 2, 'k-hot k-pulse' if k == start else 'k-hot') + I(icon, x, y, .65, 'k-ic hot')) if k in inf else (C(x, y, r) + I(rd.choice(['laptop', 'server', 'user', 'folder']), x, y, .58))
    x, y = pts[start]
    return s + T(x, y - 26, 'ENCRYPTING' if 'ransom' in c.t else 'PATIENT ZERO', 'k-tx hot', 'middle')

def r_ddos(c):
    rd = c.rnd
    if c.v == 1:   # traffic graph with the flood
        n = 40; x0, w = 30, 400 / n; spike = rd.randint(18, 28); run = rd.randint(6, 9)
        s = L(30, 240, 440, 240, 'k-axis') + L(30, 120, 440, 120, 'k-dash') + T(34, 112, 'THRESHOLD', 'k-tx sm')
        for k in range(n):
            hot = spike <= k < spike + run; h = rd.uniform(150, 200) if hot else rd.uniform(15, 70)
            s += R(x0 + k * w, 240 - h, w - 3, h, 2, 'k-hot' if hot else 'k-bar2')
        return s + I('server', 460, 230, .9) + T(x0 + spike * w, 30, f'{rd.randint(120, 990)}K REQ/S', 'k-tx hot')
    if c.v == 2:   # a swarm of bots on one server
        s = ''; tx, ty = 410, 150
        for i in range(5):
            for j in range(6):
                x, y = 40 + i * 52, 40 + j * 44; hot = rd.random() < .3
                s += L(x + 12, y, tx - 34, ty, 'k-ln hot faint' if hot else 'k-ln faint') + I('laptop', x, y, .62, 'k-ic hot' if hot else 'k-ic dim')
        return s + C(tx, ty, 34, 'k-hot k-pulse') + I('server', tx, ty, 1.1, 'k-ic hot') + T(tx, ty + 56, 'OVERLOAD', 'k-tx hot', 'middle')
    cx, cy = 300, 150
    s = C(cx, cy, 66, 'k-ring') + C(cx, cy, 92, 'k-ring dash') + C(cx, cy, 40, 'k-nd strong') + I('shield', cx, cy, 1.5)
    for k in range(rd.randint(20, 30)):
        a = math.radians(rd.uniform(110, 250)); d0 = rd.uniform(150, 260); d1 = rd.choice([96, 96, 70]); hot = rd.random() < .18
        s += L(cx + math.cos(a) * d0, cy + math.sin(a) * d0, cx + math.cos(a) * d1, cy + math.sin(a) * d1, 'k-ln hot' if hot else 'k-ln faint') + C(cx + math.cos(a) * d1, cy + math.sin(a) * d1, 2.6, 'k-hot' if hot else 'k-blip')
    return s + T(cx, cy + 112, f'{rd.randint(120, 990)}K REQ/S', 'k-tx hot', 'middle')

def r_phish(c):
    rd = c.rnd
    if c.v == 1:   # an envelope with a fake sign-in inside
        s = R(150, 40, 180, 140, 12, 'k-hot') + T(166, 64, 'SIGN IN', 'k-tx hot') + R(166, 80, 148, 22, 5) + R(166, 112, 148, 22, 5)
        s += T(174, 95, 'user@' + rd.choice(['corp', 'finance', 'hr']) + '.com', 'k-tx sm') + T(174, 127, '• • • • • • • •', 'k-tx sm') + R(166, 144, 70, 22, 11, 'k-hot')
        s += R(110, 150, 260, 120, 10, 'k-nd strong') + P('M110 152 L240 230 L370 152', 'k-ln')
        return s + L(380, 0, 380, 60, 'k-ln hot') + P('M380 60 L380 84 A12 12 0 0 1 358 80 l4 -8', 'k-ln hot thick') + T(394, 50, 'SPOOFED', 'k-tx hot')
    if c.v == 2:   # an inbox with one bad message
        hot = rd.randrange(1, 6); s = R(60, 26, 360, 250, 14, 'k-nd strong') + T(78, 48, 'INBOX', 'k-tx')
        for k in range(6):
            y = 64 + k * 34; s += R(72, y, 336, 28, 7, 'k-hot' if k == hot else 'k-nd') + C(90, y + 14, 8, 'k-hot' if k == hot else 'k-nd') + bars(106, y + 7, 180, rd, 2, 10)
        y = 64 + hot * 34
        return s + I('alert', 390, y + 14, .7, 'k-ic hot') + T(420, y + 18, 'SUSPICIOUS', 'k-tx hot')
    n = rd.randint(5, 7); hook = rd.randrange(1, n - 1)
    pts = [(40 + i * (400 / (n - 1)), 190 + math.sin(i * .9 + rd.random()) * 30) for i in range(n)]
    s = P(poly(pts), 'k-ln faint k-flow') + ''.join(envelope(x - 22, y - 15, 44, 30, k == hook) for k, (x, y) in enumerate(pts))
    hx, hy = pts[hook]
    s += L(hx, 0, hx, hy - 52, 'k-ln hot') + P(f'M{f(hx)} {f(hy - 52)} L{f(hx)} {f(hy - 26)} A12 12 0 0 1 {f(hx - 22)} {f(hy - 30)} l4 -8', 'k-ln hot thick')
    return s + T(hx + 14, hy - 60, 'LURE', 'k-tx hot') + T(40, 262, f'{n} MESSAGES · 1 MALICIOUS', 'k-tx')

def r_pulse(c):
    rd = c.rnd
    if c.v == 1:   # activity by hour
        s = L(30, 246, 450, 246, 'k-axis') + R(30, 190, 420, 40, 6, 'k-hl'); spike = rd.randint(2, 22)
        for k in range(24):
            hot = k == spike; h = 170 if hot else rd.uniform(20, 56)
            s += R(34 + k * 17.4, 246 - h, 11, h, 2, 'k-hot' if hot else 'k-bar2')
        x = 34 + spike * 17.4 + 5
        return s + pill(min(max(x, 80), 400), 56, f'{spike:02d}:00 · {c.label(0)[:12]}', 'k-pill hot') + T(30, 270, '00', 'k-tx sm') + T(450, 270, '23', 'k-tx sm', 'end')
    if c.v == 2:   # a cluster and the outlier
        s = ''; cx, cy = 190, 160
        for k in range(rd.randint(40, 60)):
            a = rd.uniform(0, 6.28); d = abs(rd.gauss(0, 34)); s += C(cx + math.cos(a) * d * 1.4, cy + math.sin(a) * d, 2.4, 'k-blip')
        ox, oy = rd.uniform(360, 420), rd.uniform(60, 110)
        s += C(cx, cy, 70, 'k-ring dash') + C(ox, oy, 6, 'k-hot k-pulse') + C(ox, oy, 22, 'k-ring dash') + L(ox - 16, oy + 16, cx + 50, cy - 40, 'k-ln faint')
        return s + T(ox, oy + 40, 'ANOMALY', 'k-tx hot', 'middle') + T(cx, cy + 96, 'BASELINE', 'k-tx', 'middle')
    s = ''; lanes = rd.randint(2, 3)
    for k in range(lanes + 1): s += L(30, 60 + k * (180 / lanes), 460, 60 + k * (180 / lanes), 'k-axis')
    sl = rd.randrange(lanes)
    for k in range(lanes):
        y0 = 60 + (k + .5) * (180 / lanes); sx = rd.uniform(200, 380); pts = []
        for x in range(30, 461, 10):
            y = y0 + rd.uniform(-5, 5)
            if k == sl and abs(x - sx) < 15: y = y0 - 50 + abs(x - sx) * 2
            pts.append((x, y))
        s += P(poly(pts), 'k-ln hot thick' if k == sl else 'k-ln') + I(rd.choice(['user', 'users', 'database', 'server']), 14, y0, .55)
        if k == sl: s += C(sx, y0 - 50, 5, 'k-hot k-pulse') + pill(sx, y0 - 72, f'ANOMALY {rd.randint(0, 3):02d}:{rd.randint(10, 59)}', 'k-pill hot')
    return s

def r_target(c):
    rd = c.rnd; who = 'admin' if re.search('privileg|admin|escalat', c.t) else 'user'
    if c.v == 1:   # one person picked out of a crowd
        s = ''; tx, ty = rd.randrange(1, 6), rd.randrange(1, 4)
        for i in range(7):
            for j in range(5):
                x, y = 40 + i * 64, 30 + j * 60
                if (i, j) == (tx, ty):
                    s += C(x, y, 22, 'k-hot k-pulse') + I(who, x, y, .9, 'k-ic hot') + ''.join(P(d, 'k-ln hot thick') for d in (
                        f'M{x - 30} {y - 18} L{x - 30} {y - 30} L{x - 18} {y - 30}', f'M{x + 18} {y - 30} L{x + 30} {y - 30} L{x + 30} {y - 18}',
                        f'M{x - 30} {y + 18} L{x - 30} {y + 30} L{x - 18} {y + 30}', f'M{x + 18} {y + 30} L{x + 30} {y + 30} L{x + 30} {y + 18}'))
                else:
                    s += I('user', x, y, .7, 'k-ic dim')
        return s + T(40 + tx * 64 + 36, 30 + ty * 60 - 30, 'TARGET', 'k-tx hot')
    if c.v == 2:   # climbing privileges
        steps = ['USER', 'HELPDESK', 'SERVER', 'DOMAIN ADMIN']; s = ''
        for k, name in enumerate(steps):
            x, y = 30 + k * 104, 240 - k * 56; hot = k == 3
            s += R(x, y, 100, 40, 8, 'k-hot' if hot else 'k-nd strong') + I('admin' if hot else 'user', x + 18, y + 20, .65, 'k-ic hot' if hot else 'k-ic') + T(x + 34, y + 24, name, 'k-tx sm' + (' hot' if hot else ''))
        return s + P('M60 230 C140 210 200 150 260 140 S380 80 430 70', 'k-ln hot thick k-flow') + T(30, 40, 'ESCALATION PATH', 'k-tx hot')
    cx, cy = 280 + rd.uniform(-30, 30), 150
    s = ''.join(C(cx, cy, r, 'k-ring' if k % 2 else 'k-ring dash') for k, r in enumerate((38, 70, 102, 128)))
    s += L(cx - 140, cy, cx - 46, cy, 'k-ln hot') + L(cx + 46, cy, cx + 140, cy, 'k-ln hot') + L(cx, cy - 140, cx, cy - 46, 'k-ln hot') + L(cx, cy + 46, cx, cy + 140, 'k-ln hot')
    s += C(cx, cy, 28, 'k-hot k-pulse') + I(who, cx, cy, 1.3, 'k-ic hot')
    for k in range(rd.randint(4, 6)):
        a = rd.uniform(0, 6.28); d = rd.uniform(80, 125); s += C(cx + math.cos(a) * d, cy + math.sin(a) * d, 12) + I('user', cx + math.cos(a) * d, cy + math.sin(a) * d, .5)
    return s + T(cx + 34, cy - 34, 'TARGET: ' + c.label(0), 'k-tx hot')

def r_exfil(c):
    rd = c.rnd
    if c.v == 1:   # files leaving for an unknown cloud
        s = ''.join(R(50 + k * 10, 120 - k * 10, 90, 110, 8, 'k-nd strong') for k in range(3)) + bars(80, 110, 50, rd, 4, 16)
        s += P('M160 130 C230 40 330 40 380 100', 'k-ln hot thick k-flow') + P('M340 130 C320 130 314 100 340 96 C344 70 386 66 396 90 C420 86 432 110 418 128 Z', 'k-hot')
        s += ''.join(R(200 + k * 34 - 4, 66 + abs(k - 2) * 9 - 4, 9, 9, 2, 'k-hot') for k in range(5))
        return s + T(330, 160, 'UNSANCTIONED', 'k-tx hot') + T(330, 176, f'{rd.randint(2, 48)} GB', 'k-tx hot')
    if c.v == 2:   # a removable drive
        s = R(280, 70, 110, 170, 18, 'k-hot') + R(305, 30, 60, 42, 6, 'k-nd strong') + R(318, 42, 10, 10, 2) + R(342, 42, 10, 10, 2) + I('usb', 335, 150, 2.4, 'k-ic hot')
        for k in range(rd.randint(5, 8)):
            s += I('file', 60 + k * 28, 150 + math.sin(k) * 30, .8, 'k-ic' if k < 2 else 'k-ic hot')
        return s + I('folder', 40, 90, 1.2) + T(280, 266, 'REMOVABLE MEDIA', 'k-tx hot')
    s = R(40, 50, 230, 200, 18, 'k-nd dash')
    for i in range(3):
        for j in range(3):
            s += I(rd.choice(['file', 'file-check', 'database', 'folder']), 80 + i * 70, 95 + j * 55, 1.05, 'k-ic hot' if (i, j) == (2, 1) else 'k-ic')
    s += R(262, 134, 16, 32, 3, 'k-gap')
    for k in range(rd.randint(7, 11)):
        s += R(290 + k * 17, 150 + math.sin(k * .8) * 10 * (k / 4) - 5, 10, 10, 2, 'k-hot' if k % 3 == 0 else 'k-blipr')
    return s + T(300, 120, f'EGRESS {rd.randint(2, 48)}.{rd.randint(1, 9)} GB', 'k-tx hot') + T(40, 40, 'PERIMETER', 'k-tx')

def r_globe(c):
    rd = c.rnd
    if c.v == 1:   # over the horizon
        s = P('M0 300 Q240 150 480 300', 'k-nd strong') + ''.join(P(f'M{k * 60} 300 Q240 {f(150 + k * 22)} {480 - k * 60} 300', 'k-ring') for k in range(1, 4))
        tx = rd.uniform(320, 400)
        for k in range(rd.randint(5, 7)):
            x = rd.uniform(20, 260); hot = k < 2
            s += P(f'M{f(x)} 270 Q{f((x + tx) / 2)} {f(rd.uniform(20, 80))} {f(tx)} 244', 'k-ln hot k-flow' if hot else 'k-ln faint') + C(x, 270, 3, 'k-hot' if hot else 'k-blip')
        return s + C(tx, 244, 7, 'k-hot k-pulse') + T(tx, 224, c.label(0), 'k-tx hot', 'middle')
    if c.v == 2:   # a dot map
        s = ''; blobs = [(120, 120, 80, 55), (250, 170, 60, 70), (360, 110, 90, 60), (400, 220, 40, 30)]
        for bx, by, rx, ry in blobs:
            for k in range(rx * ry // 90):
                a = rd.uniform(0, 6.28); d = math.sqrt(rd.random()); s += C(bx + math.cos(a) * d * rx, by + math.sin(a) * d * ry, 1.8, 'k-dot')
        tx, ty = blobs[2][0], blobs[2][1]
        for k in range(5):
            bx, by, _, _ = blobs[k % 4]; x, y = bx + rd.uniform(-30, 30), by + rd.uniform(-20, 20)
            s += P(f'M{f(x)} {f(y)} Q{f((x + tx) / 2)} {f(min(y, ty) - 70)} {f(tx)} {f(ty)}', 'k-ln hot k-flow' if k < 3 else 'k-ln faint') + C(x, y, 3, 'k-hot' if k < 3 else 'k-blip')
        return s + C(tx, ty, 7, 'k-hot k-pulse') + T(tx + 14, ty + 30, c.label(0), 'k-tx hot')
    cx, cy, r = 270, 150, 118
    s = C(cx, cy, r, 'k-ring strong') + ''.join(E(cx, cy, r * k / 4, r, 'k-ring') for k in range(1, 4))
    s += ''.join(E(cx, cy + k * r * .38, math.sqrt(max(1, r * r - (k * r * .38) ** 2)), 10 - abs(k) * 2, 'k-ring') for k in (-2, -1, 0, 1, 2))
    tx, ty = cx + rd.uniform(-40, 40), cy + rd.uniform(-30, 40)
    for k in range(rd.randint(5, 8)):
        a = rd.uniform(0, 6.28); d = rd.uniform(.4, .95) * r; x, y = cx + math.cos(a) * d, cy + math.sin(a) * d
        s += P(f'M{f(x)} {f(y)} Q{f((x + tx) / 2)} {f(min(y, ty) - 60)} {f(tx)} {f(ty)}', 'k-ln hot k-flow' if k < 3 else 'k-ln faint') + C(x, y, 3, 'k-hot' if k < 3 else 'k-blip')
    return s + C(tx, ty, 7, 'k-hot k-pulse') + T(tx + 12, ty + 22, c.label(0), 'k-tx hot')

def r_terminal(c):
    rd = c.rnd
    if c.v == 1:   # a log table
        s = R(30, 30, 420, 240, 12, 'k-nd strong') + pill(100, 54, 'FILTER: ' + c.label(0)[:10])
        for j, h in enumerate(('TIME', 'USER', 'EVENT', 'RESULT')): s += T(50 + j * 100, 86, h, 'k-tx sm')
        hot = rd.randint(1, 6)
        for k in range(7):
            y = 98 + k * 23; hc = ' hot' if k == hot else ''
            s += R(40, y, 400, 19, 4, 'k-hot' if k == hot else 'k-nd') + T(50, y + 13, f'{rd.randint(0, 23):02d}:{rd.randint(0, 59):02d}:{rd.randint(0, 59):02d}', 'k-tx sm' + hc)
            s += R(150, y + 7, rd.uniform(40, 80), 5, 2, 'k-bar2') + R(250, y + 7, rd.uniform(40, 80), 5, 2, 'k-bar2') + T(350, y + 13, rd.choice(['FAILED', 'DENIED', 'BLOCKED']) if k == hot else 'OK', 'k-tx sm' + hc)
        return s
    if c.v == 2:   # a keyboard being captured
        s = ''; keys = set(rd.sample(range(36), 5))
        for k in range(36):
            r_, col = divmod(k, 12); s += R(30 + col * 30 + r_ * 10, 150 + r_ * 32, 26, 26, 5, 'k-hot' if k in keys else 'k-nd')
        s += R(110, 250, 200, 22, 5) + R(270, 40, 170, 70, 10, 'k-nd strong') + T(284, 62, 'capture.log', 'k-tx sm') + T(284, 86, '•••• ' + c.label(0)[:8].lower(), 'k-tx hot')
        return s + P('M200 150 C220 100 250 90 270 80', 'k-ln hot k-flow')
    s = R(40, 30, 400, 240, 14, 'k-nd strong') + R(40, 30, 400, 26, 14, 'k-bar') + ''.join(C(58 + k * 14, 43, 4, 'k-dot') for k in range(3)) + T(240, 47, c.term_title(), 'k-tx', 'middle')
    hot = rd.randint(3, 7)
    for k in range(9):
        y = 78 + k * 21
        s += (R(52, y - 10, 376, 18, 3, 'k-hot') + T(60, y + 3, '> ' + c.label(0) + '  ' + rd.choice(['FLAGGED', 'BLOCKED', 'ALERT']), 'k-tx hot')) if k == hot else (T(60, y + 3, '>', 'k-tx') + R(74, y - 4, rd.uniform(120, 330), 6, 3, 'k-bar2'))
    return s + R(74, 255, 9, 13, 1, 'k-hot k-blink')

def r_keys(c):
    rd = c.rnd
    if c.v == 1:   # a password box under fire
        s = R(80, 40, 320, 50, 12, 'k-nd strong') + T(100, 71, '● ● ● ● ● ● ● ● ●', 'k-tx') + I('lock', 370, 65, .9)
        for k in range(8):
            y = 112 + k * 19; ok = k == 7
            s += T(100, y, f'attempt {rd.randint(1000, 9999)}', 'k-tx sm' + (' hot' if ok else '')) + T(380, y, 'MATCH' if ok else 'FAIL', 'k-tx sm' + (' hot' if ok else ''), 'end')
        return s + T(80, 282, f'{rd.randint(2, 40)},{rd.randint(100, 999)} TRIES / MIN', 'k-tx hot')
    if c.v == 2:   # hashes being cracked
        s = ''; hot = rd.randrange(6)
        for k in range(6):
            y = 40 + k * 38; w = 320 * (1 if k == hot else rd.uniform(.2, .9))
            s += R(60, y, 340, 26, 6, 'k-nd') + R(60, y, w, 26, 6, 'k-hot' if k == hot else 'k-hl') + T(72, y + 17, ''.join(rd.choice('0123456789abcdef') for _ in range(16)), 'k-tx sm' + (' hot' if k == hot else ''))
        return s + T(410, 40 + hot * 38 + 17, 'CRACKED', 'k-tx hot')
    cx, cy = 280, 145; s = C(cx, cy, 104, 'k-ring dash') + C(cx, cy, 58, 'k-nd strong') + I('lock', cx, cy, 1.9)
    n = rd.randint(9, 13); hot = rd.randrange(n)
    for k in range(n):
        a = k * 6.283 / n; x, y = cx + math.cos(a) * 104, cy + math.sin(a) * 104
        s += I('key', x, y, .8, 'k-ic hot' if k == hot else 'k-ic dim')
        if k == hot: s += arrow(x - math.cos(a) * 14, y - math.sin(a) * 14, cx + math.cos(a) * 64, cy + math.sin(a) * 64, 'k-ln hot k-flow')
    return s + T(cx, cy + 140, f'ATTEMPTS {rd.randint(1, 9)},{rd.randint(100, 999)}', 'k-tx hot', 'middle')

def r_hive(c):
    rd = c.rnd
    if c.v == 1:   # a wall with weak bricks
        s = ''; hot = set(rd.sample(range(40), 4))
        for k in range(40):
            row, col = divmod(k, 8); x = 30 + col * 52 + (row % 2) * 26 - (26 if row % 2 and col == 7 else 0); y = 40 + row * 44
            s += R(x, y, 48, 38, 3, 'k-hot' if k in hot else 'k-nd')
            if k in hot: s += P(f'M{x + 10} {y + 8} L{x + 22} {y + 20} L{x + 16} {y + 26} L{x + 32} {y + 34}', 'k-ln hot')
        return s + T(30, 290, 'ATTACK SURFACE · ' + c.label(0), 'k-tx hot')
    if c.v == 2:   # defence in depth, with a breach
        s = ''.join(C(240, 150, r, 'k-ring' if k % 2 else 'k-ring dash') for k, r in enumerate((130, 100, 70, 40)))
        s += C(240, 150, 22, 'k-hot k-pulse') + I('database', 240, 150, .8, 'k-ic hot') + P('M470 40 L360 90 L300 120 L262 140', 'k-ln hot thick k-flow') + ''.join(C(x, y, 4, 'k-hot') for x, y in ((360, 90), (300, 120)))
        return s + T(370, 36, 'BREACH PATH', 'k-tx hot') + ''.join(T(240, 150 - r + 13, lab, 'k-tx sm', 'middle') for r, lab in ((130, 'PERIMETER'), (100, 'NETWORK'), (70, 'IDENTITY')))
    s = ''; r = 26; hot = set(rd.sample(range(30), rd.randint(2, 4))); k = 0
    for row in range(5):
        for col in range(6):
            x = 90 + col * r * 1.75 + (row % 2) * r * .875; y = 45 + row * r * 1.5
            s += hexagon(x, y, r * .95, 'k-hot k-pulse' if k in hot else 'k-nd')
            if k in hot: s += I('bug' if 'zero' not in c.t else 'alert', x, y, .7, 'k-ic hot')
            k += 1
    return s + '<g class="k-scan"><rect class="k-beam" x="60" y="10" width="40" height="280"/></g>' + T(90, 290, 'UNPATCHED · ' + str(len(hot)), 'k-tx hot')

STAGES = {'kill': ['RECON', 'WEAPON', 'DELIVER', 'EXPLOIT', 'INSTALL', 'C2', 'ACT'], 'mitre': ['ACCESS', 'EXECUTE', 'PERSIST', 'ESCALATE', 'MOVE', 'EXFIL'],
          'ir': ['PREPARE', 'DETECT', 'CONTAIN', 'ERADICATE', 'RECOVER', 'REVIEW']}
def r_chain(c):
    rd = c.rnd; st = STAGES['kill' if 'kill chain' in c.t else 'mitre' if 'mitre' in c.t else 'ir']; n = len(st); hot = rd.randrange(1, n)
    if c.v == 1:   # around a circle
        s = C(240, 150, 110, 'k-ring dash')
        for k, name in enumerate(st):
            a = -1.57 + k * 6.283 / n; x, y = 240 + math.cos(a) * 110, 150 + math.sin(a) * 110
            s += C(x, y, 20, 'k-hot k-pulse' if k == hot else 'k-nd strong') + T(x, y + 4, f'{k + 1}', 'k-tx b' + (' hot' if k == hot else ''), 'middle')
            s += T(x + math.cos(a) * 40, y + math.sin(a) * 34 + 3, name, 'k-tx sm' + (' hot' if k == hot else ''), 'middle')
        return s + I('shield', 240, 150, 1.8)
    if c.v == 2:   # a ladder
        s = ''
        for k, name in enumerate(st):
            hh = 250 / n - 8; y = 26 + k * (250 / n); x = 120 + k * 30
            s += R(x, y, 200, hh, 7, 'k-hot' if k == hot else 'k-nd strong' if k < hot else 'k-nd') + T(x + 14, y + hh / 2 + 4, f'{k + 1:02d}  {name}', 'k-tx' + (' hot' if k == hot else ''))
        return s
    w = 420 / n; s = ''
    for k, name in enumerate(st):
        x = 30 + k * w; y = 130; cls = 'k-hot' if k == hot else 'k-nd strong' if k < hot else 'k-nd'
        s += P(f'M{f(x)} {y - 30} L{f(x + w - 10)} {y - 30} L{f(x + w + 4)} {y} L{f(x + w - 10)} {y + 30} L{f(x)} {y + 30} L{f(x + 14)} {y} Z', cls)
        s += T(x + w / 2 + 2, y + 52, name, 'k-tx sm' + (' hot' if k == hot else ''), 'middle') + T(x + w / 2 + 2, y + 5, f'{k + 1:02d}', 'k-tx b' + (' hot' if k == hot else ''), 'middle')
    return s + P(f'M30 210 L{f(30 + (hot + .5) * w)} 210', 'k-ln hot thick') + C(30 + (hot + .5) * w, 210, 5, 'k-hot k-pulse')

def r_eye(c):
    rd = c.rnd
    if c.v == 1:   # a spotlight finds what's hidden
        s = P('M60 20 L180 290 L470 290 L100 10 Z', 'k-hl') + C(78, 15, 16, 'k-nd strong')
        for k in range(10):
            x, y = rd.uniform(60, 460), rd.uniform(60, 280); lit = (x - 60) * 270 < (y - 20) * 410 and y * 1.0 > 20
            s += I(rd.choice(['file', 'user', 'ai', 'database', 'folder']), x, y, .8, 'k-ic hot' if lit and k < 3 else 'k-ic' if lit else 'k-ic dim')
        return s + T(250, 40, c.label(0), 'k-tx hot')
    if c.v == 2:   # a shadow figure behind the glass
        s = R(150, 30, 220, 250, 10, 'k-nd dash') + ''.join(L(150, 50 + k * 30, 370, 50 + k * 30, 'k-axis') for k in range(8))
        s += I('user', 260, 150, 5.5, 'k-ic dim') + C(260, 118, 10, 'k-hot k-pulse') + I('ai', 330, 70, .9, 'k-ic hot') + I('ai', 190, 230, .7, 'k-ic hot')
        return s + T(150, 22, 'UNSANCTIONED · ' + c.label(0), 'k-tx hot')
    cx, cy = 260, 150
    s = P(f'M{cx - 170} {cy} Q{cx} {cy - 130} {cx + 170} {cy} Q{cx} {cy + 130} {cx - 170} {cy} Z', 'k-nd strong') + C(cx, cy, 58, 'k-ring') + C(cx, cy, 40, 'k-ring dash') + C(cx, cy, 20, 'k-hot k-pulse')
    for k in range(rd.randint(5, 8)):
        a = rd.uniform(0, 6.28); d = rd.uniform(26, 54); s += C(cx + math.cos(a) * d, cy + math.sin(a) * d, 2.2, 'k-blip')
    return s + f'<g class="k-scan v"><rect class="k-beam" x="{cx - 175}" y="{cy - 4}" width="350" height="8"/></g>' + T(cx - 160, cy + 92, c.label(0), 'k-tx hot') + T(cx + 160, cy + 92, f'{rd.randint(40, 99)}% SEEN', 'k-tx', 'end')

# ================================================================== BLUEPRINT family
def b_hub(c):
    rd = c.rnd; left, right = c.icons
    if c.v == 1:   # radial
        n = rd.randint(6, 8); s = C(240, 150, 112, 'k-ring dash') + hexagon(240, 150, 40, 'k-nd strong') + I('shield', 240, 150, 1.3); icons = left + right
        for k in range(n):
            a = k * 6.283 / n + .2; x, y = 240 + math.cos(a) * 112, 150 + math.sin(a) * 112
            s += L(240 + math.cos(a) * 42, 150 + math.sin(a) * 42, x - math.cos(a) * 20, y - math.sin(a) * 20, 'k-ln k-flow') + C(x, y, 19, 'k-hot' if k == 0 else 'k-nd') + I(icons[k % len(icons)], x, y, .72)
        return s + dim(128, 284, 352, 284, f'R {rd.randint(80, 140)}') + T(380, 30, c.ann[0], 'k-tx') + fig(c)
    if c.v == 2:   # sources into Lepide, outcomes out
        ns = rd.randint(3, 5); s = ''
        for k in range(ns):
            x = 60 + k * (360 / (ns - 1)); s += R(x - 22, 20, 44, 40, 8) + I((left + right)[k % 5], x, 40, .75) + P(f'M{f(x)} 60 C{f(x)} 100 240 90 240 118', 'k-ln k-flow')
        s += R(190, 118, 100, 56, 14, 'k-nd strong') + I('shield', 216, 146, 1) + T(236, 150, 'LEPIDE', 'k-tx')
        for k, (ic, lab) in enumerate((('report', 'REPORT'), ('bell', 'ALERT'), ('refresh', 'FIX'))):
            x = 120 + k * 120; s += P(f'M240 174 C240 200 {f(x)} 200 {f(x)} 222', 'k-ln') + R(x - 34, 222, 68, 40, 9, 'k-hot' if k == 1 else 'k-nd') + I(ic, x - 14, 242, .7) + T(x + 2, 246, lab, 'k-tx sm')
        return s + T(20, 86, c.ann[0], 'k-tx') + fig(c)
    nl, nr = rd.randint(2, 4), rd.randint(2, 3)
    ys = [150 + (k - (nl - 1) / 2) * (200 / max(nl, 2)) for k in range(nl)]; ry = [150 + (k - (nr - 1) / 2) * (170 / max(nr, 2)) for k in range(nr)]
    s = ''.join(L(80, y, 220, 150, 'k-ln k-flow') for y in ys) + ''.join(L(260, 150, 390, y, 'k-ln k-flow') for y in ry)
    s += ''.join(C(70, y, 20) + I(left[k % len(left)], 70, y, .8) for k, y in enumerate(ys)) + R(205, 115, 70, 70, 16, 'k-nd strong') + I('shield', 240, 150, 1.4)
    s += ''.join(R(372, y - 24, 48, 48, 10) + I(right[k % len(right)], 396, y, .8) for k, y in enumerate(ry))
    return s + T(46, 26, c.ann[0]) + T(204, 206, 'LEPIDE') + T(372, ry[0] - 34, c.ann[1]) + dim(205, 230, 275, 230, '70') + fig(c)

def b_forest(c):
    rd = c.rnd
    if c.v == 1:   # nested: forest, domains, OUs
        s = C(240, 150, 136, 'k-nd dash') + T(240, 26, 'FOREST', 'k-tx', 'middle'); nd = rd.randint(2, 3)
        for d in range(nd):
            a = d * 6.283 / nd - 1.2; x, y = 240 + math.cos(a) * 66, 150 + math.sin(a) * 60
            s += C(x, y, 56, 'k-nd strong') + T(x, y - 34, 'DOMAIN', 'k-tx sm', 'middle')
            for o in range(rd.randint(2, 4)):
                b = o * 6.283 / 4 + rd.random(); s += R(x + math.cos(b) * 26 - 9, y + math.sin(b) * 22 - 7, 18, 14, 3, 'k-hot' if d == 0 and o == 0 else 'k-nd')
        return s + T(392, 284, c.ann[0], 'k-tx') + fig(c)
    if c.v == 2:   # a directory tree
        s = R(30, 20, 160, 32, 8, 'k-nd strong') + T(42, 41, 'DC=corp,DC=local', 'k-tx sm'); y = 72; hot = rd.randint(1, 4); k = 0
        for d in range(rd.randint(2, 3)):
            s += P(f'M50 {y - 20} L50 {y} L70 {y}', 'k-ln') + R(70, y - 13, 150, 26, 6) + I('server', 86, y, .55) + T(100, y + 4, f'DOMAIN {chr(65 + d)}', 'k-tx sm'); y0 = y; y += 34
            for o in range(rd.randint(1, 2)):
                k += 1
                s += P(f'M90 {y0 + 13} L90 {y} L110 {y}', 'k-ln') + R(110, y - 12, 150, 24, 6, 'k-hot' if k == hot else 'k-nd') + T(122, y + 4, 'OU=' + rd.choice(['Finance', 'HR', 'IT', 'Sales', 'London', 'Austin']), 'k-tx sm'); y += 30
        return s + L(280, 72, 440, 72, 'k-dim') + T(290, 64, c.ann[0], 'k-tx') + fig(c)
    nd = rd.randint(2, 3); s = R(20, 22, 440, 256, 16, 'k-nd dash') + T(34, 42, 'FOREST'); w = 400 / nd
    for d in range(nd):
        cx = 40 + d * w + w / 2 - 10
        s += PL([(cx, 62), (cx + 46, 132), (cx - 46, 132)], 'k-nd strong') + T(cx, 120, 'DOMAIN', 'k-tx sm', 'middle')
        nous = rd.randint(1, 3)
        for o in range(nous):
            ox = cx + (o - (nous - 1) / 2) * 50
            s += L(cx, 132, ox, 174, 'k-ln') + R(ox - 20, 174, 40, 34, 7) + I(rd.choice(['users', 'laptop', 'folder', 'user']), ox, 191, .65) + T(ox, 222, 'OU', 'k-tx sm', 'middle')
        if d < nd - 1: s += P(f'M{f(cx + 50)} 100 C{f(cx + w / 2)} 80 {f(cx + w / 2)} 80 {f(cx + w - 50)} 100', 'k-ln k-flow') + T(cx + w / 2, 76, 'TRUST', 'k-tx sm', 'middle')
    return s + dim(40, 262, 440, 262, c.ann[0]) + T(440, 42, c.fig, 'k-tx', 'end')

def b_org(c):
    rd = c.rnd
    if c.v == 1:   # left to right
        s = R(30, 125, 64, 50, 12, 'k-nd strong') + I('admin', 62, 150, 1.1); n = rd.randint(3, 4); hot = rd.randrange(n)
        for k in range(n):
            y = 40 + k * (220 / (n - 1)); s += P(f'M94 150 C130 150 130 {f(y)} 170 {f(y)}', 'k-ln') + R(170, y - 20, 110, 40, 9, 'k-hot' if k == hot else 'k-nd') + I('users', 192, y, .7) + R(212, y - 3, 56, 6, 3, 'k-bar2')
            for j in range(rd.randint(1, 3)):
                yy = y + (j - 1) * 18; s += L(280, y, 330, yy, 'k-ln faint') + C(342, yy, 9) + I('user', 342, yy, .4)
        return s + T(296, 40 + hot * (220 / (n - 1)) - 24, c.ann[0], 'k-tx hot') + fig(c)
    if c.v == 2:   # nested groups
        s = R(40, 30, 400, 240, 16, 'k-nd strong') + T(56, 52, c.ann[0], 'k-tx') + R(70, 70, 230, 180, 12, 'k-nd') + T(84, 90, 'GROUP A', 'k-tx sm') + R(100, 110, 140, 110, 10, 'k-hot') + T(112, 130, 'GROUP B', 'k-tx sm')
        for k in range(rd.randint(3, 5)): s += I('user', 128 + (k % 3) * 36, 160 + (k // 3) * 34, .8, 'k-ic hot')
        for k in range(rd.randint(3, 5)): s += I('user', 330 + (k % 2) * 44, 90 + (k // 2) * 50, .9)
        return s + T(318, 250, 'INHERITED', 'k-tx sm') + fig(c)
    n1 = rd.randint(2, 4); s = R(205, 26, 70, 56, 12, 'k-nd strong') + I('admin', 240, 54, 1.2)
    xs = [240 + (k - (n1 - 1) / 2) * (380 / n1) for k in range(n1)]; hot = rd.randrange(n1)
    s += L(240, 82, 240, 112) + L(xs[0], 112, xs[-1], 112)
    for k, x in enumerate(xs):
        s += L(x, 112, x, 136) + R(x - 28, 136, 56, 44, 10, 'k-hot' if k == hot else 'k-nd') + I('users' if k % 2 else 'user', x, 158, .8)
        for j in range(rd.randint(1, 2)):
            jx = x + (j - .5) * 30; s += L(x, 180, jx, 214, 'k-ln faint') + C(jx, 226, 12) + I('user', jx, 226, .5)
    return s + T(xs[hot] + 32, 132, c.ann[0], 'k-tx hot') + T(286, 46, 'ROOT', 'k-tx') + fig(c)

def b_rack(c):
    rd = c.rnd
    if c.v == 1:   # three servers replicating
        s = ''; hot = rd.randrange(3)
        for k in range(3):
            x = 50 + k * 140; s += R(x, 70, 90, 170, 10, 'k-hot' if k == hot else 'k-nd strong') + ''.join(R(x + 12, 90 + j * 30, 66, 18, 4) for j in range(4)) + T(x + 45, 262, f'DC0{k + 1}', 'k-tx', 'middle')
            if k < 2: s += P(f'M{x + 92} 120 C{x + 115} 100 {x + 115} 100 {x + 138} 120', 'k-ln k-flow') + P(f'M{x + 138} 180 C{x + 115} 200 {x + 115} 200 {x + 92} 180', 'k-ln k-flow')
        return s + T(240, 40, 'REPLICATION · ' + c.ann[0], 'k-tx', 'middle') + fig(c)
    if c.v == 2:   # backup and restore
        s = R(30, 100, 90, 110, 10, 'k-nd strong') + I('server', 75, 155, 1.3) + arrow(130, 155, 190, 155)
        s += cyl(250, 110, 50, 90) + T(250, 236, 'BACKUP', 'k-tx', 'middle') + arrow(310, 155, 370, 155) + R(380, 110, 80, 90, 12, 'k-hot') + I('restore', 420, 155, 1.3, 'k-ic hot')
        return s + dim(75, 60, 250, 60, f'RPO {rd.randint(1, 24)}H') + dim(250, 270, 420, 270, f'RTO {rd.randint(1, 8)}H') + fig(c)
    x0 = 170; s = R(x0, 20, 150, 262, 10, 'k-nd strong') + dim(x0 - 22, 20, x0 - 22, 282, '42U'); n = rd.randint(7, 9); hot = rd.randrange(n); h = 240 / n
    for k in range(n):
        y = 30 + k * h; s += R(x0 + 10, y, 130, h - 6, 4, 'k-hot' if k == hot else 'k-nd') + ''.join(C(x0 + 24 + j * 9, y + (h - 6) / 2, 2.2, 'k-led') for j in range(3)) + R(x0 + 60, y + (h - 6) / 2 - 2, 70, 4, 2, 'k-bar2')
    y = 30 + hot * h + (h - 6) / 2
    return s + L(x0 + 140, y, 360, y) + pill(410, y, c.ann[0][:10]) + fig(c)

def b_folders(c):
    rd = c.rnd
    if c.v == 1:   # a share map
        s = R(20, 110, 80, 80, 12, 'k-nd strong') + I('server', 60, 150, 1.2) + T(60, 210, 'FILE SERVER', 'k-tx sm', 'middle'); hot = rd.randrange(3)
        for k in range(3):
            y = 60 + k * 90; s += P(f'M100 150 C140 150 140 {y} 180 {y}', 'k-ln') + I('folder', 200, y, 1.1, 'k-ic hot' if k == hot else 'k-ic') + T(222, y + 4, '\\\\' + rd.choice(['Finance', 'HR', 'Legal', 'Public', 'Projects']) + '$', 'k-tx sm')
            for j in range(2):
                yy = y + (j - .5) * 30; perm = 'FULL' if k == hot and j == 0 else rd.choice(['READ', 'MODIFY'])
                s += L(310, y, 380, yy, 'k-ln hot' if perm == 'FULL' else 'k-ln faint') + T(334, (y + yy) / 2 - 4, perm, 'k-tx sm' + (' hot' if perm == 'FULL' else '')) + C(394, yy, 11) + I('users' if j else 'user', 394, yy, .45)
        return s + T(340, 20, 'EVERYONE', 'k-tx hot') + fig(c)
    if c.v == 2:   # an exploded folder of permission layers
        s = ''
        for k, lab in enumerate(['FULL CONTROL', 'MODIFY', 'READ']):
            x, y = 110 + k * 50, 40 + k * 60
            s += P(f'M{x} {y + 14} L{x} {y + 140} L{x + 220} {y + 140} L{x + 220} {y + 28} L{x + 110} {y + 28} L{x + 96} {y + 14} Z', 'k-hot' if k == 0 else 'k-nd strong') + T(x + 14, y + 52, lab, 'k-tx' + (' hot' if k == 0 else ''))
        return s + dim(60, 54, 60, 240, 'ACL') + T(390, 290, c.ann[0][:10], 'k-tx') + fig(c)
    rows = []; depth = 0
    for k in range(rd.randint(6, 8)):
        depth = max(0, min(3, depth + rd.choice([1, 0, 1, -1]))) if k else 0; rows.append(depth)
    hot = rd.randrange(1, len(rows)); s = ''
    for k, d in enumerate(rows):
        x = 40 + d * 34; y = 36 + k * 33
        if d: s += P(f'M{f(x - 22)} {f(y - 24)} L{f(x - 22)} {f(y)} L{f(x - 8)} {f(y)}', 'k-ln')
        s += I('folder', x + 6, y, .85, 'k-ic hot' if k == hot else 'k-ic') + R(x + 26, y - 4, rd.uniform(70, 130), 7, 3, 'k-bar2')
        s += R(330, y - 10, 20, 20, 5, 'k-hot' if k == hot else 'k-nd') + T(340, y + 4, 'F' if k == hot else rd.choice('RRWM'), 'k-tx' + (' hot' if k == hot else ''), 'middle')
    yh = 36 + hot * 33
    return s + L(352, yh, 380, yh, 'k-ln hot') + T(384, yh + 4, 'FULL CONTROL', 'k-tx hot') + T(320, 18, 'ACL', 'k-tx') + fig(c)

def b_matrix(c):
    rd = c.rnd
    if c.v == 1:   # a heat map
        s = ''; nr, nc = 6, 9; hr, hc = rd.randrange(nr), rd.randrange(nc)
        for i in range(nr):
            for j in range(nc):
                hot = i == hr and j == hc; s += R(80 + j * 38, 40 + i * 36, 32, 30, 4, 'k-hot' if hot else 'k-hl' if (i == hr or j == hc) else 'k-nd')
        s += ''.join(I('user', 50, 55 + i * 36, .55) for i in range(nr))
        return s + T(80 + hc * 38 + 16, 270, c.ann[0], 'k-tx hot', 'middle') + fig(c)
    if c.v == 2:   # people and the resources they reach
        nl, nr_ = rd.randint(4, 6), rd.randint(3, 5); s = ''
        ly = [40 + k * (220 / (nl - 1)) for k in range(nl)]; ry = [50 + k * (200 / (nr_ - 1)) for k in range(nr_)]; hot = rd.randrange(nl)
        for a, y1 in enumerate(ly):
            for b, y2 in enumerate(ry):
                if rd.random() < .55 or a == hot: s += L(90, y1, 370, y2, 'k-ln hot' if a == hot else 'k-ln faint')
        s += ''.join(C(70, y, 16, 'k-hot' if k == hot else 'k-nd') + I('user', 70, y, .6) for k, y in enumerate(ly))
        s += ''.join(R(372, y - 18, 40, 36, 8) + I(rd.choice(['folder', 'database', 'mail', 'cloud']), 392, y, .65) for y in ry)
        return s + T(100, ly[hot] - 14, c.ann[0], 'k-tx hot') + fig(c)
    nr, nc = rd.randint(4, 5), rd.randint(4, 6); x0, y0, cw, ch = 110, 60, 52, 40; s = ''
    for j in range(nc): s += R(x0 + j * cw + 8, y0 - 46, 36, 36, 8) + I(rd.choice(['folder', 'database', 'mail', 'cloud', 'file', 'server']), x0 + j * cw + 26, y0 - 28, .7)
    hc = rd.randrange(nc); s += R(x0 + hc * cw + 2, y0 - 4, cw - 4, nr * ch + 8, 8, 'k-hl')
    for i in range(nr):
        y = y0 + i * ch + ch / 2; s += C(70, y, 14) + I('user', 70, y, .55) + L(x0, y0 + i * ch, x0 + nc * cw, y0 + i * ch, 'k-axis')
        for j in range(nc):
            x = x0 + j * cw + cw / 2; v = rd.random()
            if v < .45: s += P(f'M{f(x - 7)} {f(y)} l5 5 l10 -11', 'k-ln thick' + (' hot' if j == hc else ''))
            elif v < .6: s += P(f'M{f(x - 6)} {f(y - 6)} l12 12 M{f(x + 6)} {f(y - 6)} l-12 12', 'k-ln faint')
    return s + T(x0 + hc * cw + cw / 2, y0 + nr * ch + 24, c.ann[0], 'k-tx hot', 'middle') + fig(c)

def b_doc(c):
    rd = c.rnd; stamp = (c.tags or [c.ann[0]])[0][:8]
    if c.v == 1:   # a fanned stack of documents
        s = ''
        for k in range(3):
            x, y = 100 + k * 50, 50 + k * 20
            s += f'<g transform="rotate({-8 + k * 8} {x + 80} {y + 100})">' + R(x, y, 160, 200, 8, 'k-nd strong' if k == 2 else 'k-nd') + R(x + 120, y - 14, 34, 18, 4, 'k-hot' if k == 2 else 'k-nd') + bars(x + 18, y + 30, 120, rd, 5, 22) + '</g>'
        return s + pill(410, 46, stamp, 'k-pill hot') + T(360, 284, c.ann[1][:12], 'k-tx') + fig(c)
    if c.v == 2:   # a clipboard and a score
        s = R(80, 40, 180, 240, 14, 'k-nd strong') + R(130, 26, 80, 30, 8, 'k-nd strong'); n = rd.randint(5, 7); done = n - rd.randint(1, 2)
        for k in range(n):
            y = 80 + k * 28; s += R(100, y - 9, 16, 16, 4) + (P(f'M103 {y} l4 4 l8 -9', 'k-ln thick') if k < done else '') + R(126, y - 3, rd.uniform(60, 110), 6, 3, 'k-bar2')
        pct = int(done / n * 100); a = 6.283 * pct / 100
        s += C(370, 150, 60, 'k-ring') + P(f'M370 90 A60 60 0 {1 if pct > 50 else 0} 1 {f(370 + 60 * math.sin(a))} {f(150 - 60 * math.cos(a))}', 'k-ln hot thick')
        return s + T(370, 158, f'{pct}%', 'k-tx big', 'middle') + T(370, 236, stamp, 'k-tx hot', 'middle') + fig(c)
    x0, y0 = 120, 22; s = P(f'M{x0} {y0} L{x0 + 170} {y0} L{x0 + 210} {y0 + 40} L{x0 + 210} {y0 + 256} L{x0} {y0 + 256} Z', 'k-nd strong') + P(f'M{x0 + 170} {y0} L{x0 + 170} {y0 + 40} L{x0 + 210} {y0 + 40}', 'k-ln') + R(x0 + 22, y0 + 22, 110, 9, 4, 'k-bar')
    n = rd.randint(5, 7)
    for k in range(n):
        y = y0 + 62 + k * 28; s += R(x0 + 22, y - 9, 16, 16, 4) + (P(f'M{x0 + 25} {f(y)} l4 4 l8 -9', 'k-ln thick') if k < n - rd.randint(1, 2) else '') + R(x0 + 48, y - 3, rd.uniform(80, 130), 6, 3, 'k-bar2')
    sx, sy = x0 + 190, y0 + 220
    return s + C(sx, sy, 36, 'k-hot') + C(sx, sy, 30, 'k-ring dash') + T(sx, sy + 4, stamp, 'k-tx hot b', 'middle') + dim(x0 - 22, y0, x0 - 22, y0 + 256, 'A4') + T(x0 + 230, y0 + 12, c.fig)

def b_flow(c):
    rd = c.rnd; n = rd.randint(3, 4)
    if c.v == 1:   # top to bottom with a branch
        s = pill(150, 26, 'START'); y = 26
        for k in range(1, n + 1):
            ny = 26 + k * (230 / n); s += arrow(150, y + 12, 150, ny - 22)
            if k == n - 1:
                s += PL([(150, ny - 22), (186, ny), (150, ny + 22), (114, ny)], 'k-nd strong') + T(150, ny + 4, '?', 'k-tx b', 'middle') + arrow(186, ny, 296, ny) + R(300, ny - 20, 130, 40, 10, 'k-hot') + T(312, ny + 4, c.ann[0][:14], 'k-tx sm hot')
            else:
                s += R(100, ny - 18, 100, 36, 9, 'k-nd strong' if k == n else 'k-nd') + T(150, ny + 4, 'DONE' if k == n else f'STEP {k}', 'k-tx sm', 'middle')
            y = ny + 8
        return s + fig(c)
    if c.v == 2:   # a cycle
        m = rd.randint(4, 5); labs = ['PLAN', 'DO', 'CHECK', 'ACT', 'REVIEW'][:m]; s = C(240, 150, 100, 'k-ring dash'); hot = rd.randrange(m)
        for k, lab in enumerate(labs):
            a = -1.57 + k * 6.283 / m; x, y = 240 + math.cos(a) * 100, 150 + math.sin(a) * 100
            b = a + 6.283 / m / 2; s += P(f'M{f(240 + math.cos(b - .2) * 100)} {f(150 + math.sin(b - .2) * 100)} A100 100 0 0 1 {f(240 + math.cos(b + .1) * 100)} {f(150 + math.sin(b + .1) * 100)}', 'k-ln thick')
            s += R(x - 34, y - 16, 68, 32, 16, 'k-hot' if k == hot else 'k-nd strong') + T(x, y + 4, lab, 'k-tx sm', 'middle')
        return s + I(c.icons[1][0], 240, 150, 1.6) + T(380, 290, c.ann[0][:12], 'k-tx') + fig(c)
    s = pill(60, 40, 'START'); xs = [60 + k * (360 / n) for k in range(n + 1)]; y = 40
    for k in range(1, n + 1):
        x = xs[k]; s += arrow(xs[k - 1] + 30, y, x - 34, y)
        if k == n - 1 and n > 2:
            s += PL([(x, y - 26), (x + 30, y), (x, y + 26), (x - 30, y)], 'k-nd strong') + T(x, y + 4, '?', 'k-tx b', 'middle') + arrow(x, y + 26, x, 150) + R(x - 44, 150, 88, 44, 10) + T(x, 176, 'REVIEW', 'k-tx sm', 'middle')
        else:
            s += R(x - 34, y - 22, 68, 44, 10, 'k-hot' if k == n else 'k-nd') + T(x, y + 4, f'STEP {k}', 'k-tx sm', 'middle')
    return s + arrow(xs[-1], 62, xs[-1], 206) + R(xs[-1] - 60, 210, 120, 48, 12, 'k-nd strong') + I(c.icons[1][0], xs[-1] - 34, 234, .8) + T(xs[-1] - 16, 238, 'DONE', 'k-tx') + dim(xs[0] - 30, 286, xs[-1] + 34, 286, f'{n} STEPS')

def b_lock(c):
    rd = c.rnd
    if c.v == 1:   # a vault door
        s = C(240, 150, 120, 'k-nd strong') + C(240, 150, 96, 'k-ring') + ''.join(R(240 + math.cos(k * .785) * 108 - 6, 150 + math.sin(k * .785) * 108 - 6, 12, 12, 2) for k in range(8))
        s += C(240, 150, 34, 'k-hot') + ''.join(L(240, 150, 240 + math.cos(k * 2.094 + .4) * 70, 150 + math.sin(k * 2.094 + .4) * 70, 'k-ln thick') for k in range(3))
        return s + dim(120, 286, 360, 286, f'{rd.choice([128, 192, 256])}-BIT') + T(380, 40, c.ann[0][:12], 'k-tx') + fig(c)
    if c.v == 2:   # three factors
        s = P('M240 50 L320 82 L320 150 C320 206 280 240 240 256 C200 240 160 206 160 150 L160 82 Z', 'k-nd strong') + I('lock', 240, 150, 2)
        for k, (ic, lab, x, y) in enumerate((('key', 'KNOW', 70, 80), ('laptop', 'HAVE', 410, 80), ('fingerprint', 'ARE', 410, 230))):
            s += L(x, y, 240, 150, 'k-ln faint k-flow') + R(x - 42, y - 22, 84, 44, 10, 'k-hot' if k == 2 else 'k-nd') + I(ic, x - 20, y, .8) + T(x + 2, y + 4, lab, 'k-tx sm')
        return s + T(240, 30, c.ann[0], 'k-tx', 'middle') + fig(c)
    cx = 230; s = P(f'M{cx - 34} 118 L{cx - 34} 78 A34 34 0 0 1 {cx + 34} 78 L{cx + 34} 104', 'k-ln thick') + T(cx + 50, 70, 'SHACKLE', 'k-tx sm')
    s += L(cx, 128, cx, 146, 'k-dash') + R(cx - 60, 150, 120, 96, 14, 'k-nd strong') + C(cx, 190, 12) + R(cx - 4, 196, 8, 26, 3)
    kx = cx + 130 + rd.uniform(-10, 20)
    s += C(kx, 200, 18) + R(kx + 18, 196, 70, 8, 3) + R(kx + 60, 204, 8, 12, 2) + R(kx + 76, 204, 8, 9, 2) + L(cx + 60, 200, kx - 20, 200, 'k-dash')
    return s + dim(cx - 60, 262, cx + 60, 262, f'{rd.choice([128, 192, 256])}-BIT') + pill(kx + 40, 236, c.ann[0][:10]) + fig(c)

def b_db(c):
    rd = c.rnd; labs = c.tags or ['PII', 'PHI', 'PCI']
    if c.v == 1:   # a row of databases on one bus
        n = rd.randint(3, 4); s = L(40, 230, 440, 230, 'k-ln thick'); hot = rd.randrange(n)
        for k in range(n):
            x = 80 + k * (320 / (n - 1)); s += cyl(x, 80, 38, 90, 'k-hot' if k == hot else 'k-nd strong') + L(x, 180, x, 230) + T(x, 205, labs[k % len(labs)], 'k-tx sm' + (' hot' if k == hot else ''), 'middle')
        return s + T(40, 262, c.ann[1][:14], 'k-tx') + fig(c)
    if c.v == 2:   # a classification funnel
        s = PL([(80, 40), (400, 40), (280, 160), (200, 160)], 'k-nd strong') + ''.join(I('file', rd.uniform(110, 370), rd.uniform(52, 90), .7) for _ in range(8))
        bins = (labs + ['PUBLIC', 'INTERNAL', 'CONFIDENTIAL'])[:3]
        for k, lab in enumerate(bins):
            x = 100 + k * 140; s += P(f'M240 160 C240 190 {x} 190 {x} 214', 'k-ln k-flow') + R(x - 56, 214, 112, 50, 10, 'k-hot' if k == 2 else 'k-nd') + T(x, 244, lab[:12], 'k-tx sm' + (' hot' if k == 2 else ''), 'middle')
        return s + T(410, 30, 'CLASSIFY', 'k-tx') + fig(c)
    cx = 220; s = ''; hot = rd.randrange(3)
    for k in range(3):
        y = 60 + k * 80; s += cyl(cx, y, 90, 36) + (L(cx, y + 50, cx, y + 70, 'k-dash') if k < 2 else '')
        s += L(cx + 92, y + 18, cx + 140, y + 18) + pill(cx + 154 + len(labs[k % len(labs)]) * 3.1, y + 18, labs[k % len(labs)], 'k-pill' + (' hot' if k == hot else ''))
    return s + dim(cx - 112, 60, cx - 112, 270, f'{rd.randint(2, 98)}.{rd.randint(1, 9)}M ROWS') + fig(c)

def b_cloud(c):
    rd = c.rnd; apps = ['mail', 'folder', 'users', 'file', 'calendar', 'share']; rd.shuffle(apps)
    if c.v == 1:   # a tenant boundary with sites and libraries
        s = R(30, 30, 420, 240, 16, 'k-nd dash') + T(46, 52, 'TENANT · ' + c.ann[0][:14], 'k-tx'); hot = rd.randrange(3)
        for k in range(3):
            x = 60 + k * 130; s += R(x, 74, 110, 40, 9, 'k-nd strong') + I('share', x + 20, 94, .7) + T(x + 36, 98, f'SITE {k + 1}', 'k-tx sm')
            for j in range(rd.randint(2, 3)):
                y = 140 + j * 38; s += L(x + 20, 114, x + 20, y + 14) + L(x + 20, y + 14, x + 34, y + 14) + R(x + 34, y + 2, 70, 24, 6, 'k-hot' if k == hot and j == 0 else 'k-nd') + I(apps[j], x + 48, y + 14, .5)
        return s + fig(c)
    if c.v == 2:   # devices syncing around the cloud
        s = P('M180 170 C150 170 146 126 182 124 C186 92 236 86 254 112 C274 88 322 96 322 132 C352 134 354 170 326 170 Z', 'k-nd strong') + I(apps[0], 252, 146, 1)
        for k in range(5):
            a = -1.3 + k * 1.3; x, y = 252 + math.cos(a) * 170, 150 + math.sin(a) * 110
            s += P(f'M{f(252 + math.cos(a) * 70)} {f(150 + math.sin(a) * 40)} L{f(x - math.cos(a) * 26)} {f(y - math.sin(a) * 22)}', 'k-ln k-flow') + R(x - 22, y - 18, 44, 36, 8, 'k-hot' if k == 2 else 'k-nd') + I(rd.choice(['laptop', 'user', 'users']), x, y, .7)
        return s + T(30, 30, c.ann[0][:14], 'k-tx') + fig(c)
    s = P('M120 150 C80 150 70 90 120 86 C126 40 196 30 222 66 C250 30 326 40 330 94 C380 96 384 150 340 150 Z', 'k-nd strong')
    s += ''.join(R(142 + k * 46, 92, 36, 36, 9) + I(apps[k], 160 + k * 46, 110, .7) for k in range(4))
    devs = rd.randint(3, 4); hot = rd.randrange(devs)
    for k in range(devs):
        x = 120 + k * (220 / (devs - 1)); s += L(x, 196, 230, 152, 'k-ln k-flow') + R(x - 24, 196, 48, 34, 7, 'k-hot' if k == hot else 'k-nd') + I(rd.choice(['laptop', 'user', 'users']), x, 213, .7)
    return s + T(230, 22, c.ann[0], 'k-tx', 'middle') + dim(70, 262, 384, 262, 'TENANT') + fig(c)

def b_ticket(c):
    rd = c.rnd; num = next((n for n in c.nums if len(n) == 4), None)
    if c.v == 1:   # a sequence diagram
        xs = (70, 240, 410); s = ''
        for x, lab, ic in zip(xs, ('CLIENT', 'KDC', 'SERVICE'), ('laptop', 'server', 'database')):
            s += R(x - 40, 16, 80, 34, 8, 'k-nd strong') + I(ic, x - 22, 33, .6) + T(x - 6, 37, lab, 'k-tx sm') + L(x, 50, x, 290, 'k-dash')
        msgs = [(0, 1, 'AS-REQ'), (1, 0, 'AS-REP · TGT'), (0, 1, 'TGS-REQ'), (1, 0, 'TGS-REP'), (0, 2, 'AP-REQ')]; hot = rd.randrange(len(msgs))
        for k, (a, b, lab) in enumerate(msgs):
            y = 78 + k * 42; s += arrow(xs[a], y, xs[b] + (-6 if b > a else 6), y, 'k-ln hot thick' if k == hot else 'k-ln') + T((xs[a] + xs[b]) / 2, y - 6, lab, 'k-tx sm' + (' hot' if k == hot else ''), 'middle')
        return s + (pill(410, 274, 'EVENT ' + num, 'k-pill hot') if num else '') + fig(c)
    if c.v == 2:   # the event record
        s = R(60, 30, 360, 240, 14, 'k-nd strong') + T(84, 56, 'EVENT ID', 'k-tx') + T(84, 104, num or 'KERBEROS', 'k-tx huge')
        for k, lab in enumerate(('ACCOUNT', 'CLIENT ADDRESS', 'SERVICE', 'RESULT')):
            y = 146 + k * 30; s += T(84, y, lab, 'k-tx sm') + R(220, y - 10, rd.uniform(90, 170), 12, 3, 'k-hot' if k == 3 else 'k-bar2')
        return s + I('key', 380, 66, 1.2) + fig(c)
    s = R(30, 120, 76, 60, 12, 'k-nd strong') + I('laptop', 68, 146, 1) + T(68, 196, 'CLIENT', 'k-tx sm', 'middle')
    s += R(200, 40, 80, 64, 12, 'k-nd strong') + I('server', 240, 72, 1) + T(240, 30, 'KDC', 'k-tx', 'middle') + R(370, 120, 80, 60, 12, 'k-nd strong') + I('database', 410, 150, 1) + T(410, 196, 'SERVICE', 'k-tx sm', 'middle')
    s += arrow(106, 130, 200, 80) + arrow(280, 80, 370, 130) + arrow(106, 165, 370, 165, 'k-ln faint k-flow')
    for x, y, lab in ((150, 108, 'TGT'), (330, 108, 'TGS')): s += R(x - 20, y - 12, 40, 24, 4, 'k-hot' if lab == 'TGT' else 'k-nd') + T(x, y + 4, lab, 'k-tx sm', 'middle')
    return s + (T(240, 262, num, 'k-tx huge', 'middle') + T(240, 286, 'EVENT ID', 'k-tx sm', 'middle') if num else T(240, 262, 'KERBEROS', 'k-tx big', 'middle'))

def b_compare(c):
    rd = c.rnd; a, b = c.pair
    if c.v == 1:   # two columns
        s = R(40, 30, 190, 240, 14, 'k-nd strong') + R(250, 30, 190, 240, 14, 'k-hot') + T(135, 58, a[:14], 'k-tx b', 'middle') + T(345, 58, b[:14], 'k-tx b hot', 'middle')
        for k in range(5):
            y = 96 + k * 34; s += R(60, y - 4, rd.uniform(70, 120), 6, 3, 'k-bar2') + R(270, y - 4, rd.uniform(70, 120), 6, 3, 'k-bar2')
            s += P(f'M200 {y} l4 4 l8 -9', 'k-ln thick') if rd.random() < .5 else P(f'M200 {y - 4} l8 8 M208 {y - 4} l-8 8', 'k-ln faint')
            s += P(f'M410 {y} l4 4 l8 -9', 'k-ln hot thick')
        return s + fig(c)
    if c.v == 2:   # the two, side by side on a link
        s = R(40, 90, 150, 120, 16, 'k-nd strong') + R(290, 90, 150, 120, 16, 'k-hot') + T(115, 156, a[:14], 'k-tx b', 'middle') + T(365, 156, b[:14], 'k-tx b hot', 'middle')
        s += arrow(196, 136, 284, 136) + arrow(284, 166, 196, 166) + C(240, 151, 16, 'k-nd strong') + T(240, 155, 'VS', 'k-tx sm', 'middle')
        return s + dim(40, 250, 440, 250, 'SCOPE') + fig(c)
    s = C(190, 150, 96, 'k-nd strong') + C(290, 150, 96, 'k-nd strong') + P('M240 66 A96 96 0 0 1 240 234 A96 96 0 0 1 240 66 Z', 'k-hl')
    return s + T(150, 154, a[:14], 'k-tx b', 'middle') + T(330, 154, b[:14], 'k-tx b', 'middle') + T(240, 156, '∩', 'k-tx big', 'middle') + dim(94, 268, 386, 268, 'VS') + fig(c)

def b_numeral(c):
    rd = c.rnd; n = c.listnum or (c.nums[0] if c.nums else ''); cnt = min(int(n), 12) if n.isdigit() else 6
    if c.v == 1:   # a numeral ringed by its items
        s = C(240, 150, 120, 'k-ring dash') + T(240, 206, n, 'k-num', 'middle'); hot = rd.randrange(cnt)
        for k in range(cnt):
            a = -1.57 + k * 6.283 / cnt; s += C(240 + math.cos(a) * 120, 150 + math.sin(a) * 120, 10, 'k-hot' if k == hot else 'k-nd strong') + T(240 + math.cos(a) * 120, 153.5 + math.sin(a) * 120, str(k + 1), 'k-tx sm', 'middle')
        return s + fig(c)
    if c.v == 2:   # a numeral beside a grid of items
        s = T(120, 210, n, 'k-num', 'middle') + dim(40, 250, 200, 250, 'ITEMS'); cols = 3 if cnt > 6 else 2; rows = math.ceil(cnt / cols); hh = 240 / rows; hot = rd.randrange(cnt)
        for k in range(cnt):
            r_, col = divmod(k, cols); x, y = 250 + col * 70, 30 + r_ * hh
            s += R(x, y, 60, hh - 10, 8, 'k-hot' if k == hot else 'k-nd') + I(rd.choice(['check', 'shield', 'lock', 'key', 'eye', 'users', 'file-check']), x + 30, y + (hh - 10) / 2, .6)
        return s + fig(c)
    s = C(200, 150, 120, 'k-ring dash') + L(60, 210, 360, 210, 'k-dim') + L(60, 90, 360, 90, 'k-dim') + T(200, 205, n, 'k-num', 'middle') + T(70, 84, 'CAP HEIGHT', 'k-tx sm') + T(70, 226, 'BASELINE', 'k-tx sm')
    for k in range(cnt):
        y = 40 + k * (220 / max(cnt, 1)); s += R(390, y, 14, 14, 3, 'k-hot' if k == 0 else 'k-nd') + R(410, y + 4, rd.uniform(24, 50), 6, 3, 'k-bar2')
    return s + fig(c)

def b_spark(c):
    rd = c.rnd
    if c.v == 1:   # a prompt and a grounded answer
        s = R(40, 40, 280, 54, 16, 'k-nd strong') + T(60, 72, '"' + rd.choice(['Who can see payroll?', 'Summarise Q3 deals', 'Find HR files', 'Show salary data']) + '"', 'k-tx')
        s += R(140, 120, 300, 110, 16, 'k-hot') + I('ai', 166, 146, .9, 'k-ic hot') + bars(186, 140, 220, rd, 3, 14)
        for k in range(3): s += R(160 + k * 90, 196, 80, 22, 6) + I(rd.choice(['file', 'mail', 'database']), 174 + k * 90, 207, .5) + R(186 + k * 90, 204, 44, 5, 2, 'k-bar2')
        return s + T(140, 262, 'GROUNDED IN YOUR DATA', 'k-tx') + fig(c)
    if c.v == 2:   # model layers
        cols = [3, 5, 5, 2]; s = ''; pos = [[(70 + i * 110, 150 + (k - (n - 1) / 2) * 46) for k in range(n)] for i, n in enumerate(cols)]
        for i in range(3):
            for a in pos[i]:
                for b in pos[i + 1]: s += L(*a, *b, 'k-ln faint')
        hot = rd.randrange(2)
        for i, col in enumerate(pos):
            for k, (x, y) in enumerate(col): s += C(x, y, 13, 'k-hot' if i == 3 and k == hot else 'k-nd strong')
        return s + I('ai', 70, 34, .9) + T(392, 284, 'OUTPUT', 'k-tx') + fig(c)
    cx, cy = 240, 150; s = hexagon(cx, cy, 50, 'k-nd strong') + I('ai', cx, cy, 1.5) + C(cx, cy, 100, 'k-ring dash'); n = rd.randint(5, 7)
    for k in range(n):
        a = k * 6.283 / n + rd.uniform(-.2, .2); x, y = cx + math.cos(a) * 100, cy + math.sin(a) * 100
        s += L(cx + math.cos(a) * 50, cy + math.sin(a) * 50, x - math.cos(a) * 20, y - math.sin(a) * 20, 'k-ln k-flow' + (' hot' if k == 0 else '')) + R(x - 18, y - 18, 36, 36, 9, 'k-hot' if k == 0 else 'k-nd') + I(rd.choice(['file', 'mail', 'database', 'folder', 'users']), x, y, .7)
    return s + T(cx, 22, 'PROMPT → GROUNDING → DATA', 'k-tx sm', 'middle') + fig(c)

def b_idcard(c):
    rd = c.rnd; labs = c.tags or ['ATTRIBUTES', 'GROUPS', 'ROLES']
    if c.v == 1:   # a fan of identities
        s = ''
        for k in range(3):
            x, y = 90 + k * 60, 60 + k * 26
            s += f'<g transform="rotate({-10 + k * 10} {x + 110} {y + 70})">' + R(x, y, 220, 140, 14, 'k-hot' if k == 2 else 'k-nd strong') + C(x + 44, y + 56, 24) + I('user', x + 44, y + 56, .9) + bars(x + 86, y + 36, 110, rd, 3, 18) + '</g>'
        return s + T(40, 34, c.ann[0], 'k-tx') + fig(c)
    if c.v == 2:   # a badge on a lanyard
        s = P('M200 10 L240 90 L280 10', 'k-ln thick') + R(170, 90, 140, 190, 16, 'k-nd strong') + R(220, 100, 40, 10, 4) + C(240, 158, 30) + I('user', 240, 158, 1.1) + R(196, 204, 88, 8, 4, 'k-bar') + R(206, 222, 68, 6, 3, 'k-bar2') + R(196, 244, 88, 22, 5, 'k-hot')
        for k, lab in enumerate(labs[:3]):
            y = 120 + k * 50; s += L(310, y, 350, y) + T(356, y + 4, lab, 'k-tx sm')
        return s + fig(c)
    x0, y0 = 120, 60; s = R(x0, y0, 240, 150, 16, 'k-nd strong') + R(x0 + 18, y0 + 22, 66, 78, 8) + I('user', x0 + 51, y0 + 58, 1.4) + bars(x0 + 100, y0 + 28, 120, rd, 4, 22) + R(x0 + 18, y0 + 114, 34, 24, 4, 'k-hot')
    for k, lab in enumerate(labs[:3]):
        y = y0 + 30 + k * 44; s += L(x0 + 240, y, x0 + 270, y) + T(x0 + 276, y + 4, lab, 'k-tx sm')
    return s + dim(x0, y0 + 172, x0 + 240, y0 + 172, '85.6 MM') + fig(c)

def b_gears(c):
    rd = c.rnd
    if c.v == 1:   # a gear train
        s = ''; xs = [60, 150, 250, 360]; rs = [40, 52, 44, 58]; hot = rd.randrange(4); icons = c.icons[0] + c.icons[1]
        for k, (x, r) in enumerate(zip(xs, rs)):
            y = 150 + (k % 2) * 20 - 10; s += gear(x, y, r, 10 + k * 2, 'k-hot' if k == hot else 'k-nd strong' if k % 2 else 'k-nd') + I(icons[k % len(icons)], x, y, .8, 'k-ic hot' if k == hot else 'k-ic')
        return s + T(40, 40, c.ann[0], 'k-tx') + dim(20, 262, 418, 262, 'DRIVE') + fig(c)
    if c.v == 2:   # a gear and a checklist
        s = gear(150, 150, 96, 16, 'k-nd strong') + I('settings', 150, 150, 2) + R(280, 50, 160, 200, 12, 'k-nd strong'); n = rd.randint(4, 6)
        for k in range(n):
            y = 82 + k * 30; s += R(296, y - 8, 14, 14, 3, 'k-hot' if k == 0 else 'k-nd') + (P(f'M298 {y} l3 3 l7 -8', 'k-ln thick') if k < n - 1 else '') + R(318, y - 3, rd.uniform(50, 100), 6, 3, 'k-bar2')
        return s + T(280, 38, c.ann[0], 'k-tx') + fig(c)
    s = gear(190, 140, 78, 14, 'k-nd strong') + gear(310, 198, 54, 10, 'k-nd') + gear(330, 70, 40, 8, 'k-hot')
    s += I(c.icons[1][0], 190, 140, 1.2) + I(c.icons[0][0], 310, 198, .9) + I('settings', 330, 70, .8, 'k-ic hot')
    return s + T(60, 40, c.ann[0]) + dim(112, 262, 268, 262, f'Ø {rd.randint(120, 180)}') + fig(c)

def b_magnify(c):
    rd = c.rnd
    if c.v == 1:   # a lens on one row of a table
        s = R(40, 30, 380, 240, 12, 'k-nd strong'); hot = rd.randint(2, 6)
        for k in range(8):
            y = 50 + k * 27; s += L(52, y + 22, 408, y + 22, 'k-axis') + R(60, y + 6, rd.uniform(60, 110), 6, 3, 'k-bar2') + R(200, y + 6, rd.uniform(60, 110), 6, 3, 'k-bar2' if k != hot else 'k-bar')
        y = 50 + hot * 27 + 9
        return s + C(300, y, 44, 'k-lens') + L(332, y + 32, 380, y + 80, 'k-ln thick') + T(350, max(y - 50, 22), c.ann[0], 'k-tx hot') + fig(c)
    if c.v == 2:   # a lens on a network
        pts = [(rd.uniform(50, 430), rd.uniform(40, 260)) for _ in range(14)]; s = ''
        for a in range(len(pts)):
            for b in range(a + 1, len(pts)):
                if (pts[a][0] - pts[b][0]) ** 2 + (pts[a][1] - pts[b][1]) ** 2 < 120 ** 2: s += L(*pts[a], *pts[b], 'k-ln faint')
        s += ''.join(C(x, y, 7, 'k-nd strong') for x, y in pts)
        hx, hy = pts[rd.randrange(len(pts))]
        return s + C(hx, hy, 40, 'k-lens') + C(hx, hy, 9, 'k-hot k-pulse') + L(hx + 28, hy + 28, hx + 64, hy + 64, 'k-ln thick') + T(min(hx + 44, 400), max(hy - 36, 20), c.ann[0], 'k-tx hot') + fig(c)
    s = ''
    for i in range(6):
        for j in range(4): s += I(rd.choice(['file', 'file', 'folder', 'mail', 'database']), 70 + i * 62, 60 + j * 58, .9, 'k-ic dim')
    hx, hy = 70 + rd.randrange(1, 5) * 62, 60 + rd.randrange(1, 3) * 58
    return s + C(hx, hy, 46, 'k-lens') + I('file-check', hx, hy, 1.2, 'k-ic hot') + L(hx + 33, hy + 33, hx + 74, hy + 74, 'k-ln thick') + T(hx + 52, hy - 40, c.ann[0], 'k-tx hot') + fig(c)

def b_timeline(c):
    rd = c.rnd
    marks = ['LAST LOGON', 'DAY 30', 'DAY 60', 'DAY 90'] if re.search('stale|inactive|dormant', c.t) else rd.choice([['CREATE', 'ACTIVE', 'REVIEW', 'DISABLE', 'DELETE'], ['Q1', 'Q2', 'Q3', 'Q4'], ['DAY 0', 'DAY 30', 'DAY 60', 'DAY 90']])
    n = len(marks); hot = rd.randrange(1, n)
    if c.v == 1:   # vertical
        s = L(240, 20, 240, 280, 'k-ln thick')
        for k, m in enumerate(marks):
            y = 40 + k * (220 / (n - 1)); left = k % 2 == 0
            s += C(240, y, 8, 'k-hot k-pulse' if k == hot else 'k-nd strong') + L(240 + (-12 if left else 12), y, 240 + (-40 if left else 40), y)
            s += R(240 + (-150 if left else 40), y - 15, 110, 30, 8, 'k-hot' if k == hot else 'k-nd') + T(240 + (-95 if left else 95), y + 4, m, 'k-tx sm', 'middle')
        return s + I('calendar', 420, 40, .9) + fig(c)
    if c.v == 2:   # Gantt bars
        s = ''.join(L(80 + k * 90, 26, 80 + k * 90, 270, 'k-axis') for k in range(5)); hot2 = rd.randrange(5)
        for k in range(5):
            y = 50 + k * 44; x = 80 + rd.uniform(0, 160); w = rd.uniform(80, 200)
            s += I('user', 50, y + 10, .6) + R(x, y, w, 20, 6, 'k-hot' if k == hot2 else 'k-nd strong') + PL([(x + w + 14, y + 10), (x + w + 22, y + 2), (x + w + 30, y + 10), (x + w + 22, y + 18)], 'k-nd')
        return s + ''.join(T(80 + k * 90, 288, m[:8], 'k-tx sm', 'middle') for k, m in enumerate(marks[:5])) + fig(c)
    s = L(40, 150, 440, 150, 'k-ln thick')
    for k, m in enumerate(marks):
        x = 60 + k * (360 / (n - 1)); up = k % 2 == 0
        s += C(x, 150, 9, 'k-hot k-pulse' if k == hot else 'k-nd strong') + L(x, 150 + (-14 if up else 14), x, 150 + (-50 if up else 50))
        s += R(x - 34, 150 + (-84 if up else 50), 68, 34, 8, 'k-hot' if k == hot else 'k-nd') + T(x, 150 + (-63 if up else 71), m, 'k-tx sm', 'middle')
    return s + I('calendar', 36, 110, .9) + fig(c)

def b_scale(c):
    rd = c.rnd
    if c.v == 1:   # return over time
        s = L(40, 250, 440, 250, 'k-axis') + L(40, 30, 40, 250, 'k-axis'); vals = sorted(rd.uniform(30, 200) for _ in range(6))
        for k, v in enumerate(vals): s += R(70 + k * 60, 250 - v, 36, v, 4, 'k-hot' if k == 5 else 'k-nd strong')
        s += P(poly([(88 + k * 60, 240 - v) for k, v in enumerate(vals)]), 'k-ln hot thick')
        return s + T(70, 40, f'ROI {rd.randint(120, 480)}%', 'k-tx big') + I('money', 420, 40, .9) + fig(c)
    if c.v == 2:   # coins against cover
        s = ''.join(E(150, 240 - k * 16, 50, 12, 'k-nd strong') for k in range(rd.randint(4, 7))) + ''.join(E(330, 240 - k * 16, 50, 12, 'k-hot') for k in range(rd.randint(8, 11)))
        return s + T(150, 280, 'COST', 'k-tx', 'middle') + T(330, 280, 'RISK AVOIDED', 'k-tx hot', 'middle') + I('shield', 330, 50, 1.2) + fig(c)
    t = rd.uniform(-10, 10)
    s = L(240, 60, 240, 250, 'k-ln thick') + L(200, 250, 280, 250, 'k-ln thick') + f'<g transform="rotate({f(t)} 240 80)">' + L(110, 80, 370, 80, 'k-ln thick')
    s += L(130, 80, 110, 160) + L(130, 80, 150, 160) + L(350, 80, 330, 160) + L(350, 80, 370, 160) + P('M100 160 L160 160 A30 14 0 0 1 100 160 Z', 'k-nd strong') + P('M320 160 L380 160 A30 14 0 0 1 320 160 Z', 'k-nd strong')
    return s + I(c.icons[1][0], 130, 140, .8) + I('money', 350, 140, .8, 'k-ic hot') + '</g>' + C(240, 80, 8, 'k-hot') + T(240, 40, c.ann[0], 'k-tx', 'middle') + fig(c)

NUMERAL_RX = (r'^(?:top\s+)?\d{1,2}\b|\b\d{1,2}\s+(?:best|ways|tips|steps|common|things|reasons|tools|risks|signs|mistakes|practices|questions|types|'
              r'alternatives|key|essential|critical|forgotten|affordable|sneaky|warning|vulnerabilities|security|cybersecurity)')

# name, family, tags (regex on the title), function; every scene has three layouts
SCENES = [
    ('scope', 'radar', r'monitor|detect|visib|alert|siem|\bmdr\b|anomal|suspicious|hunt|false positive|warning|signs', r_scope),
    ('spread', 'radar', r'ransom|worm|malware|spread|virus|trojan|propagat|lateral|botnet|infect', r_spread),
    ('ddos', 'radar', r'ddos|denial|flood|brute|traffic|bot\b|surface', r_ddos),
    ('phish', 'radar', r'phish|spear|e-?mail|harvest|social engineer|spoof|bait|lure', r_phish),
    ('pulse', 'radar', r'ueba|behavio|activity|monitor|anomal|database activity|user activity|insider', r_pulse),
    ('target', 'radar', r'spear|target|insider|privileg|escalat|whal|takeover|admin', r_target),
    ('exfil', 'radar', r'breach|exfil|leak|loss|\bdlp\b|stolen|theft|after-effects|data breach|exposure', r_exfil),
    ('globe', 'radar', r'global|world|nation|landscape|trend|statistic|cyber ?security|threats|legacy', r_globe),
    ('terminal', 'radar', r'log|keylog|siem|command|script|terminal|forensic|event|laas', r_terminal),
    ('keys', 'radar', r'brute|password|credential|spray|crack|hash|kerberoast|pass-the|stuffing', r_keys),
    ('hive', 'radar', r'zero-day|vulnerab|exploit|patch|penetration|red team|blue team|dcshadow|dcsync|risk assessment', r_hive),
    ('chain', 'radar', r'kill chain|mitre|att&ck|incident response|response plan|stages|steps of', r_chain),
    ('eye', 'radar', r'visib|shadow|hidden|blind|see|watch|uncover', r_eye),
    ('hub', 'bp', r'access|identity|data security|platform|govern|lepide|protect|disconnect|new in', b_hub),
    ('forest', 'bp', r'active directory|\bad\b|domain|forest|organizational unit|\bou\b|ldap|fsmo|trust', b_forest),
    ('org', 'bp', r'privileg|admin|role|rbac|hierarch|group|membership|delegat|\bpam\b|\bpim\b|\bepm\b|vendor', b_org),
    ('rack', 'bp', r'server|domain controller|exchange|sql|backup|recover|disaster|kubernetes|infrastructure|smb|port', b_rack),
    ('folders', 'bp', r'ntfs|share|folder|file|permission|smb|onedrive|open shares', b_folders),
    ('matrix', 'bp', r'access review|excessive|least privilege|permission|entitlement|attestation|granular|over-permission|effective|crud', b_matrix),
    ('doc', 'bp', r'complian|hipaa|gdpr|pci|cjis|sox\b|nist|iso|ccpa|checklist|audit-ready|policy|template|framework|regulat|soc audit|privacy|sled|phi\b', b_doc),
    ('flow', 'bp', r'how to|steps|implement|process|plan|create|build|set up|configure|guide|prepare|reduce|prevent|clean up|what changed', b_flow),
    ('lock', 'bp', r'encrypt|password|mfa|multi-factor|authenticat|secure|protect|pgp|saml|zero trust', b_lock),
    ('db', 'bp', r'database|classif|sensitive|pii|phi|record|integrity|data\b|discover|unstructured', b_db),
    ('cloud', 'bp', r'365|office|sharepoint|onedrive|teams|exchange online|azure|entra|cloud|saas|kubernetes', b_cloud),
    ('ticket', 'bp', r'kerberos|event id|ticket|\btgt\b|logon|4768|4769|4771|4773|4774|4775|4660|4740', b_ticket),
    ('compare', 'bp', r'\bvs\b|versus|difference|compared', b_compare),
    ('numeral', 'bp', NUMERAL_RX, b_numeral),
    ('spark', 'bp', r'copilot|\bai\b|chatgpt|llm|genai|machine learning', b_spark),
    ('idcard', 'bp', r'identity|\biam\b|ciam|saml|sso|account|lifecycle|service account|onboard|user', b_idcard),
    ('gears', 'bp', r'governance|management|automat|best practice|strategy|program|operation|tool', b_gears),
    ('magnify', 'bp', r'audit|find|discover|identify|search|investigat|review|track|report|what is', b_magnify),
    ('timeline', 'bp', r'lifecycle|retention|history|timeline|stale|inactive|expire|age|dormant|changed|v6', b_timeline),
    ('scale', 'bp', r'cost|price|pricing|\broi\b|budget|business case|licens|affordable', b_scale),
]
