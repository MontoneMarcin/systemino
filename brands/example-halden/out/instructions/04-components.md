# Halden: Components

> Part of the Halden design instructions. Component decisions and required states.
> Start with [00-start-here.md](00-start-here.md). Generated from `brand.json`; change the brief and rebuild instead of editing this file.

Components come from the CommerceBooster UI kit (`components/`, documented in `COMPONENT_INDEX.md` and Storybook). This file records the decisions that are specific to Halden.

## 1. Decisions

| Component | Decision |
|---|---|
| Primary button | `primary` fill, `primary-foreground` label, 10px corners, weight 500 |
| Secondary button | `surface` fill, 1px `border-2`, `foreground` label |
| Inputs and selects | `surface` fill, 1px `border-2`, 10px corners, 2px `primary` focus ring |
| Product card | Image on the category tint, brand, title, rating, stock, price, add to cart. 14px corners, 1px `border` |
| Badges | Sale uses `sale`; New and Bestseller use the neutral dark badge; stock uses `positive` or `warning` |
| Header | Header on `surface`; the category bar is dark (`foreground` fill, light text). |
| Eyebrow labels | `accent`, uppercase, 0.75rem |
| Volume pricing | Shown on product pages as a quantity table |
| Shopping assistant | In scope: entry on the home page and a full page |

## 2. Required states

Every interactive component is designed in: default, hover, focus-visible, active, disabled, loading, and error where it can fail. In addition:

- **Product card**: in stock, low stock, out of stock, on sale, saved.
- **Form field**: empty, filled, focused, invalid with a message, disabled.
- **Cart**: with items, empty, promo applied, promo rejected.
- **Checkout**: each step incomplete, complete and with an error; payment declined.
- **Listing**: results, no results, loading skeleton, filters applied.

## 3. Using the tokens in the kit

Paste `tokens.shadcn.css` over the `:root` and `.dark` blocks in `app/globals.css`. Names follow `tokens.md`, so components pick the brand up without edits. `tokens.json` carries the same values for Figma variables or another platform's theme.
