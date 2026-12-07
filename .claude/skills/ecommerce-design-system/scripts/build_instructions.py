"""brand.json -> <brand>/out/instructions/ : the design system written for people and AI tools.

Same shape as a hand-written instruction set: start here, foundations, assets, pages, components, commerce rules,
voice, facts, prompt library, checklist. Every value comes from brand.json; nothing is invented here.
"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import color as C
import build_tokens as T

ROOT = pathlib.Path(__file__).resolve().parent.parent

def money(cur, v):
    n = f'{v:,.2f}'
    return f"{cur['symbol']}{n}" if cur.get('position', 'before') == 'before' else f"{n} {cur['symbol']}"

def build(brand_dir):
    brand_dir = pathlib.Path(brand_dir)
    B = json.loads((brand_dir / 'brand.json').read_text())
    tok = T.resolve(B); br, bz, tech, st, sc = B['brand'], B['business'], B.get('technology', {}), B['store'], B['scope']
    mk = bz['market']; cur = mk['currency']; name = br['name']
    cov = {k: v for k, v in json.loads((ROOT / 'references' / 'coverage.json').read_text()).items() if not k.startswith('_')}
    prov = B.get('provenance', {}); fields = prov.get('fields', {})
    out = brand_dir / 'out' / 'instructions'; out.mkdir(parents=True, exist_ok=True)
    head = lambda title, covers: f"# {name}: {title}\n\n> Part of the {name} design instructions. {covers}\n> Start with [00-start-here.md](00-start-here.md). Generated from `brand.json`; change the brief and rebuild instead of editing this file.\n\n"
    L, D = tok['light'], tok['dark']
    fb, fh = tok['font']['body'], tok['font']['heading']
    logo = br.get('logo', {}); voice = br.get('voice', {})
    files = {}

    files['README.md'] = f"""# {name} Design Instructions

> **Scope.** The {name} online store: storefront pages, checkout, account and the components they are built from.
>
> **Precedence.** The user's explicit instruction → these instructions → the generated sources in this folder's parent (`tokens.css`, `storefront.html`) → your own judgement.
>
> **Status.** Generated from the approved brief (`brief.md`, `brand.json`). Values are {prov.get('default', 'assumed')} unless [07-facts-and-evidence.md](07-facts-and-evidence.md) lists them as supplied or derived.

## Files

| File | Covers |
|---|---|
| [00-start-here.md](00-start-here.md) | How to use these instructions, and the brand and the store in brief. |
| [01-foundations.md](01-foundations.md) | Colour, typography, radius, spacing, elevation, accessibility. |
| [02-brand-assets.md](02-brand-assets.md) | Logo, product imagery, icons. |
| [03-storefront-pages.md](03-storefront-pages.md) | Every page in scope and the components it must contain. |
| [04-components.md](04-components.md) | Component decisions and required states. |
| [05-commerce-rules.md](05-commerce-rules.md) | Currency, tax, delivery, volume pricing, platform limits. |
| [06-voice-and-writing.md](06-voice-and-writing.md) | Voice and microcopy. |
| [07-facts-and-evidence.md](07-facts-and-evidence.md) | What was supplied, derived or assumed, and open questions. |
| [08-prompt-library.md](08-prompt-library.md) | Copy-paste prompts for building and reviewing. |
| [09-checklist-and-sources.md](09-checklist-and-sources.md) | Pre-flight checklist and source-of-truth map. |

## Fastest route for an AI

1. Read 00 and 07, always.
2. Read 01 and 04 before building any interface.
3. Read the page section you need in 03, and 05 for anything that shows a price.
4. Start from the matching prompt in 08 and finish with the checklist in 09.
"""

    files['00-start-here.md'] = head('Start Here', 'How to use these instructions, and the brand and the store in brief.') + f"""## 0. How to use these instructions

1. **Tokens first.** Every colour, corner and font comes from [01-foundations.md](01-foundations.md). Do not type a hex value into a component.
2. **Copy before you create.** Each page in scope exists in `storefront.html`. Reuse its structure; invent a component only when none fits, and build it from tokens.
3. **Never invent facts.** No made-up prices, reviews, stock levels, awards or logos. Sample data stays marked as sample. See [07-facts-and-evidence.md](07-facts-and-evidence.md).
4. **Run the checklist** in [09-checklist-and-sources.md](09-checklist-and-sources.md) before you call something done, and report what you verified.

