"""Daily GitHub activity panels (run by .github/workflows/stats.yml).

Reads public data for the profile owner through the GitHub GraphQL API and writes:
  assets/stats/activity.svg   — contribution calendar (last 52 weeks) + a few numbers
  assets/stats/languages.svg  — language share across owned, non-fork public repos
Needs GITHUB_TOKEN and GITHUB_USER in the environment. `--sample` renders with fake
data for local design work only (never committed).
"""
import json, os, sys, urllib.request, datetime as dt
from kit import C, font_css, gradient_defs, t

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'stats')
os.makedirs(OUT, exist_ok=True)
W = 1000

Q = '''query($login:String!){ user(login:$login){
  createdAt
  contributionsCollection{ totalCommitContributions totalPullRequestContributions totalIssueContributions
    contributionCalendar{ totalContributions weeks{ contributionDays{ date contributionCount } } } }
  repositories(ownerAffiliations:OWNER, isFork:false, privacy:PUBLIC, first:100){ totalCount
    nodes{ stargazerCount languages(first:10, orderBy:{field:SIZE,direction:DESC}){ edges{ size node{ name color } } } } } } }'''


def fetch(user, token):
    req = urllib.request.Request('https://api.github.com/graphql', data=json.dumps({'query': Q, 'variables': {'login': user}}).encode(),
                                 headers={'Authorization': 'bearer ' + token, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(req) as r:
        d = json.load(r)
    if 'errors' in d:
        raise SystemExit(d['errors'])
    return d['data']['user']


def sample():
    import random; random.seed(3)
    start = dt.date.today() - dt.timedelta(days=364 + dt.date.today().weekday() + 1)
    weeks = [{'contributionDays': [{'date': str(start + dt.timedelta(days=w * 7 + d)), 'contributionCount': max(0, int(random.gauss(2, 3)))} for d in range(7)]} for w in range(53)]
    return {'contributionsCollection': {'totalCommitContributions': 412, 'totalPullRequestContributions': 6, 'totalIssueContributions': 2,
            'contributionCalendar': {'totalContributions': 430, 'weeks': weeks}},
            'repositories': {'totalCount': 11, 'nodes': [{'stargazerCount': 0, 'languages': {'edges': [
                {'size': 500000, 'node': {'name': 'TypeScript', 'color': '#3178c6'}}, {'size': 300000, 'node': {'name': 'JavaScript', 'color': '#f1e05a'}},
                {'size': 200000, 'node': {'name': 'Python', 'color': '#3572A5'}}, {'size': 90000, 'node': {'name': 'CSS', 'color': '#663399'}},
                {'size': 40000, 'node': {'name': 'Java', 'color': '#b07219'}}]}}]}}


def streak(days):
    best = cur = 0
    for d in days:
        cur = cur + 1 if d['contributionCount'] else 0; best = max(best, cur)
    now = 0
    for d in reversed(days):
        if d['date'] > str(dt.date.today()):
            continue
        if d['contributionCount']:
            now += 1
        elif now or d['date'] != str(dt.date.today()):
            break
    return now, best


def shade(n, mx):
    if n == 0:
        return C['line'], 1
    k = min(1, n / max(1, mx * .6))
    stops = [C['purple'], C['blue'], C['cyan']]
    a, b = (stops[0], stops[1]) if k < .5 else (stops[1], stops[2]); f = k * 2 if k < .5 else (k - .5) * 2
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(pa[i] + (pb[i] - pa[i]) * f):02x}' for i in range(3)), .45 + .55 * k


def activity(u):
    cc = u['contributionsCollection']; cal = cc['contributionCalendar']
    weeks = cal['weeks'][-52:]; days = [d for w in weeks for d in w['contributionDays']]
    mx = max([d['contributionCount'] for d in days] + [1])
    cur, best = streak(days)
    stats = [(f"{cal['totalContributions']:,}", 'contributions, last 12 months'),
             (f"{cc['totalCommitContributions']:,}", 'commits'),
             (str(u['repositories']['totalCount']), 'public repositories'),
             (f'{best}', 'longest streak, days')]
    cell, gap, x0, y0 = 14, 3.6, 40, 150
    body = []
    for i, (num, lab) in enumerate(stats):
        x = 40 + i * 236
        body.append(f'<text x="{x}" y="70" class="d" font-weight="800" font-size="30" fill="url(#brand)">{t(num)}</text>'
                    f'<text x="{x}" y="96" class="b" font-size="14" fill="{C["muted"]}">{t(lab)}</text>')
    months = {}
    for wi, w in enumerate(weeks):
        for di, d in enumerate(w['contributionDays']):
            col, op = shade(d['contributionCount'], mx)
            x = x0 + wi * (cell + gap); y = y0 + di * (cell + gap)
            body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3.5" fill="{col}" fill-opacity="{op:.2f}">'
                        f'<title>{d["contributionCount"]} on {d["date"]}</title></rect>')
            m = d['date'][:7]
            if di == 0 and m not in months and int(d['date'][8:]) <= 7:
                months[m] = x
    for m, x in months.items():
        body.append(f'<text x="{x:.0f}" y="{y0 - 12}" class="b" font-size="12" fill="{C["dim"]}">{dt.date(int(m[:4]), int(m[5:]), 1).strftime("%b")}</text>')
    h = y0 + 7 * (cell + gap) + 30
    body.append(f'<text x="{W - 40}" y="{h - 10}" text-anchor="end" class="b" font-size="12" fill="{C["dim"]}">Updated {dt.date.today():%d %b %Y}</text>')
    chars = ''.join(s for s, _ in stats) + ''.join(l for _, l in stats) + 'JanFebMarAprMayJunJulAugSepOctNovDec Updated 0123456789'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" '
           f'aria-label="GitHub activity: {cal["totalContributions"]} contributions in the last year">'
           f'{font_css({"display": chars, "body": chars})}<defs>{gradient_defs()}</defs>'
           f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="18" fill="{C["panel"]}" stroke="{C["line"]}"/>{"".join(body)}</svg>')
    open(os.path.join(OUT, 'activity.svg'), 'w').write(svg)


