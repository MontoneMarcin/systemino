# Halden: Foundations

> Part of the Halden design instructions. Colour, typography, radius, spacing, elevation, accessibility.
> Start with [00-start-here.md](00-start-here.md). Generated from `brand.json`; change the brief and rebuild instead of editing this file.

## 1. Colour

| Token | Light | Dark | Use |
|---|---|---|---|
| primary | `#1F4D3A` | `#618c78` | Primary buttons, selected states, links, focus ring |
| primary-foreground | `#ffffff` | `#18181b` | Text and icons on primary |
| accent | `#C2410C` | `#da592e` | Eyebrow labels and small highlights. Never a large fill |
| surface | `#ffffff` | `#111113` | Cards, header, inputs |
| background | `#FAFAF7` | `#09090b` | Page background |
| muted | `#F2F1EC` | `#1c1c1f` | Top bar, alternate sections, table heads |
| border | `#E3E1D9` | `#27272a` | Dividers and card outlines |
| border-2 | `#CFCCC1` | `#3f3f46` | Input and outlined-button borders |
| foreground | `#14180F` | `#fafafa` | Headings and body text |
| foreground-2 | `#555A4E` | `#a1a1aa` | Secondary text |
| foreground-3 | `#8F9385` | `#71717a` | Placeholders and disabled text only |
| positive | `#047857` | `#34d399` | In stock, success, savings |
| sale | `#e11d48` | `#fb7185` | Sale badges and reduced prices |
| destructive | `#dc2626` | `#f87171` | Errors and destructive actions |
| warning | `#b45309` | `#fbbf24` | Low stock and warnings |

**Colour rules**

- `primary` is the only brand fill for actions. One primary button per view; everything else is outlined or text.
- Measured contrast, light mode: text on surface 18.0:1, secondary text 7.1:1, button label on primary 9.6:1, primary on surface 9.6:1.
- `foreground-3` (3.1:1 on surface) never carries information a customer needs.
- Status colours carry a label or an icon as well; meaning is never colour alone.
- In dark mode the primary is lifted to `#618c78` so that it reads on dark surfaces. Do not reuse the light value.
- Do not add colours. Category tints on product placeholders are the only off-palette fills.

## 2. Typography

- **Headings: Archivo**, weight 700, tracking -0.02em. **Text and interface: Inter**, weights 400, 500, 600, 700.
- Sources: Archivo from google; Inter from google. A font with source `licensed` must be self-hosted by the client before launch.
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
| r-sm | 8px | Badges, checkboxes, small tiles |
| r-md | 10px | Menus, thumbnails |
| r-lg | 14px | Cards, product images, panels |
| r-xl | 18px | Banners, dialogs |
| r-btn | 10px | Buttons, inputs, selects, search |

No other radii.

## 4. Spacing and layout

- 4px base. Common steps: 8 · 12 · 16 · 24 · 32 · 48 · 64. Grids use `gap`, not margins on items.
- Product grids: 4 columns on desktop home sections, 3 beside a filter sidebar, 2 on mobile.
- Breakpoints follow the kit: 1024, 900 and 600px.

## 5. Elevation and motion

- Cards sit flat on a 1px `border`. Shadows are for things that float: menus, dialogs, toasts, the mini cart.
- Transitions are 0.12–0.2s on colour and border only. Respect `prefers-reduced-motion`.

## 6. Accessibility

- Target: WCAG 2.2 AA. The contrast table for this brand is in `verify.md`; rebuild and re-run it after any colour change.
- Visible focus on every control, keyboard access to menus, filters, gallery and checkout, labels on every field, alt text on every product image.
- Touch targets are at least 24 × 24px, and 44px high for primary actions on mobile.