## 1. Brand essentials

| | |
|---|---|
| Name | **{name}** |
| Descriptor | {br.get('descriptor', '[NEEDS SOURCE]')} |
| Tagline | {br.get('tagline') or 'None supplied'} |
| Personality | {voice.get('summary', '[NEEDS SOURCE]')} |

## 2. The store in brief

| | |
|---|---|
| Model | {dict(b2c='B2C', b2b='B2B', both='B2C and B2B').get(bz['model'], bz['model'])} |
| Vertical | {bz.get('vertical', '')} |
| Audience | {bz.get('audience', '[NEEDS SOURCE]')} |
| Primary market | {mk['country']}; prices in {cur['code']}{', VAT included' if mk.get('prices_include_vat', True) else ', VAT added at checkout'} |
| Platform | {tech.get('platform', '[NEEDS SOURCE]')} |
| Frontend | {tech.get('frontend', '[NEEDS SOURCE]')} |
| Pages in scope | {', '.join(cov[p]['title'] for p in sc['pages'] if p in cov)} |
| Modes | Light{' and dark' if tok['dark_mode'] else ' only'} |
| Accessibility | {sc.get('accessibility', 'WCAG 2.2 AA')} |

**The brand in one sentence for a prompt:** *{name} uses {fh['family']} for headings and {fb['family']} for text, one primary colour ({L['primary']}) on {L['surface']} and {L['background']}, {tok['radius_name']} corners ({tok['radius']['button']}px on buttons), and copy that is {voice.get('summary', 'plain and specific').rstrip('.').lower()}.*
"""

    def crow(label, key, use):
        return f"| {label} | `{L[key]}` | `{D[key]}` | {use} |"
    def ratio(a, b): return f'{C.contrast(a, b):.1f}:1'
    files['01-foundations.md'] = head('Foundations', 'Colour, typography, radius, spacing, elevation, accessibility.') + f"""## 1. Colour

| Token | Light | Dark | Use |
|---|---|---|---|
{crow('primary', 'primary', 'Primary buttons, selected states, links, focus ring')}
{crow('primary-foreground', 'primary_foreground', 'Text and icons on primary')}
{crow('accent', 'accent', 'Eyebrow labels and small highlights. Never a large fill')}
{crow('surface', 'surface', 'Cards, header, inputs')}
{crow('background', 'background', 'Page background')}
{crow('muted', 'muted', 'Top bar, alternate sections, table heads')}
{crow('border', 'border', 'Dividers and card outlines')}
{crow('border-2', 'border_2', 'Input and outlined-button borders')}
{crow('foreground', 'foreground', 'Headings and body text')}
{crow('foreground-2', 'foreground_2', 'Secondary text')}
{crow('foreground-3', 'foreground_3', 'Placeholders and disabled text only')}
{crow('positive', 'positive', 'In stock, success, savings')}
{crow('sale', 'sale', 'Sale badges and reduced prices')}
{crow('destructive', 'destructive', 'Errors and destructive actions')}
{crow('warning', 'warning', 'Low stock and warnings')}

**Colour rules**

- `primary` is the only brand fill for actions. One primary button per view; everything else is outlined or text.
- Measured contrast, light mode: text on surface {ratio(L['foreground'], L['surface'])}, secondary text {ratio(L['foreground_2'], L['surface'])}, button label on primary {ratio(L['primary_foreground'], L['primary'])}, primary on surface {ratio(L['primary'], L['surface'])}.
- `foreground-3` ({ratio(L['foreground_3'], L['surface'])} on surface) never carries information a customer needs.
- Status colours carry a label or an icon as well; meaning is never colour alone.
- In dark mode the primary is lifted to `{D['primary']}` so that it reads on dark surfaces. Do not reuse the light value.
- Do not add colours. Category tints on product placeholders are the only off-palette fills.

## 2. Typography

- **Headings: {fh['family']}**, weight {tok['heading']['weight']}, tracking {tok['heading']['tracking']}{', uppercase' if tok['heading']['case'] == 'uppercase' else ''}. **Text and interface: {fb['family']}**, weights {', '.join(str(w) for w in fb.get('weights', []))}.
- Sources: {fh['family']} from {fh.get('source', 'google')}; {fb['family']} from {fb.get('source', 'google')}. A font with source `licensed` must be self-hosted by the client before launch.
- Scale (shared with the component kit):

