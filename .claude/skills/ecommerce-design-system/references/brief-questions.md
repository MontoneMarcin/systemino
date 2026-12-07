# The brief: what to ask, in what order, and what each answer changes

The brief has two rounds. Round 1 collects the five blockers and the files. Round 2 asks only what the files and the site did not answer. Ask with a question card where one is available (2–4 questions per card, options where the answers can be listed); otherwise ask in plain text. Never ask for something already supplied.

## Round 1: blockers and files (always)

Nothing is generated until these five are answered.

| # | Question | Options to offer | Lands in |
|---|---|---|---|
| 1 | What is the brand called, and what does the store sell? | free text | `brand.name`, `business.vertical` |
| 2 | Can you share brand guidelines? A brand book (PDF), a Figma link, logo files, or the current site URL. | attach files / paste a link / "nothing yet" | `tokens.*`, `brand.logo`, `brand.voice` |
| 3 | Which eCommerce platform will the store run on, and is the frontend headless or a platform theme? | Shopify · Shopware · Adobe Commerce (Magento) · commercetools · Salesforce Commerce · BigCommerce · WooCommerce · not decided | `technology.platform`, `technology.frontend` |
| 4 | Who buys: consumers, businesses, or both? | B2C · B2B · both | `business.model` |
| 5 | Which market first? Country, language and currency. | free text | `business.market.*` |

In the same message, ask for whatever exists of: logo (SVG, light and dark versions), fonts and their web licence, a product feed or 15+ sample products with photos, and two or three sites they like or dislike.

If the answer to 2 is "nothing yet" but a site URL exists, read the site and derive colours, fonts, corner radius, button style and header treatment from it. Mark every derived value as `derived` with the page it came from.

If the answer to 3 is "not decided", record `technology.platform` as the shortlist and build for the headless kit; note in open questions that checkout and theming limits depend on the choice.

## Round 2: only what is still unknown

Go through this list against what you now have. Ask about the gaps; for everything else, state the default you are taking.

### Brand
- Primary colour, and a second accent if there is one. Which colour is the main call-to-action? *(decides `tokens.color.primary`; a wrong guess here changes every page)*
- Heading and text fonts. Are they licensed for web use, or should a close free alternative be used for the concept? *(default: Inter for both)*
- Corner style: square, slightly rounded, soft, or pill. *(default: `md`)*
- Header: light, dark category bar, or brand-colour category bar. *(default: `light`)*
- Tone of voice: three words, and anything the brand never says. *(default: plain and specific; flagged as assumed)*
- Photography: cut-outs on a tint, lifestyle, or both? *(affects the imagery chapter only)*

### Business
- Catalogue shape: roughly how many products, variants (size, colour), bundles, configurable products?
- Five top-level categories for the concept, with two to four sub-categories each. *(the mock template has exactly five)*
- For B2B: volume price tiers, net prices, invoice payment, quick order, quotes?
- Markets after the first one, and currencies to show in the switcher.
- Are prices shown with VAT included? VAT rate. *(default: included, at the market's standard rate — confirm the rate, do not guess it for the client)*
- Delivery: standard fee, free-delivery threshold, express fee, lead time, store or locker pickup?

### Technology
- CMS, search, PIM and payment providers already chosen.
- An existing component library or design system that must be kept?
- What the platform allows in checkout (see `platforms.md`). This decides whether the mocked checkout can be built as drawn.

### Scope
- Pages: home, category, product, cart, checkout, confirmation, account, sign-in, search, shopping assistant. *(default: all)*
- Dark mode? *(default: yes)*
- Accessibility target. *(default: WCAG 2.2 AA)*
- Extras: shopping assistant, comparison, favourites.

### Content
- Real products and photos, or sample data? Sample data is marked as sample on the pages.
- Hero message and current promotions, or should neutral placeholders be written?

### Deliverables and sign-off
- Which outputs are wanted: mocked pages, tokens for the kit, tokens for Figma, the instructions pack, screenshots.
- Who approves the brief, and who reviews the result.

## Defaults when the person is not available

Take the default, mark the field `assumed` with a one-line note, and add anything that could change the design direction to `provenance.open_questions`. Never default the five blockers.

## What you must not do in the brief

- Do not invent brand facts: founding year, awards, customer numbers, certifications, reviews.
- Do not download or redraw a logo from the web. Use the supplied file, or the typed wordmark stand-in.
- Do not use product photos from another brand or from image search. No photo means a placeholder.
