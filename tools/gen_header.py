"""Animated profile header: name + role on the left, a slowly turning 3D point sphere on the right."""
import math, random, os
from kit import C, font_css, gradient_defs, t

random.seed(11)
W, H = 1000, 340
CX, CY, R = 800, 170, 112
N, K, DUR = 230, 30, 26
TILT = math.radians(24)

HELLO, FIRST, LAST = "Hi, I'm", 'PRAGATI', 'SURYAWANSHI'
ROLE = 'Full-Stack Developer'
SUB = 'React · Node · Python · PostgreSQL · AI/ML'
EDU = 'B.Tech Computer Engineering · 2028'


def proj(p, a):
    x, y, z = p
    x, z = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    y, z = y * math.cos(TILT) - z * math.sin(TILT), y * math.sin(TILT) + z * math.cos(TILT)
    return CX + R * x, CY - R * y, z


def mix(a, b, k):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(a[i] + (b[i] - a[i]) * k):02x}' for i in range(3))


ga = math.pi * (3 - math.sqrt(5))
pts = []
for i in range(N):
    y = 1 - 2 * (i + .5) / N; r = math.sqrt(1 - y * y); th = ga * i
    pts.append((r * math.cos(th), y, r * math.sin(th)))

o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Pragati Suryawanshi — Full-Stack Developer">')
o.append(font_css({'display': FIRST + LAST, 'display-light': LAST, 'body': HELLO + SUB + EDU, 'body-bold': ROLE}))
o.append(f'''<defs>{gradient_defs()}
<radialGradient id="glowP" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{C['purple']}" stop-opacity=".45"/><stop offset="1" stop-color="{C['purple']}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowC" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{C['cyan']}" stop-opacity=".22"/><stop offset="1" stop-color="{C['cyan']}" stop-opacity="0"/></radialGradient>
<linearGradient id="fadeLine" x1="0" x2="1"><stop offset="0" stop-color="{C['cyan']}"/><stop offset="1" stop-color="{C['purple']}" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="{C['line']}" stroke-width=".6"/></pattern>
<linearGradient id="gridFade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".55" stop-color="#fff" stop-opacity=".0"/><stop offset="1" stop-color="#fff" stop-opacity=".55"/></linearGradient>
<mask id="gm"><rect width="{W}" height="{H}" fill="url(#gridFade)"/></mask>
<clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>''')
o.append(f'<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="{C["bg"]}"/>')
o.append(f'<rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gm)"/>')
o.append(f'<circle cx="{CX - 30}" cy="{CY + 10}" r="230" fill="url(#glowP)"><animate attributeName="r" values="215;245;215" dur="9s" repeatCount="indefinite"/></circle>')
o.append(f'<circle cx="{CX + 60}" cy="{CY - 40}" r="170" fill="url(#glowC)"/>')
# orbit + traveller
rx, ry = R * 1.38, R * .34
o.append(f'<g transform="rotate(-16 {CX} {CY})"><ellipse cx="{CX}" cy="{CY}" rx="{rx:.0f}" ry="{ry:.0f}" fill="none" '
         f'stroke="url(#brand)" stroke-opacity=".45" stroke-width="1.2"/>'
         f'<circle r="3.6" fill="{C["cyan"]}"><animateMotion dur="8s" repeatCount="indefinite" '
         f'path="M {CX - rx:.1f} {CY} a {rx:.1f} {ry:.1f} 0 1 0 {2 * rx:.1f} 0 a {rx:.1f} {ry:.1f} 0 1 0 {-2 * rx:.1f} 0"/></circle></g>')
for p in pts:
    xs, ys, rs, os_, cs = [], [], [], [], []
    for k in range(K + 1):
        X, Y, Z = proj(p, 2 * math.pi * k / K); d = (Z + 1) / 2
        xs.append(f'{X:.1f}'); ys.append(f'{Y:.1f}'); rs.append(f'{.9 + 1.3 * d:.2f}')
        os_.append(f'{.12 + .88 * d ** 1.5:.2f}')
        cs.append(mix(C['purple'], C['cyan'], d) if d > .5 else mix(C['purple'], C['blue'], d * 2) if d > .25 else C['purple'])
    j = ';'.join
    o.append(f'<circle cx="{xs[0]}" cy="{ys[0]}" r="{rs[0]}" fill="{cs[0]}" opacity="{os_[0]}">'
             f'<animate attributeName="cx" values="{j(xs)}" dur="{DUR}s" repeatCount="indefinite"/>'
             f'<animate attributeName="cy" values="{j(ys)}" dur="{DUR}s" repeatCount="indefinite"/>'
             f'<animate attributeName="r" values="{j(rs)}" dur="{DUR}s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="{j(os_)}" dur="{DUR}s" repeatCount="indefinite"/>'
             f'<animate attributeName="fill" values="{j(cs)}" dur="{DUR}s" repeatCount="indefinite"/></circle>')
# text
o.append(f'<text x="64" y="92" class="b" font-size="17" fill="{C["cyan"]}">{t(HELLO)}</text>')
o.append(f'<text x="60" y="160" class="d" font-weight="800" font-size="62" letter-spacing="-1" fill="url(#brand)">{FIRST}</text>')
o.append(f'<text x="63" y="198" class="d" font-weight="300" font-size="24" letter-spacing="6" fill="{C["text"]}">{LAST}</text>')
o.append(f'<rect x="64" y="222" height="2" width="230" fill="url(#fadeLine)"><animate attributeName="width" values="0;230;230" keyTimes="0;.3;1" dur="7s" repeatCount="indefinite"/></rect>')
o.append(f'<text x="64" y="256" class="b" font-weight="600" font-size="20" fill="{C["text"]}">{t(ROLE)}</text>')
o.append(f'<text x="64" y="282" class="b" font-size="14.5" fill="{C["muted"]}">{t(SUB)}</text>')
o.append(f'<text x="64" y="306" class="b" font-size="13" fill="{C["dim"]}">{t(EDU)}</text>')
o.append(f'</g><rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{C["line"]}"/></svg>')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'header.svg')
open(out, 'w').write('\n'.join(o))
print('header', os.path.getsize(out) // 1024, 'KB')