| Class | Size | Weight | Use |
|---|---|---|---|
| heading-xl | 2.25rem | heading | Page titles |
| heading-lg | 1.875rem | heading | Section titles, product name |
| heading-md | 1.5rem | heading | Card and panel titles |
| heading-sm | 1.25rem | heading | Sub-sections |
| body-lg | 1.125rem | 400 | Lead paragraphs |
| body-md | 1rem | 400 | Body text |
| body-sm | 0.875rem | 400 | Secondary text, product card details |
| label-md | 0.875rem | 500 | Form labels, buttons |
| body-xs | 0.75rem | 400 | Meta and legal text |

- Prices use tabular figures. Body text is never smaller than 0.875rem on a page a customer reads.

## 3. Radius

| Token | Value | Use |
|---|---|---|
| r-sm | {tok['radius']['sm']}px | Badges, checkboxes, small tiles |
| r-md | {tok['radius']['md']}px | Menus, thumbnails |
| r-lg | {tok['radius']['lg']}px | Cards, product images, panels |
| r-xl | {tok['radius']['xl']}px | Banners, dialogs |
| r-btn | {tok['radius']['button']}px | Buttons, inputs, selects, search |

No other radii.

## 4. Spacing and layout

- 4px base. Common steps: 8 · 12 · 16 · 24 · 32 · 48 · 64. Grids use `gap`, not margins on items.
- Product grids: 4 columns on desktop home sections, 3 beside a filter sidebar, 2 on mobile.
- Breakpoints follow the kit: 1024, 900 and 600px.

## 5. Elevation and motion

- Cards sit flat on a 1px `border`. Shadows are for things that float: menus, dialogs, toasts, the mini cart.
- Transitions are 0.12–0.2s on colour and border only. Respect `prefers-reduced-motion`.

## 6. Accessibility

- Target: {sc.get('accessibility', 'WCAG 2.2 AA')}. The contrast table for this brand is in `verify.md`; rebuild and re-run it after any colour change.
- Visible focus on every control, keyboard access to menus, filters, gallery and checkout, labels on every field, alt text on every product image.
- Touch targets are at least 24 × 24px, and 44px high for primary actions on mobile.
"""

    files['02-brand-assets.md'] = head('Brand Assets', 'Logo, product imagery, icons.') + f"""## 1. Logo

- {'Logo file: `' + logo['svg'] + '`. Embed it from the file; never redraw or retype it.' if logo.get('svg') else 'No logo file was supplied. The pages show a typed wordmark (“' + (logo.get('wordmark') or name) + '”) as a stand-in. **Replace it with the official file before anything is shown outside the team.**'}
- Header height 26px on desktop, 22px on mobile. Clear space equal to the height of the mark on every side.
- On dark surfaces use the light version of the logo. Do not recolour, outline or add effects.
- Checkout and sign-in show the logo alone, centred, with no navigation.

## 2. Product imagery

- {'Product images were supplied with the brief.' if any(p.get('image') for p in st['products']) else 'No product images were supplied. Pages show a neutral placeholder on the category tint; they are not a design proposal for photography.'}
- Product cards use a square image on the category tint. The product fills about 70% of the frame with an even margin.
- One image style per listing: do not mix cut-outs and lifestyle photos in the same grid.
- Never use photos of third-party products or stock images that show another brand.

## 3. Icons

- Line icons, 1.5–2px stroke, rounded caps and joins (Lucide, as in the kit). 16px in buttons and inputs, 20px in the header.
- Icons inherit the text colour. No filled or two-tone icons, no emoji in the interface.
"""

    pages = []
    for p in sc['pages']:
        if p not in cov: continue
        pages.append(f"### {cov[p]['title']}\n\nMust contain: " + '; '.join(cov[p]['components'].keys()) + '.\n')
    hdr = {'light': 'Light header: logo, search and account actions on `surface`, category bar on `surface`.', 'dark-nav': 'Header on `surface`; the category bar is dark (`foreground` fill, light text).', 'brand-nav': 'Header on `surface`; the category bar uses the `primary` fill.'}[tok['header']] if tok['header'] in ('light', 'dark-nav', 'brand-nav') else ''
    files['03-storefront-pages.md'] = head('Storefront Pages', 'Every page in scope and the components it must contain.') + f"""Reference build: `storefront.html` (open it and use the left sidebar to move between pages). Screenshots, if generated, are in `screenshots/`.

