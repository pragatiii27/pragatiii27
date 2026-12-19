"""Shared look for every SVG on the profile: palette, fonts (embedded, subset) and helpers."""
import base64, io, os
from html import escape
from fontTools import subset
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = {
    'display': os.path.join(HERE, 'fonts', 'unbounded-latin-800-normal.woff2'),
    'display-light': os.path.join(HERE, 'fonts', 'unbounded-latin-300-normal.woff2'),
    'body': os.path.join(HERE, 'fonts', 'inter-latin-400-normal.woff2'),
    'body-bold': os.path.join(HERE, 'fonts', 'inter-latin-600-normal.woff2'),
}
FAMILY = {'display': ('PDisplay', 800), 'display-light': ('PDisplay', 300),
          'body': ('PBody', 400), 'body-bold': ('PBody', 600)}

C = dict(bg='#07060D', panel='#0E0C18', line='#221E36', text='#ECEAF6', muted='#9A97B0',
         dim='#5E5A78', purple='#8B5CF6', blue='#3D6BFF', cyan='#22D3EE', violet='#C4B5FD')


def _subset(path, text):
    opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['kern', 'liga']
    f = TTFont(path)
    s = subset.Subsetter(opts); s.populate(text=text + ' ·—’'); s.subset(f)
    buf = io.BytesIO(); f.flavor = 'woff2'; f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def font_css(texts):
    """texts: {'display': 'chars used', 'body': '...'} -> <style> with embedded subset fonts."""
    rules = []
    for key, txt in texts.items():
        if not txt:
            continue
        fam, w = FAMILY[key]
        rules.append(f"@font-face{{font-family:{fam};font-weight:{w};"
                     f"src:url(data:font/woff2;base64,{_subset(FONTS[key], txt)}) format('woff2')}}")
    return '<style>' + ''.join(rules) + \
        '.d{font-family:PDisplay,Verdana,sans-serif}.b{font-family:PBody,Helvetica,Arial,sans-serif}</style>'


def gradient_defs():
    return (f'<linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{C["purple"]}"/><stop offset=".55" stop-color="{C["blue"]}"/>'
            f'<stop offset="1" stop-color="{C["cyan"]}"/></linearGradient>')


def panel(w, h, inner, title=None, chars_extra=''):
    """A rounded dark panel; returns full svg text. `inner` is svg markup."""
    return inner


def t(x):
    return escape(str(x))
