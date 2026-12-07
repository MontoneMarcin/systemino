"""brand.json + templates/storefront.html -> <brand>/out/storefront.html

The template is the CommerceBooster UI storefront demo. Every colour and corner in it already resolves to
theme tokens, and the catalogue, copy and locale live in named data blocks. This script replaces those blocks
with the brand's data. It never patches by guesswork: every anchor is asserted, so a template change fails loudly.

Template limits (v1): exactly 5 top-level categories and at least 15 products (the first 15 fill the template's slots).
"""
import json, re, sys, pathlib, base64, html
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import color as C
import build_tokens as T

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLOTS = ['headphones', 'watch', 'speaker', 'charger', 'lamp', 'bulbs', 'pendant', 'candle', 'throw', 'vase', 'table', 'armchair', 'mugs', 'kettle', 'pan']
TPL_CATS = ['Electronics', 'Lighting', 'Home Decor', 'Furniture', 'Kitchen']
TPL_WORDS = r'headphone|speaker|charger|\blamp\b|bulb|pendant|candle|armchair|kettle|skillet|\bmugs?\b|\bvase\b|furniture|kitchenware|home decor|Auralis|Lumen|Nordhem|Formwerk|Hearth\b|Voltix|Brew\b|Pulse\b|Stockholm|Storgatan|Sveavägen|Sweden|Svenska|John Doe|kr SEK'

def norm(s):
    """Template category names and product ids become sentinels first, so brand data can never collide with them."""
    for i, a in enumerate(SLOTS):
        s = re.sub(r"(?<=['\"])" + a + r"(?=['\"])", f'zzslot{i}zz', s)
        s = re.sub(r'\b(BY_ID|ART|PHOTOS)\.' + a + r'\b', rf'\1.zzslot{i}zz', s)
    for i, a in enumerate(TPL_CATS):
        s = re.sub(r'(?<![\w-])' + a + r'(?![\w-])', f'@@CAT{i}@@', s)
    return s

class Doc:
    def __init__(self, s): self.s = norm(s)
    def one(self, a, b, count=1):
        a = norm(a)
        if a not in self.s: raise SystemExit('template anchor missing: ' + a[:90])
        self.s = self.s.replace(a, b) if count == 0 else self.s.replace(a, b, count)
    def maybe(self, a, b):
        a = norm(a)
        if a in self.s: self.s = self.s.replace(a, b)
    def block(self, start, end, new):
        i = self.s.index(start); j = self.s.index(end, i) + len(end); self.s = self.s[:i] + new + self.s[j:]
    def sub(self, pat, rep, count=0, flags=0, expect=None):
        self.s, n = re.subn(pat, rep, self.s, count=count, flags=flags)
        if expect is not None and n != expect: raise SystemExit(f'template pattern matched {n} times, expected {expect}: {pat[:80]}')
        return n

J = lambda v: json.dumps(v, ensure_ascii=False)

def money_fmt(cur):
    sym = cur['symbol']
    def f(v, decimals=None):
        dec = decimals if decimals is not None else (0 if float(v) == int(v) else 2)
        n = f'{v:,.{dec}f}'
        return f'{sym}{n}' if cur.get('position', 'before') == 'before' else f'{n} {sym}'
    return f

def placeholder_art(tint):
    ink = C.mix(tint, '#000000', .78); line = C.mix(tint, '#000000', .66)
    return (f'<path d="M110 150l90-44 90 44v110l-90 44-90-44z" fill="{ink}"/>'
            f'<path d="M110 150l90 44 90-44M200 194v110" stroke="{line}" stroke-width="6" fill="none"/>')

def image_src(brand_dir, ref):
    """A product or hero image: an https URL is used as is; a local file is embedded so the page stays one file."""
    if not ref: return None
    if re.match(r'https?://', ref): return ref
    p = brand_dir / ref
    if not p.exists(): raise SystemExit(f'image not found: {p}')
    mime = {'.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp'}[p.suffix.lower()]
    return f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode()

