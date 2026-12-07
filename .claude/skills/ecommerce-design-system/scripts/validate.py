"""Checks that brand.json has every field the generators need, with the right shape. Run before building."""
import json, sys, re, pathlib

REQ = ['meta.slug', 'brand.name', 'business.model', 'business.market.country', 'business.market.currency.code', 'business.market.currency.symbol',
       'technology.platform', 'tokens.color.primary', 'scope.pages', 'store.categories', 'store.products', 'store.hero.label', 'store.hero.title',
       'store.hero.text', 'store.hero.cta', 'store.promos', 'store.articles', 'store.search.placeholder', 'store.search.recent', 'store.search.popular',
       'store.about.lead', 'store.about.stock', 'store.shipping.free_from', 'store.shipping.fee', 'store.shipping.express_fee', 'store.price_filter.steps',
       'store.price_filter.max', 'store.price_filter.step', 'store.sample_customer.first', 'store.sample_customer.last', 'store.sample_customer.email',
       'store.sample_customer.street', 'store.sample_customer.city', 'store.sample_customer.postcode', 'store.sample_customer.phone',
       'store.sample_customer.support_phone', 'store.sample_customer.office']
PROD = ['id', 'title', 'brand', 'category', 'sub', 'price', 'rating', 'reviews', 'stock', 'sku', 'description', 'bullets', 'specs', 'variants']

def get(d, path):
    for k in path.split('.'):
        if not isinstance(d, dict) or k not in d: return None
        d = d[k]
    return d

def check(brand_dir):
    B = json.loads((pathlib.Path(brand_dir) / 'brand.json').read_text())
    errs = [f'missing: {p}' for p in REQ if get(B, p) in (None, '', [])]
    hexes = {**B.get('tokens', {}).get('color', {}), **{'dark.' + k: v for k, v in B.get('tokens', {}).get('dark', {}).items()}}
    errs += [f'tokens colour {k} is not a hex value: {v!r}' for k, v in hexes.items() if not re.fullmatch(r'#[0-9a-fA-F]{3}([0-9a-fA-F]{3})?', str(v))]
    st = B.get('store', {})
    if len(st.get('categories', [])) != 5: errs.append('store.categories must have exactly 5 entries')
    if len(st.get('products', [])) < 15: errs.append('store.products must have at least 15 entries')
    if len(st.get('promos', [])) != 3: errs.append('store.promos must have exactly 3 entries')
    if len(st.get('articles', [])) != 3: errs.append('store.articles must have exactly 3 entries')
    if len(st.get('price_filter', {}).get('steps', [])) != 3: errs.append('store.price_filter.steps must have 3 ascending amounts')
    ids = set()
    for i, p in enumerate(st.get('products', [])):
        for k in PROD:
            if p.get(k) in (None, '', [], {}): errs.append(f'products[{i}] ({p.get("id", "?")}): missing {k}')
        ids.add(p.get('id'))
    for i, a in enumerate(st.get('articles', [])):
        for k in ('title', 'excerpt', 'body', 'related'):
            if not a.get(k): errs.append(f'articles[{i}]: missing {k}')
        errs += [f'articles[{i}]: related product {r!r} does not exist' for r in a.get('related', []) if r not in ids]
    if B.get('business', {}).get('model') not in ('b2c', 'b2b', 'both'): errs.append('business.model must be b2c, b2b or both')
    if B.get('business', {}).get('market', {}).get('currency', {}).get('position', 'before') not in ('before', 'after'): errs.append('currency.position must be before or after')
    return errs

if __name__ == '__main__':
    e = check(sys.argv[1])
    print('\n'.join(e) or 'brand.json: valid'); sys.exit(1 if e else 0)
