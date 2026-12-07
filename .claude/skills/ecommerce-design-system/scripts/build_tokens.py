"""brand.json -> resolved design tokens.

Writes three files into <brand>/out/:
  tokens.css          variables used by the mocked storefront pages
  tokens.shadcn.css   the same decisions in the CommerceBooster UI contract (tokens.md names, oklch),
                      ready to paste over :root and .dark in app/globals.css
  tokens.json         Design Tokens (DTCG) format, for Figma variables or another platform's theme
Only tokens.color.primary is required; everything else has a default or is derived.
"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import color as C

LIGHT = dict(surface='#ffffff', background='#fafafa', muted='#f4f4f5', muted_2='#e4e4e7', border='#e4e4e7', border_2='#d4d4d8',
             foreground='#09090b', foreground_2='#52525b', foreground_3='#a1a1aa', inverse='#09090b',
             positive='#047857', destructive='#dc2626', warning='#b45309', sale='#e11d48')
DARK = dict(surface='#111113', background='#09090b', muted='#1c1c1f', muted_2='#27272a', border='#27272a', border_2='#3f3f46',
            foreground='#fafafa', foreground_2='#a1a1aa', foreground_3='#71717a', inverse='#000000',
            positive='#34d399', destructive='#f87171', warning='#fbbf24', sale='#fb7185')
RADII = {'none': [0, 0, 0, 0, 0], 'md': [4, 6, 8, 12, 6], 'soft': [8, 10, 14, 18, 10], 'pill': [8, 10, 14, 18, 9999]}
RADIUS_KEYS = ['sm', 'md', 'lg', 'xl', 'button']

def lift(colour, surface):
    """Lighten a brand colour for dark mode until it reads on the dark surface and a label reads on it."""
    c = C.reach_contrast(colour, surface, 4.5, lighten=True)
    for _ in range(60):
        if C.contrast(C.readable_on(c), c) >= 4.5: break
        L, Ch, H = C.to_oklch(c); c = C.from_oklch(min(1, L + .01), Ch, H)
    return c

def resolve(brand):
    t = brand.get('tokens', {})
    col = t.get('color', {})
    if 'primary' not in col: raise SystemExit('brand.json: tokens.color.primary is required')
    light = {**LIGHT, **{k: v for k, v in col.items() if k not in ('primary', 'primary_foreground', 'accent')}}
    light['primary'] = col['primary']
    if 'inverse' not in col: light['inverse'] = light['foreground']
    light['primary_foreground'] = col.get('primary_foreground') or C.readable_on(col['primary'])
    light['accent'] = col.get('accent') or col['primary']
    light['accent_foreground'] = C.readable_on(light['accent'])
    d = t.get('dark', {})
    dark = {**DARK, **{k: v for k, v in d.items() if k not in ('primary', 'primary_foreground', 'accent')}}
    # on a dark surface the brand colour is lifted until it works for text and controls
    dark['primary'] = d.get('primary') or lift(col['primary'], dark['surface'])
    dark['primary_foreground'] = d.get('primary_foreground') or C.readable_on(dark['primary'])
    dark['accent'] = d.get('accent') or lift(light['accent'], dark['surface'])
    dark['accent_foreground'] = C.readable_on(dark['accent'])
    for m in (light, dark):
        m['primary_hover'] = C.mix(m['primary'], m['surface'], .86)
        m['primary_soft'] = C.mix(m['primary'], m['surface'], .06)
        m['primary_line'] = C.mix(m['primary'], m['surface'], .22)
    r = t.get('radius', 'md')
    radius = dict(zip(RADIUS_KEYS, RADII[r] if isinstance(r, str) else r))
    f = t.get('font', {})
    body = {'family': 'Inter', 'source': 'google', 'weights': [400, 500, 600, 700], 'fallback': 'system-ui, sans-serif', **f.get('body', {})}
    heading = {**body, **f.get('heading', {})} if f.get('heading') else dict(body)
    h = {'weight': 600, 'tracking': '0', 'case': 'none', **t.get('heading', {})}
    return dict(light=light, dark=dark, radius=radius, radius_name=r if isinstance(r, str) else 'custom',
                font=dict(body=body, heading=heading), heading=h, header=t.get('header', 'light'),
                dark_mode=brand.get('scope', {}).get('dark_mode', True))

def font_links(tok):
    fams = {}
    for f in (tok['font']['body'], tok['font']['heading']):
        if f.get('source', 'google') == 'google':
            fams.setdefault(f['family'], set()).update(f.get('weights', [400, 500, 600, 700]))
    hw = tok['heading']['weight']
    fams.get(tok['font']['heading']['family'], set()).add(hw) if tok['font']['heading'].get('source', 'google') == 'google' else None
    if not fams: return ''
    q = '&'.join('family=' + n.replace(' ', '+') + ':wght@' + ';'.join(str(w) for w in sorted(ws)) for n, ws in fams.items())
    return ('<link rel="preconnect" href="https://fonts.googleapis.com"/>\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>\n'
            f'<link href="https://fonts.googleapis.com/css2?{q}&display=swap" rel="stylesheet"/>')

def stack(f): return f"'{f['family']}', {f.get('fallback', 'system-ui, sans-serif')}"

def storefront_css(tok):
    def block(m):
        return (f"--surface:{m['surface']};--bg:{m['background']};--muted:{m['muted']};--muted-2:{m['muted_2']};--border:{m['border']};--border-2:{m['border_2']};"
                f"--fg:{m['foreground']};--fg-2:{m['foreground_2']};--fg-3:{m['foreground_3']};--inverse:{m['inverse']};"
                f"--primary:{m['primary']};--primary-fg:{m['primary_foreground']};--accent:{m['accent']};--accent-fg:{m['accent_foreground']};"
                f"--color-green:{m['positive']};--positive:{m['positive']};--color-pink:{m['sale']};--destructive:{m['destructive']};--warning:{m['warning']};")
    r = tok['radius']
    out = [":root{" + block(tok['light']) +
           f"--r-sm:{r['sm']}px;--r-md:{r['md']}px;--r-lg:{r['lg']}px;--r-xl:{r['xl']}px;--r-btn:{r['button']}px;"
           f"--font-sans:{stack(tok['font']['body'])};--font-heading:{stack(tok['font']['heading'])};"
           f"--heading-weight:{tok['heading']['weight']};--heading-tracking:{tok['heading']['tracking']};--heading-case:{tok['heading']['case']}" + "}"]
    out.append(":root.dark{" + block(tok['dark']) + "}")
    out.append(":root.dark:not([data-accent]){--primary:%s;--primary-fg:%s}" % (tok['dark']['primary'], tok['dark']['primary_foreground']))
    return '\n'.join(out) + '\n'

def shadcn_css(tok):
    o = C.oklch_css
    def block(m):
        pairs = [('background', m['surface']), ('foreground', m['foreground']), ('card', m['surface']), ('card-foreground', m['foreground']),
                 ('popover', m['surface']), ('popover-foreground', m['foreground']), ('primary', m['primary']), ('primary-foreground', m['primary_foreground']),
                 ('secondary', m['muted']), ('secondary-foreground', m['foreground']), ('muted', m['muted']), ('muted-foreground', m['foreground_2']),
                 ('accent', m['muted']), ('accent-foreground', m['foreground']), ('destructive', m['destructive']), ('destructive-foreground', C.readable_on(m['destructive'])),
                 ('border', m['border']), ('input', m['border_2']), ('ring', m['primary']),
                 ('chart-1', m['primary']), ('chart-2', m['accent']), ('chart-3', m['positive']), ('chart-4', m['sale']), ('chart-5', m['foreground_2']),
                 ('sidebar', m['background']), ('sidebar-foreground', m['foreground']), ('sidebar-primary', m['primary']), ('sidebar-primary-foreground', m['primary_foreground']),
                 ('sidebar-accent', m['muted']), ('sidebar-accent-foreground', m['foreground']), ('sidebar-border', m['border']), ('sidebar-ring', m['primary'])]
        return ''.join(f"  --{k}: {o(v)};\n" for k, v in pairs)
    fonts = (f"  --font-sans: {stack(tok['font']['body'])};\n  --font-serif: {stack(tok['font']['heading'])};\n"
             f"  --font-mono: ui-monospace, SFMono-Regular, Menlo, monospace;\n  --radius: {tok['radius']['lg'] / 16:g}rem;\n")
    return ("/* Generated from brand.json. Paste over the :root and .dark blocks in app/globals.css (names follow tokens.md). */\n"
            ":root {\n" + block(tok['light']) + fonts + "}\n\n.dark {\n" + block(tok['dark']) + "}\n")

def dtcg(tok, brand):
    def colours(m): return {k: {'$type': 'color', '$value': v} for k, v in m.items()}
    return {'$description': f"Design tokens for {brand['brand']['name']}, generated from brand.json",
            'color': {'light': colours(tok['light']), 'dark': colours(tok['dark'])},
            'radius': {k: {'$type': 'dimension', '$value': f'{v}px'} for k, v in tok['radius'].items()},
            'font': {'body': {'$type': 'fontFamily', '$value': tok['font']['body']['family']},
                     'heading': {'$type': 'fontFamily', '$value': tok['font']['heading']['family']},
                     'headingWeight': {'$type': 'fontWeight', '$value': tok['heading']['weight']}}}

def main(brand_dir):
    brand_dir = pathlib.Path(brand_dir)
    brand = json.loads((brand_dir / 'brand.json').read_text())
    tok = resolve(brand)
    out = brand_dir / 'out'; out.mkdir(exist_ok=True)
    (out / 'tokens.css').write_text(storefront_css(tok))
    (out / 'tokens.shadcn.css').write_text(shadcn_css(tok))
    (out / 'tokens.json').write_text(json.dumps(dtcg(tok, brand), indent=2))
    print('tokens: tokens.css, tokens.shadcn.css, tokens.json')
    return tok

if __name__ == '__main__':
    main(sys.argv[1])
