"""Checks a generated brand against the brief. Exit code 1 if any check fails.

  brief        the five blocking answers are present; every assumption and open question is listed
  contrast     WCAG contrast for every text and control pairing, light and dark
  storefront   no template sentinel, no template currency, template sample words counted
  rendered     (needs Playwright) every page in scope renders without script errors, shows no template
               sample content, and contains every component in references/coverage.json
Writes out/verify.md and out/coverage.md.
"""
import json, re, sys, pathlib, asyncio
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import color as C
import build_tokens as T
from build_storefront import TPL_WORDS

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOCKERS = [('brand.name', 'Brand name'), ('tokens.color.primary', 'Brand guidelines or a URL (at least the primary colour)'), ('technology.platform', 'eCommerce platform'),
            ('business.model', 'B2C, B2B or both'), ('business.market.country', 'Primary market')]

def get(d, path):
    for k in path.split('.'):
        d = d.get(k) if isinstance(d, dict) else None
    return d

def contrast_checks(tok):
    rows = []
    for mode in (['light', 'dark'] if tok['dark_mode'] else ['light']):
        m = tok[mode]
        pairs = [('Body text on surface', m['foreground'], m['surface'], 4.5, 'fail'), ('Body text on page background', m['foreground'], m['background'], 4.5, 'fail'),
                 ('Secondary text on surface', m['foreground_2'], m['surface'], 4.5, 'fail'), ('Secondary text on muted', m['foreground_2'], m['muted'], 4.5, 'fail'),
                 ('Button label on primary', m['primary_foreground'], m['primary'], 4.5, 'fail'), ('Primary as a control on surface', m['primary'], m['surface'], 3, 'fail'),
                 ('Primary as link text on surface', m['primary'], m['surface'], 4.5, 'warn'), ('Accent label on surface', m['accent'], m['surface'], 4.5, 'warn'),
                 ('Sale price on surface', m['sale'], m['surface'], 4.5, 'warn'), ('Success text on surface', m['positive'], m['surface'], 4.5, 'warn'),
                 ('Error text on surface', m['destructive'], m['surface'], 4.5, 'warn'), ('Placeholder text on surface', m['foreground_3'], m['surface'], 3, 'warn'),
                 ('Input border on surface', m['border_2'], m['surface'], 3, 'note')]
        for name, a, b, need, level in pairs:
            r = C.contrast(a, b)
            rows.append(dict(mode=mode, name=name, a=a, b=b, ratio=r, need=need, ok=r >= need, level=level))
    return rows

async def rendered(brand_dir, B, cov, left_pat):
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        return None
    res = {}
    slug = ''.join(c for c in B['meta']['slug'].lower() if c.isalnum())[:12] or 'brand'
    async with async_playwright() as pw:
        try: b = await pw.chromium.launch()
        except Exception: return None
        ctx = await b.new_context(viewport={'width': 1440, 'height': 900})
        await ctx.add_init_script(f"try{{localStorage.removeItem('cb{slug}_theme')}}catch(e){{}}")
        pg = await ctx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        for name in B['scope']['pages']:
            if name not in cov: res[name] = dict(missing_page=True); continue
            target = cov[name].get('via', name); errs.clear()
            await pg.goto((brand_dir / 'out' / 'storefront.html').as_uri() + '#' + target); await pg.reload(); await pg.wait_for_timeout(700)
            counts = await pg.evaluate("""([id, sels]) => { const el = document.getElementById('page-' + id); const vis = e => e.offsetParent !== null || getComputedStyle(e).position === 'fixed' || getComputedStyle(e).position === 'sticky';
                return Object.fromEntries(Object.entries(sels).map(([k, s]) => [k, [...el.querySelectorAll(s)].filter(vis).length])); }""", [target, cov[name]['components']])
            text = await pg.evaluate("id => document.getElementById('page-' + id).innerText", target)
            res[name] = dict(counts=counts, errors=list(errs), leftovers=sorted(set(x.lower() for x in re.findall(left_pat, text, flags=re.I))))
        await b.close()
    return res