## 1. Global frame

- {hdr}
- Top bar: country, language and currency on the left, account on the right.
- Category navigation: {', '.join(c['name'] for c in st['categories'])}. Each opens a mega menu with its sub-categories and one promotion.
- Footer: link columns, contact, newsletter. Checkout and sign-in drop the header and footer for a minimal frame.

## 2. Pages

""" + '\n'.join(pages) + f"""
## 3. Rules for every page

- One primary action per view. On a product page it is “Add to cart”; in the cart it is “Go to checkout”.
- Show price, availability and delivery estimate before the customer has to ask.
- Empty, loading and error states are part of the page: an empty cart, no search results and a failed payment each need a message and a next step.
- Mobile is designed, not derived: filters move to a drawer, the gallery becomes swipeable, the add-to-cart bar stays reachable.
"""

    feats = sc.get('features', {})
    files['04-components.md'] = head('Components', 'Component decisions and required states.') + f"""Components come from the CommerceBooster UI kit (`components/`, documented in `COMPONENT_INDEX.md` and Storybook). This file records the decisions that are specific to {name}.

## 1. Decisions

| Component | Decision |
|---|---|
| Primary button | `primary` fill, `primary-foreground` label, {tok['radius']['button']}px corners, weight 500 |
| Secondary button | `surface` fill, 1px `border-2`, `foreground` label |
| Inputs and selects | `surface` fill, 1px `border-2`, {tok['radius']['button']}px corners, 2px `primary` focus ring |
| Product card | Image on the category tint, brand, title, rating, stock, price, add to cart. {tok['radius']['lg']}px corners, 1px `border` |
| Badges | Sale uses `sale`; New and Bestseller use the neutral dark badge; stock uses `positive` or `warning` |
| Header | {hdr} |
| Eyebrow labels | `accent`, uppercase, 0.75rem |
| Volume pricing | {'Shown on product pages as a quantity table' if feats.get('volume_pricing', bz['model'] != 'b2c') else 'Not used'} |
| Shopping assistant | {'In scope: entry on the home page and a full page' if feats.get('ai_assistant', True) else 'Not in scope'} |

## 2. Required states

Every interactive component is designed in: default, hover, focus-visible, active, disabled, loading, and error where it can fail. In addition:

- **Product card**: in stock, low stock, out of stock, on sale, saved.
- **Form field**: empty, filled, focused, invalid with a message, disabled.
- **Cart**: with items, empty, promo applied, promo rejected.
- **Checkout**: each step incomplete, complete and with an error; payment declined.
- **Listing**: results, no results, loading skeleton, filters applied.

## 3. Using the tokens in the kit

Paste `tokens.shadcn.css` over the `:root` and `.dark` blocks in `app/globals.css`. Names follow `tokens.md`, so components pick the brand up without edits. `tokens.json` carries the same values for Figma variables or another platform's theme.
"""

    sh = st['shipping']; tiers = st.get('trade_tiers', [])
    files['05-commerce-rules.md'] = head('Commerce Rules', 'Currency, tax, delivery, volume pricing, platform limits.') + f"""## 1. Money

- Currency: **{cur['code']}**, written `{money(cur, 1299)}` and `{money(cur, 79.9)}`. Symbol {'before' if cur.get('position', 'before') == 'before' else 'after'} the amount{'' if cur.get('position', 'before') == 'before' else ', with a space'}.
- {'Prices include VAT (' + format(mk.get('vat_rate', 0), '.0%') + '). Totals show “VAT: Included”, never a tax line added at the end.' if mk.get('prices_include_vat', True) else 'Prices exclude VAT; ' + format(mk.get('vat_rate', 0), '.0%') + ' is added and shown as its own line.'}
- A reduced price shows the old price struck through and the saving as an amount and a percentage.
- Other currencies offered: {', '.join(o['code'] for o in mk.get('other_currencies', [])) or 'none'}.

## 2. Delivery

