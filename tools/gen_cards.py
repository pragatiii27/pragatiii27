"""Project cards for the profile: real screenshot + name + one line + tech tags, as SVG with embedded fonts."""
import base64, io, os
from PIL import Image
from kit import C, font_css, gradient_defs, t

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'cards')
os.makedirs(OUT, exist_ok=True)
SHOTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shots')
W, H = 900, 580
PROJ = [
    ('judgetrust', 'JudgeTrust', 'Tests LLM answers, and how far the LLM judges grading them can be trusted.',
     ['FastAPI', 'React', 'Ollama', 'SQLAlchemy'], 'Live'),
    ('stayiq', 'StayIQ', 'Guests ask once; the right hotel team gets it live and managers see the numbers.',
     ['Next.js', 'Supabase', 'Three.js', 'Postgres RLS'], 'Live'),
    ('nmc', 'NMC Kumbh 2027', 'Tender, budget and project workflow for Kumbh Mela infrastructure works.',
     ['Express', 'Prisma', 'PostgreSQL', 'React'], 'Live'),
    ('kalsepakka', 'Kal Se Pakka', 'A max heap picks your next task, and every postponement is logged.',
     ['React', 'Supabase', 'Max heap', 'Recharts'], 'Live'),
    ('wildguard', 'WildGuard', 'A Raspberry Pi spots wild animals at the farm edge and sounds an alarm.',
     ['Raspberry Pi', 'MobileNetV2', 'Flask', 'OpenCV'], 'IoT'),
    ('luna', 'Luna', 'A calm personal planner and journal: a little plan, a lighter mind.',
     ['React', 'Vite'], 'Live'),
]


def shot_b64(slug, w, h):
    src = os.path.join(SHOTS, slug + '.jpg')
    im = Image.open(src).convert('RGB')
    r = im.width / im.height
    if r > w / h:
        nw = int(im.height * w / h); im = im.crop(((im.width - nw) // 2, 0, (im.width - nw) // 2 + nw, im.height))
    else:
        im = im.crop((0, 0, im.width, int(im.width * h / w)))
    im = im.resize((w * 2 // 2 * 1, h), Image.LANCZOS) if False else im.resize((int(w * 1.6), int(h * 1.6)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=78)
    return base64.b64encode(buf.getvalue()).decode()


for slug, name, line, tags, status in PROJ:
    pad = 26; sw = W - 2 * pad; sh = 360
    tagx, chips = pad, []
    for tg in tags:
        tw = 12 + len(tg) * 8.3
        chips.append(f'<rect x="{tagx}" y="{H - 66}" width="{tw:.0f}" height="30" rx="15" fill="{C["line"]}" fill-opacity=".7"/>'
                     f'<text x="{tagx + tw / 2:.0f}" y="{H - 46}" text-anchor="middle" class="b" font-size="14" fill="{C["violet"]}">{t(tg)}</text>')
        tagx += tw + 8
    live = status == 'Live'
    sc = C['cyan'] if live else C['muted']
    st = (f'<rect x="{W - pad - 86}" y="{pad + sh + 30}" width="86" height="30" rx="15" fill="{sc}" fill-opacity=".12" stroke="{sc}" stroke-opacity=".6"/>'
          f'<circle cx="{W - pad - 68}" cy="{pad + sh + 45}" r="4" fill="{sc}">' +
          ('<animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/>' if live else '') +
          f'</circle><text x="{W - pad - 56}" y="{pad + sh + 50}" class="b" font-weight="600" font-size="14" fill="{sc}">{"Live" if live else "Code"}</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{t(name)}: {t(line)}">
{font_css({'display': name, 'body': line + ''.join(tags) + 'LiveCode', 'body-bold': 'LiveCode'})}
<defs>{gradient_defs()}<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath><clipPath id="s"><rect x="{pad}" y="{pad}" width="{sw}" height="{sh}" rx="14"/></clipPath>
<radialGradient id="g" cx="50%" cy="0%" r="70%"><stop offset="0" stop-color="{C['purple']}" stop-opacity=".35"/><stop offset="1" stop-color="{C['purple']}" stop-opacity="0"/></radialGradient></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{C['panel']}"/><rect width="{W}" height="{H}" fill="url(#g)"/>
<image x="{pad}" y="{pad}" width="{sw}" height="{sh}" preserveAspectRatio="xMidYMin slice" clip-path="url(#s)" href="data:image/jpeg;base64,{shot_b64(slug, sw, sh)}"/>
<rect x="{pad + .5}" y="{pad + .5}" width="{sw - 1}" height="{sh - 1}" rx="14" fill="none" stroke="#ffffff" stroke-opacity=".08"/>
<rect x="0" y="{H - 3}" width="{W}" height="3" fill="url(#brand)"/>
<text x="{pad}" y="{pad + sh + 54}" class="d" font-weight="800" font-size="30" fill="{C['text']}">{t(name)}</text>
<text x="{pad}" y="{pad + sh + 94}" class="b" font-size="18" fill="{C['muted']}">{t(line)}</text>
{st}{''.join(chips)}</g><rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="none" stroke="{C['line']}"/></svg>'''
    open(os.path.join(OUT, slug + '.svg'), 'w').write(svg)
    print(slug, os.path.getsize(os.path.join(OUT, slug + '.svg')) // 1024, 'KB')
