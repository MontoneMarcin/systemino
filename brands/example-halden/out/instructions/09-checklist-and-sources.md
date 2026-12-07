# Halden: Checklist and Sources

> Part of the Halden design instructions. Pre-flight checklist and source-of-truth map.
> Start with [00-start-here.md](00-start-here.md). Generated from `brand.json`; change the brief and rebuild instead of editing this file.

## 1. Pre-flight checklist

**Every page**
- [ ] Colours, corners and fonts come from tokens; no raw hex values in components.
- [ ] One primary action per view.
- [ ] Contrast passes (`verify.md`); focus is visible; every field has a label.
- [ ] Prices are in PLN format with the VAT rule from 05.
- [ ] Sample data is marked as sample; nothing is invented.
- [ ] Light and dark mode, 1440 and 390px, checked on screenshots.
- [ ] The official logo file is used, or the wordmark stand-in is flagged.

**Listing and product** — filters work from the keyboard; out-of-stock and sale states are designed; delivery date is shown.

**Cart and checkout** — totals add up; the free-delivery threshold is 299.00 zł; errors say what to do next; the design stays inside the platform limits in 05 §4.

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