def main(brand_dir):
    brand_dir = pathlib.Path(brand_dir).resolve()
    B = json.loads((brand_dir / 'brand.json').read_text())
    tok = T.resolve(B)
    cov = {k: v for k, v in json.loads((ROOT / 'references' / 'coverage.json').read_text()).items() if not k.startswith('_')}
    fails, warns, notes, L = [], [], [], []
    L += [f"# Verification: {B['brand']['name']}", '']

    L += ['## Brief', '']
    for path, label in BLOCKERS:
        v = get(B, path)
        if not v or str(v).lower() in ('tbd', 'unknown', 'not decided'): fails.append(f'Brief blocker missing: {label} ({path})')
    prov = B.get('provenance', {})
    assumed = [(k, v) for k, v in prov.get('fields', {}).items() if v.get('status') == 'assumed']
    L += [f"- Default status of values not listed below: **{prov.get('default', 'assumed')}**",
          f"- Supplied: {sum(1 for v in prov.get('fields', {}).values() if v.get('status') == 'supplied')} · derived: {sum(1 for v in prov.get('fields', {}).values() if v.get('status') == 'derived')} · assumed: {len(assumed)}", '']
    if assumed: L += ['Assumptions to confirm with the client:', ''] + [f"- `{k}`: {v.get('note', '')}" for k, v in assumed] + ['']
    if prov.get('open_questions'): L += ['Open questions:', ''] + [f'- {q}' for q in prov['open_questions']] + ['']

    L += ['## Contrast', '', '| Mode | Pairing | Colours | Ratio | Needs | Result |', '|---|---|---|---|---|---|']
    for r in contrast_checks(tok):
        res = 'pass' if r['ok'] else r['level']
        if not r['ok']: {'fail': fails, 'warn': warns, 'note': notes}[r['level']].append(f"Contrast, {r['mode']}: {r['name']} is {r['ratio']:.2f}, needs {r['need']}")
        L.append(f"| {r['mode']} | {r['name']} | `{r['a']}` on `{r['b']}` | {r['ratio']:.2f} | {r['need']} | {res} |")
    L.append('')

    L += ['## Storefront', '']
    sf = brand_dir / 'out' / 'storefront.html'
    code = B['business']['market']['currency']['code']
    left_pat = TPL_WORDS + ('' if code == 'EUR' else r'|€\s?\d')
    if not sf.exists(): fails.append('out/storefront.html is missing: run build_storefront.py')
    else:
        s = sf.read_text()
        if 'zzslot' in s or '@@CAT' in s: fails.append('Unresolved template sentinel in storefront.html')
        static = re.findall(left_pat, s, flags=re.I)
        L.append(f'- Template sample words left in the file: {len(static)} (component gallery previews and inactive code; the rendered check below decides whether any are visible on a page in scope)')
        payments = B.get('technology', {}).get('payments') or []
        if payments: notes.append('Payment methods in the brief (' + ', '.join(payments) + ') are not drawn: the template checkout shows Apple Pay, Google Pay, PayPal and card')
        if not B['brand'].get('logo', {}).get('svg'): notes.append('No logo file supplied: a typed wordmark is shown')
        if not any(p.get('image') for p in B['store']['products']): notes.append('No product images supplied: placeholders are shown')
        R = asyncio.run(rendered(brand_dir, B, cov, left_pat))
        C_ = ['# Coverage: pages by components', '', f"Brand: {B['brand']['name']}. A cell is the number of visible instances on the rendered page.", '']
        if R is None:
            warns.append('Rendered check skipped: Playwright with Chromium is not installed, so page rendering, visible leftovers and coverage were not checked')
            L.append('- Rendered check: skipped (Playwright not available)')
            C_.append('Not checked: Playwright is not installed.')
        else:
            for name, r in R.items():
                if r.get('missing_page'): fails.append(f'Page in scope but not in the mock template: {name}'); continue
                for e in r['errors']: fails.append(f'Script error on {name}: {e}')
                if r['leftovers']: fails.append(f"Template sample content visible on {name}: {', '.join(r['leftovers'])}")
                C_ += [f"## {cov[name]['title']}", '', '| Component | Instances | Result |', '|---|---|---|']
                for comp, n in r['counts'].items():
                    C_.append(f"| {comp} | {n} | {'pass' if n else 'MISSING'} |")
                    if not n: fails.append(f'Coverage: {name} is missing "{comp}"')
                C_.append('')
            cells = sum(len(r.get('counts', {})) for r in R.values())
            L.append(f'- Rendered check: {len(R)} pages, {cells} component cells, see coverage.md')
        (brand_dir / 'out' / 'coverage.md').write_text('\n'.join(C_) + '\n')
    L.append('')

    L += ['## Result', '', f'**{len(fails)} failed, {len(warns)} warnings, {len(notes)} notes**', '']
    for title, items in [('Failed', fails), ('Warnings', warns), ('Notes', notes)]:
        if items: L += [f'### {title}', ''] + [f'- {x}' for x in items] + ['']
    (brand_dir / 'out').mkdir(exist_ok=True)
    (brand_dir / 'out' / 'verify.md').write_text('\n'.join(L) + '\n')
    print(f'verify: {len(fails)} failed, {len(warns)} warnings, {len(notes)} notes -> out/verify.md')
    for x in fails: print('  FAIL', x)
    for x in warns: print('  warn', x)
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
