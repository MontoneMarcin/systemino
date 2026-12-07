# brand.json: field guide

One file holds every decision. The scripts read nothing else. `brands/example-halden/brand.json` (at the repository root) is a complete, working example: copy its shape. `scripts/validate.py` lists every required field and checks them.

## Sections

| Section | Holds | Notes |
|---|---|---|
| `meta` | `slug` (folder name, lowercase), `version`, `status` | |
| `brand` | `name`, `descriptor`, `tagline`, `logo`, `voice` | `logo.svg` is a path inside the brand folder, or `null` to use `logo.wordmark` as typed text |
| `business` | `model` (`b2c`, `b2b`, `both`), `vertical`, `audience`, `market` | `market.currency` = `{code, symbol, position: before/after}`; `market.template_price_scale` converts the template's leftover EUR sample amounts (about 4 for PLN, 1 for EUR, 11 for SEK) |
| `technology` | `platform`, `frontend`, `cms`, `search`, `payments`, `constraints` | constraints are sentences a designer must respect |
| `tokens` | `color`, optional `dark`, `radius`, `header`, `font`, `heading` | only `color.primary` is required |
| `scope` | `pages`, `dark_mode`, `accessibility`, `features` | pages must exist in `references/coverage.json` |
| `store` | `categories` (exactly 5), `products` (15 or more), `hero`, `promos` (3), `articles` (3), `search`, `about`, `shipping`, `price_filter`, `trade_tiers`, `pickup`, `assistant`, `sample_customer` | sample data is fine; it is labelled as sample on the page |
| `provenance` | `default`, `fields`, `open_questions` | see below |

## Tokens

- `color`: `primary` (required), `accent`, `surface`, `background`, `muted`, `muted_2`, `border`, `border_2`, `foreground`, `foreground_2`, `foreground_3`, `positive`, `destructive`, `warning`, `sale`. Hex values. Anything omitted takes the kit's neutral default.
- `dark`: the same keys, to override the dark defaults. If `primary` is omitted it is derived by lightening the light value until it passes contrast.
- `radius`: `none`, `md`, `soft`, `pill`, or five numbers `[sm, md, lg, xl, button]` in px.
- `header`: `light`, `dark-nav`, `brand-nav`.
- `font.body` and `font.heading`: `{family, source: google | licensed | system, weights: [...]}`. Only `google` fonts are loaded automatically.
- `heading`: `{weight, tracking, case: none | uppercase}`.

## Products

Each product: `id` (lowercase letters and digits, unique, not one of the template's own ids), `title`, `brand`, `category`, `sub` (both must exist in `store.categories`), `price`, optional `old_price` and `badge` (`Sale`, `New`, `Bestseller`), `rating`, `reviews`, `stock`, `sku`, `description`, `bullets` (4), `specs` (6 pairs), `variants` (2 or more), optional `image` (https URL, or a file path inside the brand folder).

## Provenance

```json
"provenance": {
  "default": "assumed",
  "fields": {
    "tokens.color.primary": {"status": "supplied", "source": "Brand book v3, p. 12"},
    "tokens.font.heading": {"status": "derived", "source": "https://example.com (computed style of h1)"},
    "store.shipping.free_from": {"status": "assumed", "note": "Typical for the market; confirm"}
  },
  "open_questions": ["Is the heading font licensed for web use?"]
}
```

`status` is `supplied` (the client gave it), `derived` (read from a named source) or `assumed` (a default or a guess). Use `"default": "sample"` only for a fictional example. `verify.py` and the instructions pack list every assumption and open question.