- Standard delivery {money(cur, sh['fee'])}, free from {money(cur, sh['free_from'])}. Express {money(cur, sh['express_fee'])}, next working day.
- Product pages show a dispatch date and an estimated delivery date ({sh.get('lead_days', 2)} working days lead time).
- The cart shows how much more is needed to reach free delivery.

## 3. Business buyers

{('- Volume tiers: ' + '; '.join(f"{a}{'+' if b is None else '–' + str(b)} units: {d}% off" if d else f"{a}{'+' if b is None else '–' + str(b)} units: list price" for a, b, d in tiers) + '.' + chr(10) + '- Business buyers see net prices, can pay by invoice and can reorder from order history.') if bz['model'] in ('b2b', 'both') else '- Not in scope: the store is B2C only.'}

## 4. Platform

| | |
|---|---|
| Platform | {tech.get('platform', '[NEEDS SOURCE]')} |
| Frontend | {tech.get('frontend', '[NEEDS SOURCE]')} |
| CMS | {tech.get('cms', 'Not stated')} |
| Search | {tech.get('search', 'Not stated')} |
| Payment methods | {', '.join(tech.get('payments', [])) or 'Not stated'} |

Constraints recorded in the brief:

""" + ('\n'.join(f'- {c}' for c in tech.get('constraints', [])) or '- None recorded. Confirm what the platform allows in checkout before building it as drawn.') + '\n'

    files['06-voice-and-writing.md'] = head('Voice and Writing', 'Voice and microcopy.') + f"""## 1. Voice

{voice.get('summary', '[NEEDS SOURCE: no voice guidance was supplied]')}

**Do**

""" + ('\n'.join(f'- {x}' for x in voice.get('do', [])) or '- [NEEDS SOURCE]') + "\n\n**Avoid**\n\n" + ('\n'.join(f'- {x}' for x in voice.get('avoid', [])) or '- [NEEDS SOURCE]') + f"""

Spelling: {voice.get('spelling', 'not stated')}. Interface language: {mk.get('language', 'English')}.

## 2. Microcopy

| Place | Rule | Example |
|---|---|---|
| Buttons | Verb first, two or three words, sentence case | Add to cart · Go to checkout |
| Product titles | Name, key attribute, size or count | {st['products'][0]['title']} |
| Stock | State the fact | In stock · Only 3 left · Back on 14 March |
| Errors | What happened and what to do next, no blame | Enter a postcode in the format {st['sample_customer']['postcode']} |
| Empty states | One sentence and one action | Your cart is empty. Browse {st['categories'][0]['name'].lower()} |
| Delivery | A date, not a duration, wherever one is known | Arrives Thursday 10 December |

## 3. Product content

Each product needs: a one- or two-sentence description that starts with what it is, four bullet points that each state one fact, and a specification table of six rows with units.
"""

    by = {'supplied': [], 'derived': [], 'assumed': []}
    for k, v in fields.items(): by.setdefault(v.get('status', 'assumed'), []).append((k, v))
    sect = lambda title, items: f"### {title}\n\n" + ('\n'.join(f"- `{k}`" + (f" — {v['source']}" if v.get('source') else '') + (f" ({v['note']})" if v.get('note') else '') for k, v in items) or '- None.') + '\n'
    files['07-facts-and-evidence.md'] = head('Facts and Evidence', 'What was supplied, derived or assumed, and open questions.') + f"""## 1. Rules

- Never invent prices, reviews, ratings, stock, awards, certifications, customer names or logos.
- Sample data is allowed in mock-ups only, and the page says so. It never goes into production content.
- A claim about a product (weight, rating, certification) needs a source from the client's product data.
- If something is missing, ask, or write `[NEEDS SOURCE]`. Do not fill the gap.

## 2. Status of this brief

Anything not listed below is **{prov.get('default', 'assumed')}**.

{sect('Supplied by the client', by['supplied'])}
{sect('Derived from a source', by['derived'])}
{sect('Assumed, to be confirmed', by['assumed'])}
## 3. Open questions

""" + ('\n'.join(f'- {q}' for q in prov.get('open_questions', [])) or '- None recorded.') + '\n'

    files['08-prompt-library.md'] = head('Prompt Library', 'Copy-paste prompts for building and reviewing.') + f"""Paste the **Base prompt** first, then the task prompt. Fill the `<…>` placeholders.

## 1. Base prompt (always)