def languages(u):
    tot = {}
    for r in u['repositories']['nodes']:
        for e in r['languages']['edges']:
            n = e['node']['name']; tot[n] = tot.get(n, 0) + e['size']
    items = sorted(tot.items(), key=lambda x: -x[1])
    top = items[:6]; rest = sum(v for _, v in items[6:])
    if rest:
        top.append(('Other', rest))
    s = sum(v for _, v in top) or 1
    palette = [C['purple'], C['blue'], C['cyan'], C['violet'], '#5B8CFF', '#7DD3FC', C['dim']]
    bx, by, bw, bh = 40, 56, W - 80, 14
    body = [f'<text x="40" y="38" class="d" font-weight="800" font-size="15" fill="{C["text"]}">Languages across my public repos</text>',
            f'<clipPath id="bar"><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="7"/></clipPath><g clip-path="url(#bar)">']
    x = bx
    for i, (n, v) in enumerate(top):
        w = bw * v / s
        body.append(f'<rect x="{x:.1f}" y="{by}" width="{w + .5:.1f}" height="{bh}" fill="{palette[i]}"/>'); x += w
    body.append('</g>')
    cols = 4
    for i, (n, v) in enumerate(top):
        cx = 40 + (i % cols) * 232; cy = 106 + (i // cols) * 30
        body.append(f'<circle cx="{cx + 5}" cy="{cy - 5}" r="5" fill="{palette[i]}"/>'
                    f'<text x="{cx + 18}" y="{cy}" class="b" font-size="15" fill="{C["text"]}">{t(n)}'
                    f'<tspan fill="{C["muted"]}"> {100 * v / s:.1f}%</tspan></text>')
    h = 106 + ((len(top) - 1) // cols) * 30 + 34
    chars = 'Languages across my public repos' + ''.join(n for n, _ in top) + '0123456789.% '
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" '
           f'aria-label="Languages: ' + ', '.join(f'{n} {100 * v / s:.0f}%' for n, v in top) + '">'
           f'{font_css({"display": chars, "body": chars})}<defs>{gradient_defs()}</defs>'
           f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="18" fill="{C["panel"]}" stroke="{C["line"]}"/>{"".join(body)}</svg>')
    open(os.path.join(OUT, 'languages.svg'), 'w').write(svg)


if __name__ == '__main__':
    u = sample() if '--sample' in sys.argv else fetch(os.environ['GITHUB_USER'], os.environ['GITHUB_TOKEN'])
    activity(u); languages(u)
    print('stats written')
