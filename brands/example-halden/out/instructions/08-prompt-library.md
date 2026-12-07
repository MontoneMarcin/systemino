# Halden: Prompt Library

> Part of the Halden design instructions. Copy-paste prompts for building and reviewing.
> Start with [00-start-here.md](00-start-here.md). Generated from `brand.json`; change the brief and rebuild instead of editing this file.

Paste the **Base prompt** first, then the task prompt. Fill the `<…>` placeholders.

## 1. Base prompt (always)

```text
You are producing work for the Halden online store. Follow the files in this instructions folder exactly.
Tokens: primary #1F4D3A with #ffffff labels; surface #ffffff, background #FAFAF7,
muted #F2F1EC, borders #E3E1D9 / #CFCCC1; text #14180F / #555A4E.
Headings Archivo 700, text Inter. Corners 8/10/14/18px, buttons 10px.
Prices in PLN written like 1,299.00 zł, VAT included. Voice: Plain, practical and calm. Says what the product does and how much it weighs before saying how it feels.
Use tokens, never raw hex values. Never invent prices, reviews, stock or logos: ask, or write [NEEDS SOURCE].
Finish by running the checklist in 09 and report what you verified.
```

## 2. Build or change a page

```text
Build the <page> page for Halden. Open storefront.html, find the same page and reuse its structure and classes.
It must contain every component listed for that page in 03-storefront-pages.md, in light and dark mode,
at 1440 and 390px. Include the empty, loading and error states from 04-components.md.
```

## 3. Build a component in the kit

```text
Add <component> to the CommerceBooster UI kit for Halden. Use the semantic tokens from app/globals.css (after tokens.shadcn.css
is applied), the typography classes, and the states in 04-components.md. Add a Storybook story for each state.
```

## 4. Write product content

```text
Write the product content for <product> from these supplied facts: <facts>. Follow 06-voice-and-writing.md §3: a description of
one or two sentences, four factual bullets, six specification rows with units. Use only the supplied facts.
```

## 5. Review

```text
Audit <file or screenshot> against the Halden instructions. Report, ranked by severity: colours outside the tokens, wrong fonts or
weights, radii that are not in 01-foundations.md §3, more than one primary action in a view, missing states, contrast failures,
prices not in the PLN format, invented or unmarked sample content, platform limits that the design ignores.
Quote the element and give the exact fix.
```