```text
You are producing work for the {name} online store. Follow the files in this instructions folder exactly.
Tokens: primary {L['primary']} with {L['primary_foreground']} labels; surface {L['surface']}, background {L['background']},
muted {L['muted']}, borders {L['border']} / {L['border_2']}; text {L['foreground']} / {L['foreground_2']}.
Headings {fh['family']} {tok['heading']['weight']}, text {fb['family']}. Corners {tok['radius']['sm']}/{tok['radius']['md']}/{tok['radius']['lg']}/{tok['radius']['xl']}px, buttons {tok['radius']['button']}px.
Prices in {cur['code']} written like {money(cur, 1299)}{', VAT included' if mk.get('prices_include_vat', True) else ''}. Voice: {voice.get('summary', 'plain and specific')}
Use tokens, never raw hex values. Never invent prices, reviews, stock or logos: ask, or write [NEEDS SOURCE].
Finish by running the checklist in 09 and report what you verified.
```

## 2. Build or change a page

```text
Build the <page> page for {name}. Open storefront.html, find the same page and reuse its structure and classes.
It must contain every component listed for that page in 03-storefront-pages.md, in light{' and dark' if tok['dark_mode'] else ''} mode,
at 1440 and 390px. Include the empty, loading and error states from 04-components.md.
```

## 3. Build a component in the kit

```text
Add <component> to the CommerceBooster UI kit for {name}. Use the semantic tokens from app/globals.css (after tokens.shadcn.css
is applied), the typography classes, and the states in 04-components.md. Add a Storybook story for each state.
```

## 4. Write product content

```text
Write the product content for <product> from these supplied facts: <facts>. Follow 06-voice-and-writing.md §3: a description of
one or two sentences, four factual bullets, six specification rows with units. Use only the supplied facts.
```

## 5. Review

```text
Audit <file or screenshot> against the {name} instructions. Report, ranked by severity: colours outside the tokens, wrong fonts or
weights, radii that are not in 01-foundations.md §3, more than one primary action in a view, missing states, contrast failures,
prices not in the {cur['code']} format, invented or unmarked sample content, platform limits that the design ignores.
Quote the element and give the exact fix.
```
"""

    files['09-checklist-and-sources.md'] = head('Checklist and Sources', 'Pre-flight checklist and source-of-truth map.') + f"""## 1. Pre-flight checklist

**Every page**
- [ ] Colours, corners and fonts come from tokens; no raw hex values in components.
- [ ] One primary action per view.
- [ ] Contrast passes (`verify.md`); focus is visible; every field has a label.
- [ ] Prices are in {cur['code']} format with the VAT rule from 05.
- [ ] Sample data is marked as sample; nothing is invented.
- [ ] Light{' and dark' if tok['dark_mode'] else ''} mode, 1440 and 390px, checked on screenshots.
- [ ] The official logo file is used, or the wordmark stand-in is flagged.

**Listing and product** — filters work from the keyboard; out-of-stock and sale states are designed; delivery date is shown.

**Cart and checkout** — totals add up; the free-delivery threshold is {money(cur, sh['free_from'])}; errors say what to do next; the design stays inside the platform limits in 05 §4.

**Before client review** — `verify.py` reports 0 failed; every assumption in 07 §2 is confirmed or listed as a question.

## 2. Source-of-truth map

| Need | File |
|---|---|
| Decisions and data | `brand.json` (edit this, then rebuild) |
| The brief as approved | `brief.md` |
| Tokens for the mocked pages | `out/tokens.css` |
| Tokens for the component kit | `out/tokens.shadcn.css` (names follow `tokens.md`) |
| Tokens for Figma or another platform | `out/tokens.json` |
| Mocked pages | `out/storefront.html` |
| Checks | `out/verify.md`, `out/coverage.md` |
| Components | CommerceBooster UI kit: `components/`, `COMPONENT_INDEX.md`, Storybook |

## 3. Known limits of the mock

- The mock template has five top-level categories and shows the first fifteen products.
- The checkout draws Apple Pay, Google Pay, PayPal and card. Other payment methods in the brief are listed in 05 but not drawn.
- The component gallery page shows the kit's own sample content in the brand's tokens.
"""
    for fn, text in files.items(): (out / fn).write_text(text)
    print(f'instructions: {len(files)} files in out/instructions/')

if __name__ == '__main__':
    build(sys.argv[1])
