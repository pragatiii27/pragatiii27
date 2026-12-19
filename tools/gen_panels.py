"""Static profile panels: section titles, tech stack, and 'right now'."""
import os
from kit import C, font_css, gradient_defs, t

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
W = 1000


def save(name, svg):
    open(os.path.join(OUT, name), 'w').write(svg)


def frame(h, body, fonts, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{t(label)}">'
            f'{font_css(fonts)}<defs>{gradient_defs()}</defs>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="18" fill="{C["panel"]}" stroke="{C["line"]}"/>{body}</svg>')


# ---- section titles -------------------------------------------------------
TITLES = {'stack': 'Stack', 'work': 'Selected work', 'activity': 'Activity', 'now': 'Right now', 'contact': 'Say hi'}
for key, word in TITLES.items():
    h = 64
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{t(word)}">'
           f'{font_css({"display": word})}<defs>{gradient_defs()}'
           f'<linearGradient id="rule" x1="0" x2="1"><stop offset="0" stop-color="{C["purple"]}" stop-opacity=".9"/>'
           f'<stop offset="1" stop-color="{C["cyan"]}" stop-opacity="0"/></linearGradient></defs>'
           f'<text x="4" y="42" class="d" font-weight="800" font-size="26" fill="url(#brand)">{t(word)}</text>'
           f'<rect x="4" y="56" width="{W - 8}" height="1.5" fill="url(#rule)"/></svg>')
    save(f'title-{key}.svg', svg)

# ---- stack ----------------------------------------------------------------
STACK = [
    ('Frontend', C['purple'], ['React', 'Next.js', 'TypeScript', 'Tailwind CSS', 'Three.js / R3F', 'Framer Motion', 'Recharts']),
    ('Backend', C['blue'], ['Node.js', 'Express', 'FastAPI', 'Flask', 'Prisma', 'Zod', 'JWT auth']),
    ('Data', '#5B8CFF', ['PostgreSQL', 'Supabase', 'SQLAlchemy', 'Drizzle', 'Row Level Security']),
    ('AI / ML', C['cyan'], ['LLM evaluation', 'Ollama', 'OpenAI API', 'Vercel AI SDK', 'OpenCV', 'face_recognition']),
    ('Ship it', C['violet'], ['Git & GitHub', 'Vercel', 'Render', 'Docker', 'Python · Java · SQL']),
]
colw = (W - 64) / len(STACK)
rows = max(len(i) for _, _, i in STACK)
h = 96 + rows * 30
body = []
disp, txt = '', ''
for i, (cat, col, items) in enumerate(STACK):
    x = 32 + i * colw
    body.append(f'<circle cx="{x + 5}" cy="45" r="5" fill="{col}"/>')
    body.append(f'<text x="{x + 18}" y="50" class="d" font-weight="800" font-size="14" fill="{C["text"]}">{t(cat)}</text>')
    disp += cat
    for k, it in enumerate(items):
        body.append(f'<text x="{x + 18}" y="{88 + k * 30}" class="b" font-size="15" fill="{C["muted"]}">{t(it)}</text>')
        txt += it
    if i:
        body.append(f'<line x1="{x - 12}" y1="30" x2="{x - 12}" y2="{h - 26}" stroke="{C["line"]}"/>')
save('stack.svg', frame(h, ''.join(body), {'display': disp, 'body': txt}, 'Tech stack: ' + '; '.join(c + ': ' + ', '.join(i) for c, _, i in STACK)))

# ---- right now --------------------------------------------------------------
NOW = [
    ('Building', 'JudgeTrust — checking whether LLM answers, and the LLM judges grading them, can be trusted.'),
    ('Practising', 'Data structures & algorithms in Java, one accepted LeetCode problem at a time.'),
    ('Exploring', '3D on the web with Three.js and React Three Fiber.'),
    ('Shipping', 'Full-stack apps to Vercel and Render, with real databases and auth.'),
]
h = 40 + len(NOW) * 46
body, d, b = [], '', ''
for k, (lab, line) in enumerate(NOW):
    y = 54 + k * 46
    body.append(f'<text x="32" y="{y}" class="d" font-weight="800" font-size="14" fill="{[C["purple"], C["blue"], C["cyan"], C["violet"]][k]}">{t(lab)}</text>')
    body.append(f'<text x="176" y="{y}" class="b" font-size="15.5" fill="{C["text"]}">{t(line)}</text>')
    d += lab; b += line
save('now.svg', frame(h, ''.join(body), {'display': d, 'body': b}, 'Right now: ' + ' '.join(f'{a}: {c}' for a, c in NOW)))
print('panels ok')
