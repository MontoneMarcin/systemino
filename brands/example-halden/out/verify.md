# Verification: Halden

## Brief

- Default status of values not listed below: **sample**
- Supplied: 0 · derived: 0 · assumed: 0

## Contrast

| Mode | Pairing | Colours | Ratio | Needs | Result |
|---|---|---|---|---|---|
| light | Body text on surface | `#14180F` on `#ffffff` | 17.99 | 4.5 | pass |
| light | Body text on page background | `#14180F` on `#FAFAF7` | 17.20 | 4.5 | pass |
| light | Secondary text on surface | `#555A4E` on `#ffffff` | 7.10 | 4.5 | pass |
| light | Secondary text on muted | `#555A4E` on `#F2F1EC` | 6.28 | 4.5 | pass |
| light | Button label on primary | `#ffffff` on `#1F4D3A` | 9.63 | 4.5 | pass |
| light | Primary as a control on surface | `#1F4D3A` on `#ffffff` | 9.63 | 3 | pass |
| light | Primary as link text on surface | `#1F4D3A` on `#ffffff` | 9.63 | 4.5 | pass |
| light | Accent label on surface | `#C2410C` on `#ffffff` | 5.18 | 4.5 | pass |
| light | Sale price on surface | `#e11d48` on `#ffffff` | 4.70 | 4.5 | pass |
| light | Success text on surface | `#047857` on `#ffffff` | 5.48 | 4.5 | pass |
| light | Error text on surface | `#dc2626` on `#ffffff` | 4.83 | 4.5 | pass |
| light | Placeholder text on surface | `#8F9385` on `#ffffff` | 3.14 | 3 | pass |
| light | Input border on surface | `#CFCCC1` on `#ffffff` | 1.61 | 3 | note |
| dark | Body text on surface | `#fafafa` on `#111113` | 18.07 | 4.5 | pass |
| dark | Body text on page background | `#fafafa` on `#09090b` | 19.06 | 4.5 | pass |
| dark | Secondary text on surface | `#a1a1aa` on `#111113` | 7.36 | 4.5 | pass |
| dark | Secondary text on muted | `#a1a1aa` on `#1c1c1f` | 6.63 | 4.5 | pass |
| dark | Button label on primary | `#18181b` on `#618c78` | 4.67 | 4.5 | pass |
| dark | Primary as a control on surface | `#618c78` on `#111113` | 4.97 | 3 | pass |
| dark | Primary as link text on surface | `#618c78` on `#111113` | 4.97 | 4.5 | pass |
| dark | Accent label on surface | `#da592e` on `#111113` | 4.89 | 4.5 | pass |
| dark | Sale price on surface | `#fb7185` on `#111113` | 7.01 | 4.5 | pass |
| dark | Success text on surface | `#34d399` on `#111113` | 9.81 | 4.5 | pass |
| dark | Error text on surface | `#f87171` on `#111113` | 6.82 | 4.5 | pass |
| dark | Placeholder text on surface | `#71717a` on `#111113` | 3.90 | 3 | pass |
| dark | Input border on surface | `#3f3f46` on `#111113` | 1.81 | 3 | note |

## Storefront

- Template sample words left in the file: 27 (component gallery previews and inactive code; the rendered check below decides whether any are visible on a page in scope)
- Rendered check: 10 pages, 56 component cells, see coverage.md

## Result

**0 failed, 0 warnings, 5 notes**

### Notes

- Contrast, light: Input border on surface is 1.61, needs 3
- Contrast, dark: Input border on surface is 1.81, needs 3
- Payment methods in the brief (Cards, BLIK, Przelewy24) are not drawn: the template checkout shows Apple Pay, Google Pay, PayPal and card
- No logo file supplied: a typed wordmark is shown
- No product images supplied: placeholders are shown

