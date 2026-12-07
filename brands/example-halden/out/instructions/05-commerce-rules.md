# Halden: Commerce Rules

> Part of the Halden design instructions. Currency, tax, delivery, volume pricing, platform limits.
> Start with [00-start-here.md](00-start-here.md). Generated from `brand.json`; change the brief and rebuild instead of editing this file.

## 1. Money

- Currency: **PLN**, written `1,299.00 zł` and `79.90 zł`. Symbol after the amount, with a space.
- Prices include VAT (23%). Totals show “VAT: Included”, never a tax line added at the end.
- A reduced price shows the old price struck through and the saving as an amount and a percentage.
- Other currencies offered: EUR.

## 2. Delivery

- Standard delivery 14.99 zł, free from 299.00 zł. Express 29.90 zł, next working day.
- Product pages show a dispatch date and an estimated delivery date (2 working days lead time).
- The cart shows how much more is needed to reach free delivery.

## 3. Business buyers

- Volume tiers: 1–4 units: list price; 5–19 units: 6% off; 20–49 units: 10% off; 50+ units: 15% off.
- Business buyers see net prices, can pay by invoice and can reorder from order history.

## 4. Platform

| | |
|---|---|
| Platform | commercetools |
| Frontend | Headless, Next.js with the CommerceBooster UI kit |
| CMS | Not decided |
| Search | Not decided |
| Payment methods | Cards, BLIK, Przelewy24 |

Constraints recorded in the brief:

- Checkout is fully custom in a headless build, so the mocked checkout can be built as shown