def build(brand_dir):
    brand_dir = pathlib.Path(brand_dir)
    B = json.loads((brand_dir / 'brand.json').read_text())
    tok = T.resolve(B)
    st, mk, br = B['store'], B['business']['market'], B['brand']
    cats, prods = st['categories'], st['products']
    if len(cats) != 5: raise SystemExit(f'store.categories: the mock template needs exactly 5 categories, got {len(cats)}')
    if len(prods) < 15: raise SystemExit(f'store.products: the mock template needs at least 15 products, got {len(prods)}')
    ids = [p['id'] for p in prods]
    catnames = [c['name'] for c in cats]
    for name in catnames + [x for c in cats for x in c['subs']]:
        if re.search(r"[\\'\"<>`$]", name): raise SystemExit(f'category names cannot contain quotes, backslashes, angle brackets, backticks or $: {name!r}')
    if len(set(ids)) != len(ids) or not all(re.fullmatch(r'[a-z][a-z0-9]*', i) for i in ids): raise SystemExit('product ids must be unique, lowercase letters and digits')
    clash = set(ids) & set(SLOTS)
    if clash: raise SystemExit(f'product ids clash with template slot names, rename: {sorted(clash)}')
    for p in prods:
        c = next((c for c in cats if c['name'] == p['category']), None)
        if not c or p['sub'] not in c['subs']: raise SystemExit(f"product {p['id']}: category/sub not in store.categories")
    cur = mk['currency']; fmt = money_fmt(cur); scale = mk.get('template_price_scale', 1)
    code = cur['code']; label = f"{cur['symbol']} {code}"
    sc = st['sample_customer']; ship = st['shipping']
    slug = re.sub(r'[^a-z0-9]', '', B['meta']['slug'].lower())[:12] or 'brand'
    d = Doc((ROOT / 'templates' / 'storefront.html').read_text())

    # ── 1. catalogue ────────────────────────────────────────────────────────────
    d.block('const CATEGORIES = {', '\n};\n', 'const CATEGORIES = {\n' + '\n'.join(f"  {J(c['name'])}: {{ bg: '{c['tint']}', subs: {J(c['subs'])} }}," for c in cats) + '\n};\n')
    def prod_js(p):
        o = dict(id=p['id'], title=p['title'], brand=p['brand'], cat=p['category'], sub=p['sub'], price=p['price'])
        if p.get('old_price'): o['old'] = p['old_price']
        o.update(rating=p['rating'], reviews=p['reviews'], stock=p['stock'])
        if p.get('badge'): o['badge'] = p['badge']
        o.update(sku=p['sku'], desc=p['description'], bullets=p['bullets'], specs=p['specs'], variants=p['variants'])
        if p.get('variant_prices'): o['vprice'] = p['variant_prices']
        return '  ' + J(o) + ','
    d.block('const CATALOG = [', '\n];\n', 'const CATALOG = [\n' + '\n'.join(prod_js(p) for p in prods) + '\n];\n')
    photos = {p['id']: image_src(brand_dir, p.get('image')) for p in prods if p.get('image')}
    hero_img = image_src(brand_dir, st['hero'].get('image'))
    if hero_img: photos['scene'] = hero_img
    d.block('const PHOTOS = {', '};\n', 'const PHOTOS = ' + J(photos) + ';\n')
    d.one("const photoURL = (id, w, h) => `https://images.unsplash.com/${PHOTOS[id]}?auto=format&fit=crop&w=${w}&h=${h}&q=70`;", "const photoURL = id => PHOTOS[id] || '';")
    # illustrations: one neutral placeholder per product, tinted by its category (shown whenever no photo is supplied)
    i0 = d.s.index('const ART = {'); i1 = d.s.index('function illustration(')
    art = {p['id']: placeholder_art(next(c['tint'] for c in cats if c['name'] == p['category'])) for p in prods}
    d.s = d.s[:i0] + 'const ART = ' + J(art) + ';\n' + d.s[i1:]
    d.one("const inner = (id === 'pan' ? ART.pan.replace('#f7ebe5', bg) : ART[p.id]);", "const inner = ART[p.id];")
    i0 = d.s.index('function sceneIllustration() {'); i1 = d.s.index('const STAR = ')
    hero_tint = cats[0]['tint']
    d.s = (d.s[:i0] + "function sceneIllustration() {\n  return `<svg class=\"art\" viewBox=\"0 0 720 400\" preserveAspectRatio=\"xMidYMax slice\" role=\"img\" aria-label=" + J(st['hero'].get('image_alt', br['name'])).replace('`', '') +
           f" fill=\"none\" style=\"width:100%;height:100%;display:block\"><rect width=\"720\" height=\"400\" fill=\"{hero_tint}\"/><rect y=\"318\" width=\"720\" height=\"82\" fill=\"{C.mix(hero_tint, '#000000', .93)}\"/>" +
           "<g transform=\"translate(250 60) scale(.62)\">${ART[CATALOG[0].id]}</g><g transform=\"translate(420 150) scale(.42)\">${ART[CATALOG[1].id]}</g><g transform=\"translate(140 170) scale(.38)\">${ART[CATALOG[2].id]}</g></svg>`;\n}\n" + d.s[i1:])
    d.sub(r'alt="Armchair with a cushion beside a floor lamp"', 'alt=' + J(st['hero'].get('image_alt', br['name'])).replace('\\', ''))
    if not hero_img: d.one("function artScene() {\n  return `<span class=\"pic\">${sceneIllustration()}<img", "function artScene() {\n  return sceneIllustration();\n  return `<span class=\"pic\">${sceneIllustration()}<img")

    # the mobile menu lists sub-categories as static markup
    subs_iter = iter(cats)
    def mob(m):
        c = next(subs_iter)
        return '<div class="sf-mob-sub">\n' + ''.join(f'      <a class="sf-mob-sublink" onclick="closeSfMenu()">{html.escape(x)}</a>\n' for x in c['subs']) + '    </div>'
    d.sub(r'<div class="sf-mob-sub">.*?</div>', mob, flags=re.S, expect=5)
    d.sub(r"const PROMO = \(window\.CBX_CFG && window\.CBX_CFG\.megaPromo\) \|\| \{.*?\n  \};", 'const PROMO = (window.CBX_CFG && window.CBX_CFG.megaPromo) || {};', flags=re.S, expect=1)
    d.sub(r'// A room scene for the home banner:[^\n]*', '// Home banner placeholder, shown until a hero image is supplied', expect=1)
    # sample product names used in component previews follow the brand catalogue too
    tpl_titles = re.findall(r"\{ id: '(\w+)', title: '([^']+)'", (ROOT / 'templates' / 'storefront.html').read_text())
    short = {'headphones': ['Noise Cancelling Wireless Headphones Pro', 'Auralis Headphones Pro'], 'speaker': ['Auralis Go Speaker'], 'watch': ['Pulse Active 2']}
    for sid, title in tpl_titles:
        if sid in SLOTS:
            new = prods[SLOTS.index(sid)]['title']
            for t in [title] + short.get(sid, []): d.s = d.s.replace(t, html.escape(new, quote=True))

    # ── 2. market: currency, country, tax, delivery ─────────────────────────────
    others = mk.get('other_currencies', [])
    def cur_js(c, rate): return f"{J(c['symbol'] + ' ' + c['code'])}: {{ sym: {J((c['symbol'] if c.get('position', 'before') == 'before' else ' ' + c['symbol']))}, rate: {rate}, pre: {'true' if c.get('position', 'before') == 'before' else 'false'} }}"
    d.one("const CURRENCIES = { '€ EUR': { sym: '€', rate: 1, pre: true }, '$ USD': { sym: '$', rate: 1.08, pre: true }, 'kr SEK': { sym: ' kr', rate: 11.3, pre: false } };",
          'const CURRENCIES = { ' + ', '.join([cur_js(cur, 1)] + [cur_js(o, o['rate']) for o in others]) + ' };')
    d.sub(r"CURRENCIES\['€ EUR'\]", 'CURRENCIES[' + J(label) + ']')
    opts = [label] + [o['symbol'] + ' ' + o['code'] for o in others]
    d.one("Currency: { value: '€ EUR', options: ['€ EUR', '$ USD', 'kr SEK']", f"Currency: {{ value: {J(label)}, options: {J(opts)}")
    d.maybe("TOPBAR.Currency = { value: '€ EUR'", f"TOPBAR.Currency = {{ value: {J(label)}")
    d.sub(r'prices stay in EUR', f'prices stay in {code}'); d.sub(r'catalogue prices are stored in EUR', f'catalogue prices are stored in {code}')
    d.sub(r"Country: \{ value: 'Sweden', options: \[[^\]]*\] \}", f"Country: {{ value: {J(mk['country'])}, options: {J(mk.get('countries', [mk['country']]))} }}", expect=1)
    d.sub(r"Language: \{ value: 'English', options: \[[^\]]*\]", f"Language: {{ value: {J(mk.get('language', 'English'))}, options: {J(mk.get('languages', [mk.get('language', 'English')]))}", expect=1)
    d.sub(r'Language: Svenska', 'Language: ' + mk.get('language', 'English'))
    d.sub(r'Country: Sweden', 'Country: ' + mk['country']); d.sub(r'Currency: [€$]', 'Currency: ' + cur['symbol'])
    d.sub(r'<select data-f="country">.*?</select>', '<select data-f="country">' + ''.join(f'<option>{html.escape(c)}</option>' for c in mk.get('countries', [mk['country']])) + '</select>', flags=re.S, expect=1)
    d.one('const TAX_RATE = 0, FREE_SHIP_FROM = 50, SHIP_FEE = 4.99;', f"const TAX_RATE = {0 if mk.get('prices_include_vat', True) else mk.get('vat_rate', 0)}, FREE_SHIP_FROM = {ship['free_from']}, SHIP_FEE = {ship['fee']};")
    d.one("express: { label: 'Express delivery', eta: 'Next working day', fee: 9.9 }", f"express: {{ label: 'Express delivery', eta: 'Next working day', fee: {ship['express_fee']} }}")
    a, b_, c_ = st['price_filter']['steps']
    bk = [f'Under {fmt(a)}', f'{fmt(a)} – {fmt(b_)}', f'{fmt(b_)} – {fmt(c_)}', f'Over {fmt(c_)}']
    d.one("const priceBucket = p => p.price < 25 ? 'Under €25' : p.price < 50 ? '€25 – €50' : p.price < 100 ? '€50 – €100' : 'Over €100';",
          f"const priceBucket = p => p.price < {a} ? {J(bk[0])} : p.price < {b_} ? {J(bk[1])} : p.price < {c_} ? {J(bk[2])} : {J(bk[3])};")
    for old, new in zip(['Under €25', '€25 – €50', '€50 – €100', 'Over €100'], bk): d.sub(re.escape(old), new)
    d.sub('€25–€50', f'{fmt(a)}–{fmt(b_)}')
    pf = st['price_filter']
    d.one('const PRICE_MAX = 400;', f"const PRICE_MAX = {pf['max']};")
    d.one('id="price-max" min="20" max="${PRICE_MAX}" step="10"', f'id="price-max" min="{pf["step"]}" max="${{PRICE_MAX}}" step="{pf["step"]}"')
    d.sub(r'over €50\b', 'over ' + fmt(ship['free_from'])); d.sub(r'€4\.99', fmt(ship['fee'], 2)); d.sub(r'€9\.90', fmt(ship['express_fee'], 2))
    d.sub(r'chips: \[`Under €\$\{half\}`', 'chips: [`Under ${money(half)}`')
    # sample amounts left in template copy are converted at the brief's scale, so nothing shows the template currency
    if code != 'EUR':
        def conv(m):
            v = float(m.group(1).replace(',', '')) * scale
            return fmt(v, 2 if '.' in m.group(1) else 0)
        d.sub(r'€(\d[\d,]*(?:\.\d+)?)', conv)

    # ── 3. sample customer and addresses ─────────────────────────────────────────
    d.sub(r"const SAMPLE = \{[^}]*\};", "const SAMPLE = " + J(dict(email=sc['email'], first=sc['first'], last=sc['last'], address=sc['street'], apt=sc.get('apartment', ''), city=sc['city'], state='', zip=sc['postcode'], phone=sc['phone'])) + ';', expect=1)
    full = sc['first'] + ' ' + sc['last']
    for a_, b2 in [('Storgatan 12, lgh 1102', sc['street'] + (', ' + sc['apartment'] if sc.get('apartment') else '')), ('114 51 Stockholm', sc['postcode'] + ' ' + sc['city']),
                   ('Sveavägen 44, floor 3', sc['office'][0]), ('111 34 Stockholm', sc['office'][1]), ('Storgatan 12', sc['street']), ('lgh 1102', sc.get('apartment', '')),
                   ('114 51', sc['postcode']), ('Stockholm', sc['city']), ('+46 70 555 01 99', sc['phone']), ('+46 70 000 00 00', re.sub(r'\d', '0', sc['phone'][4:]).join([sc['phone'][:4], ''])),
                   ('+46 8 555 01 99', sc['support_phone']), ('Sweden', mk['country']), ('John Doe', full), ('john@example.com', sc['email']), ('john.doe@example.com', sc['email'])]:
        d.s = d.s.replace(a_, b2)
    d.sub(r"\bJohn\b", sc['first']); d.sub(r"\bDoe\b", sc['last'])
    d.sub(r"\bJD\b", (sc['first'][0] + sc['last'][0]).upper())

    pk = st.get('pickup', {})
    stores = pk.get('stores') or [[sc['city'] + ' store', sc['office'][0] + ', ' + sc['office'][1], 'Mon–Sat 10:00–19:00']]
    lockers = pk.get('lockers') or [['Parcel locker', sc['postcode'] + ' ' + sc['city'], 'Open 24/7']]
    d.sub(r"const POINTS = PL \? \{.*?\n  \};", lambda m: 'const POINTS = { pickup: ' + J(stores) + ', locker: ' + J(lockers) + ' };', flags=re.S, expect=1)

    # ── 4. copy: home, promos, articles, search, about, assistant ───────────────
    hero = st['hero']
    d.one('<div class="promo-label">New arrivals</div>\n        <h2>New products,<br>new prices</h2>', f'<div class="promo-label">{html.escape(hero["label"])}</div>\n        <h2>{"<br>".join(html.escape(x) for x in hero["title"])}</h2>')
    d.one('Always in front of our clients — discover the latest innovations at unbeatable prices, curated just for you.', html.escape(hero['text']))
    d.one('<button class="btn btn-filled-purple btn-lg">See more →</button>', f'<button class="btn btn-filled-purple btn-lg">{html.escape(hero["cta"])} →</button>')
    P = st['promos']
    tp = [('Limited time', 'Summer Sale', 'Up to 50% off on selected items. Limited time offer!'), ('New', 'New Arrivals', 'Check out our latest collection of products just added to our store.'), ('Clearance', 'Clearance Sale', "Final markdowns on last season's inventory. While supplies last!")]
    for (l0, t0, x0), p in zip(tp, P):
        d.one(f'<div class="promo-label">{l0}</div>\n          <h3>{t0}</h3>\n          <p>{x0}</p>', f'<div class="promo-label">{html.escape(p["label"])}</div>\n          <h3>{html.escape(p["title"])}</h3>\n          <p>{html.escape(p["text"])}</p>')
    A = st['articles']
    ta = [('What color to paint a hall in a block of flats?', 'Matching the right paint is a real challenge. Discover expert tips for choosing the perfect shade for your hallway.'),
          ('How to choose the perfect lighting for your home', 'Lighting can transform any space. Learn the best practices for selecting the right lighting for every room.'),
          ('Top 10 home organization tips for 2026', 'Keep your home tidy and organized with these expert tips that will help you make the most of every space.')]
    for (t0, x0), a_ in zip(ta, A):
        d.one(t0, a_['title'], 0); d.one(x0, a_['excerpt'], 0)
    d.block('const ARTICLES = [', '\n];', 'const ARTICLES = [\n' + '\n'.join(f"  {{ art: {J(a_['related'][0])}, related: {J(a_['related'])}, body: {J(a_['body'])} }}," for a_ in A) + '\n];')
    S = st['search']
    words = sorted({w for p in prods for w in re.findall(r'[a-z]{4,}', (p['sub'] + ' ' + p['title']).lower())} - {'with', 'pack', 'pairs', 'size', 'sizes', 'person', 'piece', 'pieces'})
    d.block('const SEARCH_DATA = {', '\n};', "const SEARCH_DATA = {\n  lastSearched: %s,\n  mostPopular:  %s,\n  producers:    [...new Set(CATALOG.map(p => p.brand))],\n  suggestions:  %s,\n  articles: %s,\n  products: [...CATALOG].sort((a, b) => b.reviews - a.reviews).map(p => ({ title: p.title, price: p.price })),\n};"
            % (J(S['recent']), J(S['popular']), J(S.get('suggestions') or [c_s.lower() for c in cats for c_s in c['subs']]), J([a_['title'] for a_ in A])))
    d.sub(r'placeholder="Search for products\.\.\."', 'placeholder="' + html.escape(S['placeholder']) + '"')
    d.sub(r"lead: 'We sell well-made things for home and work, at fair prices, with delivery you can rely on\.'", 'lead: ' + J(st['about']['lead']), expect=1)
    d.sub(r"'A small, considered range across[^']*'", lambda m: J(st['about']['stock']), expect=1)
    # assistant answers are derived from the catalogue unless the brief supplies its own
    by = lambda key, rev=False: [p['id'] for p in sorted(prods, key=key, reverse=rev)]
    sale = [p['id'] for p in prods if p.get('old_price')][:3] or by(lambda p: p['price'])[:3]
    new = ([p['id'] for p in prods if p.get('badge') == 'New'] + by(lambda p: p['reviews']))[:3]
    best = by(lambda p: p['reviews'], True)[:3]; cheap = by(lambda p: p['price'])[:3]
    asst = st.get('assistant', {})
    CK = '⚡ Checkout my cart'
    def ai(key, text, pids, chips):
        m = re.search(r"\n  " + key + r":\s*\{ text: .*?\},\n", d.s)
        if not m: raise SystemExit('template anchor missing: AI_RESPONSES.' + key)
        d.s = d.s.replace(m.group(0), "\n  " + key + ": { text: " + J(text) + ", products: aiIx(" + ','.join("'" + i + "'" for i in pids) + "), chips: " + J(chips) + " },\n")
    g = asst.get('gift', {}); pr = asst.get('project', {})
    ai('gift', g.get('text', 'Three well-reviewed presents:'), g.get('products', best), [f'Under {fmt(a)}', catnames[0], catnames[-1], CK])
    ai('budget', f'Here are useful things for under {fmt(a)}:', cheap, [f'Under {fmt(a)}', 'Best rated', CK])
    ai('bestseller', 'These are our best sellers right now, based on purchases and ratings:', best, ['This week only', 'By category', CK])
    ai('new', 'New this week. These have just arrived:', new, [catnames[0], catnames[1], CK])
    ai('sale', 'These are reduced right now:', sale, ['Biggest savings', f'Under {fmt(b_)}', CK])
    ai('home', pr.get('text', 'A good place to start:'), pr.get('products', ids[:3]), [catnames[2], 'How do I choose?', CK])
    ai('compare', 'Here are three popular options side by side:', asst.get('compare', ids[:3]), ['See full details', 'Filter by price', CK])
    ai('default', 'I found some products that match what you are looking for. Here are my top picks:', best[:1] + new[:1] + sale[:1], ['Refine results', 'Similar items', CK])
    pj = {'title': 'Help me choose', 'subtitle': 'A good place to start', 'prompt': 'Help me choose where to start', 'keywords': ['start', 'choose'], **pr}
    d.one("aiQuickTopic('Recommend something for a home office setup')", 'aiQuickTopic(' + J(pj['prompt']).replace('"', "'") + ')')
    d.one('Home &amp; office\n', html.escape(pj['title']) + '\n')
    d.one("if (q.includes('home') || q.includes('office') || q.includes('desk') || q.includes('setup')) return AI_RESPONSES.home;", 'if (' + J([k.lower() for k in pj['keywords']]) + '.some(k => q.includes(k))) return AI_RESPONSES.home;')
    d.sub(r"\n    general: \[\['gift'.*?\]\],\n", lambda m: "\n    general: " + J([['gift', 'Find a gift', 'Something well reviewed', 'I need a gift for a friend'], ['tag', 'See what is on sale', 'The biggest discounts this week', 'What is on sale this week?'],
          ['desk', pj['title'], pj['subtitle'], pj['prompt']], ['scale', 'Compare a few options', 'Side by side, with prices', 'Compare three options side by side']]) + ",\n", flags=re.S, expect=1)
    terms = asst.get('terms')
    if not terms:
        terms = []
        for c in cats:
            for s_ in c['subs']:
                hit = [p['id'] for p in prods if p['sub'] == s_]
                if hit: terms.append(['|'.join(re.escape(w) for w in re.findall(r'[a-z]{4,}', s_.lower())) or re.escape(s_.lower()), hit])
            terms.append([re.escape(c['name'].lower()), [p['id'] for p in prods if p['category'] == c['name']][:4]])
        terms.append(['gift|present|birthday', g.get('products', best)])
    d.block('const AI_TERMS = [', '\n];', 'const AI_TERMS = [\n' + '\n'.join(f"  [/{t}/, {J(i)}]," for t, i in terms if t) + '\n];')

    # ── 5. identity: title, logo, notice, storage keys, add-on config ───────────
    d.sub(r'<title>.*?</title>', f"<title>{html.escape(br['name'])}: storefront design concept</title>", count=1, expect=1)
    logo = br.get('logo', {})
    if logo.get('svg'):
        svg = (brand_dir / logo['svg']).read_text()
        svg = re.sub(r'<\?xml.*?\?>|<!DOCTYPE.*?>', '', svg, flags=re.S).strip()
        mark = re.sub(r'<svg', '<svg class="brand-logo" role="img" aria-label="' + html.escape(br['name']) + '"', svg, count=1)
    else:
        ws = logo.get('wordmark_style', {})
        mark = f'<span class="brand-wm" style="letter-spacing:{ws.get("tracking", "0")};font-weight:{ws.get("weight", 700)}">{html.escape(logo.get("wordmark") or br["name"])}</span>'
    parts = re.split(r'(<svg style="height:\d+px;width:auto;display:block" viewBox="0 0 227 38".*?</svg>)', d.s, flags=re.S)
    if len(parts) != 21: raise SystemExit(f'template logo count changed: {(len(parts) - 1) // 2}')
    d.s = ''.join(p if i % 2 == 0 or i == 1 else mark for i, p in enumerate(parts))   # the first one is the kit credit in the preview sidebar, it stays
    d.one('<div class="sidebar-demo-tag">UI Preview</div>', '<div class="sidebar-demo-tag">Design concept</div>')
    status = 'sample data' if B.get('provenance', {}).get('default') == 'sample' else 'sample data unless marked as supplied'
    d.sub(r"You're exploring a <strong([^>]*)>demo preview</strong> of the commercebooster ui\. Some interactions and actions are illustrative\.",
          lambda m: f"A <strong{m.group(1)}>storefront design concept for {html.escape(br['name'])}</strong>, generated from the approved brief with the commercebooster ui. Products, prices and reviews are {status}.", expect=1)
    d.one('<div class="sidebar-credit">Product photos from <a href="https://unsplash.com" target="_blank" rel="noopener">Unsplash</a>.</div>',
          '<div class="sidebar-credit">' + ('Images supplied with the brief.' if photos else 'No product photos were supplied, so placeholders are shown.') + '</div>')
    d.sub(r"(localStorage\.(?:get|set|remove)Item\(')cb_", r"\1cb" + slug + '_')
    d.one("const THEME_DEFAULT = { accent: '', radius: 'md', mode: 'light' };", f"const THEME_DEFAULT = {{ accent: '', radius: 'brand', mode: 'light' }};")
    r = tok['radius']
    d.one("const RADII = { none:", "const RADII = { brand: " + J([f"{r[k]}px" for k in T.RADIUS_KEYS]) + ", none:")
    d.one("const ACCENTS = { '': '#18181b',", f"const ACCENTS = {{ '': '{tok['light']['primary']}',")
    d.one('<button data-v="md">Default</button>', '<button data-v="brand">Brand</button>')
    d.one("root.classList.toggle('r-pill', t.radius === 'pill');", f"root.classList.toggle('r-pill', t.radius === 'pill'{' || t.radius === ' + J('brand') if r['button'] >= 999 else ''});")
    tiers = [[x if x is not None else 'Infinity' for x in t_] for t_ in st.get('trade_tiers', [[1, 9, 0], [10, 49, 8], [50, 99, 17], [100, None, 25]])]
    mega = {c['name']: [next(p['id'] for p in prods if p['category'] == c['name']), c['subs'][0], c.get('promo', 'Explore ' + c['subs'][0]), c['name'], c['subs'][0]] for c in cats}
    cfg = ("{demo:'general',switcher:false,leadDays:%d,vat:%s,tiers:%s,megaPromo:%s}" % (ship.get('lead_days', 2), mk.get('vat_rate', 0), json.dumps(tiers).replace('"Infinity"', 'Infinity'), J(mega)))
    d.sub(r'<script>window\.CBX_CFG=\{.*?\};</script>', lambda m: '<script>window.CBX_CFG=' + cfg + ';</script>', expect=1)
    d.sub(r"const VOL_TIERS = \[.*?\];", 'const VOL_TIERS = ' + json.dumps(tiers).replace('"Infinity"', 'Infinity') + ';', count=1, expect=1)

    # ── 6. theme: fonts and tokens ───────────────────────────────────────────────
    d.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com"/>\s*<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin/>\s*<link href="https://fonts\.googleapis\.com/css2\?family=Inter[^"]*" rel="stylesheet"/>', lambda m: T.font_links(tok), expect=1)
    d.sub(r"'Inter'(?:\s*,\s*sans-serif)?", 'var(--font-sans)')
    nav = {'light': '', 'dark-nav': 'var(--inverse)', 'brand-nav': 'var(--primary)'}.get(tok['header'], '')
    nav_fg = {'dark-nav': '#ffffff', 'brand-nav': 'var(--primary-fg)'}.get(tok['header'], '')
    css = ['<style id="brand-css">', '/* generated from brand.json: tokens first, then the few component decisions the brief made */', T.storefront_css(tok),
           'body,button,input,select,textarea{font-family:var(--font-sans)}',
           '.heading-xl,.heading-lg,.heading-md,.heading-sm,.promo-banner-lg h2,.promo-card h3,.section-title,h1,h2,h3{font-family:var(--font-heading);font-weight:var(--heading-weight);letter-spacing:var(--heading-tracking);text-transform:var(--heading-case)}',
           '.brand-wm{font-family:var(--font-heading);font-size:20px;line-height:1;color:var(--fg);white-space:nowrap}',
           '.logo-area>svg.brand-logo,.brand-logo{height:26px;width:auto;display:block;color:var(--fg)}',
           '@media(max-width:900px){.topnav-main .logo-area{max-width:none!important;overflow:visible!important;margin-left:44px}.brand-wm{font-size:16px}}',
           '.pcard-badge.badge-pink,.badge-sale{background:var(--color-pink)}',
           '.promo-label{color:var(--accent)}:root.dark .promo-label{color:var(--accent)}']
    if nav:
        css += [f'.topnav-cat{{background:{nav}!important;border-color:{nav}!important}}',
                f'.topnav-cat-left a,.topnav-cat-right,.topnav-cat-right a{{color:color-mix(in srgb,{nav_fg} 82%,{nav})!important}}',
                f'.topnav-cat-left a:hover,.topnav-cat-left a.active{{color:{nav_fg}!important;border-bottom-color:{nav_fg}!important}}',
                f'.topnav-cat-left a svg,.topnav-cat-right svg{{stroke:color-mix(in srgb,{nav_fg} 70%,{nav})!important}}']
    if not tok['dark_mode']: css.append('.theme-box>div:nth-child(3){display:none}')
    css.append('</style>')
    d.one('</head>', '\n'.join(css) + '\n</head>')

    # sentinels -> brand ids and category names
    for i, b in enumerate(ids[:15]): d.s = d.s.replace(f'zzslot{i}zz', b)
    for i, b in enumerate(catnames): d.s = d.s.replace(f'@@CAT{i}@@', b)
    if 'zzslot' in d.s or '@@CAT' in d.s: raise SystemExit('unresolved template sentinel')
    out = brand_dir / 'out'; out.mkdir(exist_ok=True)
    (out / 'storefront.html').write_text(d.s)
    left = sorted(set(x.lower() for x in re.findall(TPL_WORDS + ('' if code == 'EUR' else '|€\\d'), d.s, flags=re.I)))
    print(f'storefront: storefront.html ({len(d.s) // 1024} KB); kit sample words still in the file: {len(left)} (verify.py checks none are visible on a page in scope)')
    return left

if __name__ == '__main__':
    build(sys.argv[1])
